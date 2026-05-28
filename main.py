#!/usr/bin/env python3
"""
Carousel Pack Builder — CLI Orchestrator
Phase 3: output safety, intake hygiene, run modes, blocked image detection.

Commands:
    python main.py pack                          # Process all new images in /source
    python main.py pack image_001.jpg            # Process one specific image
    python main.py pack --count 2                # Override number of images to generate
    python main.py pack --regenerate             # Create a new versioned pack (never overwrites)
    python main.py pack --no-move                # Skip moving source after completion (dev mode)
    python main.py continue image_001_pack       # Append more images to an existing pack
    python main.py continue image_001_pack -n 2  # Append exactly 2 more images
    python main.py status                        # Show processing history
    python main.py setup                         # Verify config and API keys

Design principles enforced here:
  - No run ever silently destroys previous output.
  - The source/ drop zone stays dumb (no naming required).
  - Processed source images move to processed/ on success, failed/ on failure.
  - Blocked/black images are detected and reported — never treated as successes.
  - All state transitions are recorded in SQLite.
"""

from __future__ import annotations

import json
import os
import shutil
import traceback
from datetime import datetime
from pathlib import Path
from typing import Optional

import typer
import yaml
from dotenv import load_dotenv
from openai import OpenAI

from captioner import write_caption_pack
from db import (
    compute_phash,
    get_all_packs,
    init_db,
    is_processed,
    record_pack,
    update_pack_status,
)
from generator import BlockedImageError, generate_continuation
from profiler import extract_shoot_profile
from providers import get_provider
from providers.base import ImageProvider

# ---------------------------------------------------------------------------
# Bootstrap
# ---------------------------------------------------------------------------

load_dotenv()

app = typer.Typer(
    name="carousel",
    help="Carousel Pack Builder — AI-native cinematic production system.",
    add_completion=False,
)

IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp"}

# ---------------------------------------------------------------------------
# Phase 4.5 — Drift taxonomy: source risk tag → elevated drift axis mapping
# Used to derive active_risk_axes and compound_stress from source_risk_tags.
# ---------------------------------------------------------------------------

RISK_TAG_TO_DRIFT_AXES: dict[str, list[str]] = {
    "water":               ["material_interaction_stress", "semantic_environment_drift"],
    "glass":               ["material_interaction_stress", "geometric_topology_drift"],
    "mirrors":             ["material_interaction_stress", "geometric_topology_drift"],
    "translucent_fabric":  ["material_interaction_stress", "wardrobe_drift"],
    "wet_skin":            ["material_interaction_stress", "realism_amplification"],
    "full_body":           ["body_drift"],
    "low_light":           ["render_artifact", "identity_drift"],
    "crowded_scene":       ["semantic_environment_drift", "geometric_topology_drift"],
    "text_or_logo":        ["render_artifact", "prop_recurrence_or_mutation"],
}


# ---------------------------------------------------------------------------
# Config + API helpers
# ---------------------------------------------------------------------------

def load_config(config_path: Path = Path("config.yaml")) -> dict:
    if not config_path.exists():
        typer.echo(f"[error] config.yaml not found at {config_path}", err=True)
        raise typer.Exit(1)
    with open(config_path) as f:
        return yaml.safe_load(f)


def load_variations(variations_path: Path) -> list[dict]:
    if not variations_path.exists():
        typer.echo(f"[error] Variations file not found: {variations_path}", err=True)
        raise typer.Exit(1)
    with open(variations_path) as f:
        data = yaml.safe_load(f)
    slots = data.get("slots", [])
    if not slots:
        typer.echo(f"[error] No slots defined in {variations_path}", err=True)
        raise typer.Exit(1)
    return slots


def make_openai_client() -> OpenAI:
    key = os.getenv("OPENAI_API_KEY")
    if not key:
        typer.echo(
            "[error] OPENAI_API_KEY not set. Copy .env.example to .env and add your key.",
            err=True,
        )
        raise typer.Exit(1)
    return OpenAI(api_key=key)


def check_fal_key() -> None:
    if not os.getenv("FAL_KEY"):
        typer.echo(
            "[error] FAL_KEY not set. Copy .env.example to .env and add your fal.ai key.",
            err=True,
        )
        raise typer.Exit(1)


# ---------------------------------------------------------------------------
# Pack directory helpers
# ---------------------------------------------------------------------------

def find_next_pack_dir(output_dir: Path, stem: str) -> tuple[Path, int]:
    """
    Return (pack_dir, version) for the next available pack folder.

    If output/image_001_pack/ does not exist → returns (output/image_001_pack, 1).
    If it exists → returns (output/image_001_pack_v2, 2), then v3, etc.
    Never overwrites an existing directory.
    """
    base = output_dir / f"{stem}_pack"
    if not base.exists():
        return base, 1
    v = 2
    while (output_dir / f"{stem}_pack_v{v}").exists():
        v += 1
    return output_dir / f"{stem}_pack_v{v}", v


def existing_pack_dir(output_dir: Path, stem: str) -> Optional[Path]:
    """Return the most recent pack dir for this stem, or None if none exist."""
    base = output_dir / f"{stem}_pack"
    if base.exists():
        return base
    return None


def get_next_carousel_index(pack_dir: Path) -> int:
    """
    Return the next carousel image number.
    If carousel_04.jpg exists, returns 5. If none exist, returns 1.
    """
    nums = []
    for f in pack_dir.glob("carousel_*.jpg"):
        try:
            nums.append(int(f.stem.split("_")[1]))
        except (IndexError, ValueError):
            pass
    return max(nums) + 1 if nums else 1


# ---------------------------------------------------------------------------
# Source image movement
# ---------------------------------------------------------------------------

def move_source(source_path: Path, dest_dir: Path, label: str) -> Optional[Path]:
    """
    Move source_path into dest_dir. If the filename already exists there,
    append a UTC timestamp to avoid collision.

    Returns the destination path, or None if the move failed.
    """
    dest_dir.mkdir(parents=True, exist_ok=True)
    dest = dest_dir / source_path.name
    if dest.exists():
        ts = datetime.utcnow().strftime("%Y%m%d_%H%M%S")
        dest = dest_dir / f"{source_path.stem}_{ts}{source_path.suffix}"
    try:
        shutil.move(str(source_path), dest)
        typer.echo(f"  → Moved source → {label}/{dest.name}")
        return dest
    except Exception as e:
        typer.echo(f"  ⚠ Could not move source to {label}/: {e}", err=True)
        return None


# ---------------------------------------------------------------------------
# Failure records
# ---------------------------------------------------------------------------

def write_failure_record(
    pack_dir: Path,
    error: Exception,
    context: dict,
) -> None:
    """
    Write error.json and failure.md to a pack directory.
    Called whenever a generation step fails or is blocked.
    """
    pack_dir.mkdir(parents=True, exist_ok=True)
    error_data = {
        "error_type":    type(error).__name__,
        "error_message": str(error),
        "context":       context,
        "timestamp":     datetime.utcnow().isoformat() + "Z",
    }
    (pack_dir / "error.json").write_text(
        json.dumps(error_data, indent=2), encoding="utf-8"
    )
    failure_md = (
        f"# Generation Failure\n\n"
        f"**Type:** `{type(error).__name__}`\n\n"
        f"**Message:** {str(error)}\n\n"
        f"**Timestamp:** {error_data['timestamp']}\n\n"
        f"**Context:**\n\n```json\n{json.dumps(context, indent=2)}\n```\n"
    )
    (pack_dir / "failure.md").write_text(failure_md, encoding="utf-8")


# ---------------------------------------------------------------------------
# Image utility
# ---------------------------------------------------------------------------

def _copy_as_jpeg(src: Path, dest: Path) -> None:
    """Copy src to dest, normalizing to JPEG regardless of source format."""
    from PIL import Image
    img = Image.open(src).convert("RGB")
    img.save(dest, "JPEG", quality=95)


# ---------------------------------------------------------------------------
# Core pipeline: new pack
# ---------------------------------------------------------------------------

def process_image(
    source_path: Path,
    output_dir: Path,
    processed_dir: Path,
    failed_dir: Path,
    config: dict,
    variations: list[dict],
    client: OpenAI,
    provider: ImageProvider,
    count: int,
    regenerate: bool = False,
    move_on_success: bool = True,
    move_on_failure: bool = True,
    benchmark_category: Optional[str] = None,
    db_path: Path = Path("processed.db"),
) -> str:
    """
    Full pipeline for one source image → one complete pack.

    Returns one of: 'completed', 'partial', 'failed', 'blocked', 'skipped', 'regenerated'

    Modes:
      regenerate=False  Default — skips if already processed or pack folder exists.
      regenerate=True   Creates a new versioned pack regardless of history.

    Safety guarantees:
      - Never overwrites an existing pack folder.
      - Source image moves to processed/ on success, failed/ on failure.
      - Blocked images are detected and reported; pack is marked failed/blocked.
    """
    gen_cfg     = config.get("generation", {})
    profile_cfg = config.get("profile", {})
    caption_cfg = config.get("caption", {})
    costs_cfg   = config.get("costs", {})

    stem = source_path.stem

    # ── 1. Dedup / existence check ─────────────────────────────────────────
    if not regenerate:
        phash = compute_phash(source_path)
        if is_processed(phash, db_path):
            typer.echo(f"  ⚡ Skipped: already in history (phash match). Use --regenerate to create a new version.")
            return "skipped"
        # Also check disk — pack folder may exist even if DB record is absent
        if existing_pack_dir(output_dir, stem):
            typer.echo(f"  ⚡ Skipped: {stem}_pack/ already exists on disk. Use --regenerate to create a new version.")
            return "skipped"
    else:
        phash = compute_phash(source_path)

    # ── 2. Determine pack directory ────────────────────────────────────────
    pack_dir, pack_version = find_next_pack_dir(output_dir, stem)
    if pack_version > 1:
        typer.echo(f"  📁 Creating versioned pack: {pack_dir.name}")
    pack_dir.mkdir(parents=True, exist_ok=True)

    # ── 3. Copy original ───────────────────────────────────────────────────
    typer.echo("  → Copying original...")
    _copy_as_jpeg(source_path, pack_dir / "original.jpg")
    typer.echo("  ✓ Saved → original.jpg")

    # ── 4. Extract shoot profile ───────────────────────────────────────────
    # Use the normalized original.jpg (PIL-converted in step 3) rather than
    # source_path directly. Avoids BadRequestError on malformed JPGs,
    # HEIC-derived files, unsupported ICC profiles, and iPhone encoding oddities.
    typer.echo("  🔍 Extracting shoot profile (GPT-4o)...")
    try:
        profile = extract_shoot_profile(
            pack_dir / "original.jpg",
            client=client,
            model=profile_cfg.get("model", "gpt-4o"),
        )
    except Exception as e:
        typer.echo(f"  ❌ Shoot profile extraction failed: {e}", err=True)
        write_failure_record(pack_dir, e, {"stage": "profile_extraction", "source": source_path.name})
        if move_on_failure:
            move_source(source_path, failed_dir, "failed")
        return "failed"

    typer.echo("  ✓ Shoot profile extracted")
    (pack_dir / "shoot_profile.json").write_text(json.dumps(profile, indent=2), encoding="utf-8")
    typer.echo("  ✓ Saved → shoot_profile.json")

    # ── 5. Sequential image generation ────────────────────────────────────
    slots_to_use = variations[:count]
    images_meta  = []
    blocked_count = 0

    for idx, slot in enumerate(slots_to_use, start=1):
        filename = f"carousel_{idx:02d}.jpg"
        out_path = pack_dir / filename
        typer.echo(f"\n  [{idx}/{count}] {slot.get('label', f'Slot {idx}')} — {slot.get('role', '')}")

        variation = {
            "pose":        slot.get("pose", ""),
            "framing":     slot.get("framing", ""),
            "environment": slot.get("environment", "same setting as source image"),
            "mood":        slot.get("mood", ""),
            "aesthetic":   slot.get("aesthetic_modifier", ""),
        }

        try:
            gen_meta = generate_continuation(
                source_image_path=source_path,
                profile=profile,
                output_path=out_path,
                provider=provider,
                aspect_ratio=gen_cfg.get("aspect_ratio", "3:4"),
                output_format=gen_cfg.get("output_format", "jpeg"),
                variation=variation,
            )
            images_meta.append({
                "filename":           filename,
                "slot_id":            slot.get("id", idx),
                "slot_label":         slot.get("label", f"Slot {idx}"),
                "slot_role":          slot.get("role", ""),
                "provider":           gen_meta.get("provider"),
                "model":              gen_meta.get("model"),
                "prompt":             gen_meta["prompt"],
                "seed":               gen_meta.get("seed"),
                "aspect_ratio":       gen_meta["aspect_ratio"],
                "generation_time_ms": gen_meta["generation_time_ms"],
                "drift_observations": [],
            })

        except BlockedImageError as e:
            blocked_count += 1
            typer.echo(f"\n  ⛔ Blocked: {filename} — {e}", err=True)
            write_failure_record(
                pack_dir, e,
                {"stage": "generation", "slot": slot.get("label"), "filename": filename}
            )
            # Remove the black placeholder if it was saved
            if out_path.exists():
                out_path.unlink()

        except Exception as e:
            blocked_count += 1
            typer.echo(f"\n  ❌ Generation failed for {filename}: {e}", err=True)
            write_failure_record(
                pack_dir, e,
                {"stage": "generation", "slot": slot.get("label"), "filename": filename}
            )

    typer.echo("")

    # ── 6. Determine final status ──────────────────────────────────────────
    images_generated = len(images_meta)
    total_attempted  = len(slots_to_use)

    if images_generated == 0 and blocked_count > 0:
        final_status = "blocked"
    elif images_generated == 0:
        final_status = "failed"
    elif blocked_count > 0:
        final_status = "partial"
    elif regenerate and pack_version > 1:
        final_status = "regenerated"
    else:
        final_status = "completed"

    # ── 7. Captions (only if we have usable images) ────────────────────────
    if images_generated > 0:
        try:
            write_caption_pack(
                profile=profile,
                output_path=pack_dir / "caption_pack.md",
                client=client,
                model=caption_cfg.get("model", "gpt-4o"),
            )
        except Exception as e:
            typer.echo(f"  ⚠ Caption generation failed (pack still usable): {e}", err=True)
    else:
        typer.echo("  ⚠ No usable images generated — skipping caption pack.")

    # ── 8. Write metadata.json ─────────────────────────────────────────────
    cost_estimate = round(
        costs_cfg.get("gpt4o_profile_estimate", 0.01)
        + (costs_cfg.get("flux_kontext_pro_per_image", 0.06) * total_attempted)
        + (costs_cfg.get("gpt4o_caption_estimate", 0.01) if images_generated > 0 else 0),
        4,
    )
    char_cfg = config.get("character", {})

    # ── Phase 4.5 observational fields ────────────────────────────────────
    source_risk_tags: list[str] = profile.get("source_risk_tags", [])
    active_axes_set: set[str] = set()
    for _tag in source_risk_tags:
        active_axes_set.update(RISK_TAG_TO_DRIFT_AXES.get(_tag, []))
    active_risk_axes: list[str] = sorted(active_axes_set)
    # compound_stress: True when 3+ distinct drift axes have elevated risk
    compound_stress: bool = len(active_risk_axes) >= 3

    metadata = {
        "schema_version":     "4.5",
        "pack_id":            pack_dir.name,
        "version":            pack_version,
        "status":             final_status,
        "source_image":       source_path.name,
        "source_phash":       phash,
        "generated_at":       datetime.utcnow().isoformat() + "Z",
        "aspect_ratio":       gen_cfg.get("aspect_ratio", "3:4"),
        "provider":           provider.name,
        "character":          char_cfg.get("default_character", "_default"),
        "benchmark_category": benchmark_category,
        "source_risk_tags":   source_risk_tags,
        "material_complexity": profile.get("material_complexity"),
        "compound_stress":    compound_stress,
        "active_risk_axes":   active_risk_axes,
        "shoot_profile":      profile,
        "images":             images_meta,
        "images_generated":   images_generated,
        "images_blocked":     blocked_count,
        "caption_pack":       "caption_pack.md" if images_generated > 0 else None,
        "estimated_cost_usd": cost_estimate,
    }
    (pack_dir / "metadata.json").write_text(json.dumps(metadata, indent=2), encoding="utf-8")
    typer.echo("  ✓ Saved → metadata.json")

    # ── 9. Record in SQLite ────────────────────────────────────────────────
    # Wrapped in try/except so a DB failure never blocks source movement.
    # The pack folder and metadata.json already exist at this point — those
    # are the source of truth. SQLite is a convenience index.
    try:
        record_pack(
            source_filename=source_path.name,
            source_path=source_path,
            phash=phash,
            pack_output_path=pack_dir,
            shoot_profile=profile,
            images_generated=images_generated,
            images_blocked=blocked_count,
            status=final_status,
            pack_version=pack_version,
            db_path=db_path,
        )
        typer.echo("  ✓ Recorded in processed.db")
    except Exception as db_err:
        typer.echo(f"  ⚠ DB write failed: {db_err}", err=True)
        typer.echo("    Pack folder and metadata.json are intact. Source will still move.", err=True)

    # ── 10. Move source image (always runs, even if step 9 failed) ─────────
    success = final_status in ("completed", "regenerated", "partial")
    if success and move_on_success:
        move_source(source_path, processed_dir, "processed")
    elif not success and move_on_failure:
        move_source(source_path, failed_dir, "failed")

    # ── 11. Summary line ───────────────────────────────────────────────────
    status_icons = {
        "completed":  "✅",
        "regenerated": "✅",
        "partial":    "⚠️",
        "blocked":    "⛔",
        "failed":     "❌",
    }
    icon = status_icons.get(final_status, "•")
    typer.echo(f"\n  {icon} Pack {final_status} → {pack_dir.name}")
    if images_generated > 0:
        files = "original.jpg, " + ", ".join(m["filename"] for m in images_meta)
        files += ", shoot_profile.json"
        if images_generated > 0:
            files += ", caption_pack.md"
        files += ", metadata.json"
        typer.echo(f"     {files}")
    if blocked_count > 0:
        typer.echo(f"     ⚠ {blocked_count}/{total_attempted} image(s) blocked or failed — see failure.md / error.json")
    typer.echo(f"     Estimated cost: ~${cost_estimate}")

    return final_status


# ---------------------------------------------------------------------------
# Continue pipeline: append images to existing pack
# ---------------------------------------------------------------------------

def run_continue(
    pack_dir: Path,
    output_dir: Path,
    config: dict,
    variations: list[dict],
    client: OpenAI,
    provider: ImageProvider,
    count: int,
    db_path: Path = Path("processed.db"),
) -> str:
    """
    Append `count` new carousel images to an existing pack.

    Uses original.jpg from the pack as the generation reference (no source
    image needed from source/). Loads shoot_profile.json from the pack (no
    GPT-4o profile extraction needed).

    New images are named carousel_05.jpg, carousel_06.jpg, etc.
    Captions are written to caption_pack_v2.md (original is preserved).
    New generation records are appended to metadata.json.
    """
    gen_cfg     = config.get("generation", {})
    caption_cfg = config.get("caption", {})
    costs_cfg   = config.get("costs", {})

    # Verify pack exists and has required files
    original_jpg    = pack_dir / "original.jpg"
    profile_json    = pack_dir / "shoot_profile.json"
    metadata_json   = pack_dir / "metadata.json"

    if not original_jpg.exists():
        typer.echo(f"  ❌ original.jpg not found in {pack_dir}", err=True)
        return "failed"
    if not profile_json.exists():
        typer.echo(f"  ❌ shoot_profile.json not found in {pack_dir}", err=True)
        return "failed"

    # Load cached profile and existing metadata
    profile = json.loads(profile_json.read_text(encoding="utf-8"))
    existing_meta = json.loads(metadata_json.read_text(encoding="utf-8")) if metadata_json.exists() else {}
    existing_images = existing_meta.get("images", [])

    # Determine starting index
    start_idx = get_next_carousel_index(pack_dir)
    typer.echo(f"  📎 Continuing {pack_dir.name} — starting at carousel_{start_idx:02d}.jpg")
    typer.echo(f"  ℹ  Using cached shoot profile (no re-extraction needed)")

    # Determine which variation slots to use (starting after existing count)
    already_done = len(existing_images)
    slots_to_use = variations[already_done: already_done + count]

    if not slots_to_use:
        # Wrap around if we've used all slots — repeat from beginning
        slots_to_use = variations[:count]
        typer.echo(f"  ℹ  All variation slots used — cycling from slot 1")

    new_images_meta = []
    blocked_count   = 0

    for i, slot in enumerate(slots_to_use):
        idx      = start_idx + i
        filename = f"carousel_{idx:02d}.jpg"
        out_path = pack_dir / filename

        typer.echo(f"\n  [{i + 1}/{count}] {slot.get('label', f'Slot {idx}')} — {slot.get('role', '')}")

        variation = {
            "pose":        slot.get("pose", ""),
            "framing":     slot.get("framing", ""),
            "environment": slot.get("environment", "same setting as source image"),
            "mood":        slot.get("mood", ""),
            "aesthetic":   slot.get("aesthetic_modifier", ""),
        }

        try:
            gen_meta = generate_continuation(
                source_image_path=original_jpg,   # Use pack's original, not source/
                profile=profile,
                output_path=out_path,
                provider=provider,
                aspect_ratio=gen_cfg.get("aspect_ratio", "3:4"),
                output_format=gen_cfg.get("output_format", "jpeg"),
                variation=variation,
            )
            new_images_meta.append({
                "filename":           filename,
                "slot_id":            slot.get("id", idx),
                "slot_label":         slot.get("label", f"Slot {idx}"),
                "slot_role":          slot.get("role", ""),
                "provider":           gen_meta.get("provider"),
                "model":              gen_meta.get("model"),
                "prompt":             gen_meta["prompt"],
                "seed":               gen_meta.get("seed"),
                "aspect_ratio":       gen_meta["aspect_ratio"],
                "generation_time_ms": gen_meta["generation_time_ms"],
                "continued_at":       datetime.utcnow().isoformat() + "Z",
                "drift_observations": [],
            })

        except BlockedImageError as e:
            blocked_count += 1
            typer.echo(f"\n  ⛔ Blocked: {filename} — {e}", err=True)
            write_failure_record(pack_dir, e, {"stage": "continue", "slot": slot.get("label"), "filename": filename})
            if out_path.exists():
                out_path.unlink()

        except Exception as e:
            blocked_count += 1
            typer.echo(f"\n  ❌ Failed: {filename}: {e}", err=True)
            write_failure_record(pack_dir, e, {"stage": "continue", "slot": slot.get("label"), "filename": filename})

    typer.echo("")

    if not new_images_meta:
        typer.echo("  ❌ No images generated during continue — pack unchanged.")
        return "failed"

    # Regenerate captions as caption_pack_v2.md (preserve original)
    caption_version = 2
    caption_filename = f"caption_pack_v{caption_version}.md"
    while (pack_dir / caption_filename).exists():
        caption_version += 1
        caption_filename = f"caption_pack_v{caption_version}.md"
    try:
        write_caption_pack(
            profile=profile,
            output_path=pack_dir / caption_filename,
            client=client,
            model=caption_cfg.get("model", "gpt-4o"),
        )
        typer.echo(f"  ✓ Saved → {caption_filename} (original caption_pack.md preserved)")
    except Exception as e:
        typer.echo(f"  ⚠ Caption generation failed: {e}", err=True)
        caption_filename = None

    # Append to metadata.json
    all_images = existing_images + new_images_meta
    cost_addition = round(
        costs_cfg.get("flux_kontext_pro_per_image", 0.06) * len(slots_to_use)
        + (costs_cfg.get("gpt4o_caption_estimate", 0.01) if caption_filename else 0),
        4,
    )
    updated_meta = {
        **existing_meta,
        "status":           "continued",
        "images":           all_images,
        "images_generated": len(all_images),
        "last_continued_at": datetime.utcnow().isoformat() + "Z",
        "estimated_cost_usd": round(
            existing_meta.get("estimated_cost_usd", 0) + cost_addition, 4
        ),
    }
    if caption_filename:
        updated_meta["caption_packs"] = existing_meta.get("caption_packs", ["caption_pack.md"]) + [caption_filename]

    metadata_json.write_text(json.dumps(updated_meta, indent=2), encoding="utf-8")
    typer.echo("  ✓ Updated → metadata.json")

    new_filenames = [m["filename"] for m in new_images_meta]
    typer.echo(f"\n  ✅ Continue complete → {pack_dir.name}")
    typer.echo(f"     Added: {', '.join(new_filenames)}")
    typer.echo(f"     Total images in pack: {len(all_images)}")
    if blocked_count > 0:
        typer.echo(f"     ⚠ {blocked_count} image(s) blocked or failed")

    return "continued"


# ---------------------------------------------------------------------------
# Commands
# ---------------------------------------------------------------------------

@app.command("pack")
def carousel_pack(
    source_image: Optional[str] = typer.Argument(
        None,
        help="Filename in /source to process. Omit to process all new images.",
    ),
    count: Optional[int] = typer.Option(
        None, "--count", "-n",
        help="Number of carousel images to generate. Overrides config default_count.",
    ),
    regenerate: bool = typer.Option(
        False, "--regenerate", "-r",
        help="Create a new versioned pack even if one already exists. Never overwrites.",
    ),
    no_move: bool = typer.Option(
        False, "--no-move",
        help="Skip moving source images after processing (useful during development).",
    ),
    benchmark: Optional[str] = typer.Option(
        None, "--benchmark", "-b",
        help="Benchmark category tag for this run (e.g. base_case, water_immersive). "
             "Overrides benchmark.default_category in config.yaml.",
    ),
    config_file: str = typer.Option("config.yaml", "--config", "-c"),
):
    """
    Generate a carousel pack for one or all new source images.

    Default behavior skips images that already have a completed pack.
    Use --regenerate to create a new versioned pack (image_001_pack_v2/, etc.)
    without touching the original.

    Output: /output/{stem}_pack/ with original.jpg, carousel_01–04.jpg,
    shoot_profile.json, caption_pack.md, metadata.json.
    """
    config = load_config(Path(config_file))

    gen_cfg       = config.get("generation", {})
    source_dir    = Path(config["paths"]["source"])
    output_dir    = Path(config["paths"]["output"])
    processed_dir = Path(config["paths"]["processed"])
    failed_dir    = Path(config["paths"]["failed"])
    db_path       = Path(config["paths"]["db"])
    var_file      = Path(gen_cfg.get("variations_file", "./templates/variations.yaml"))
    final_count   = count if count is not None else gen_cfg.get("default_count", 4)

    move_on_success = gen_cfg.get("move_source_after_success", True) and not no_move
    move_on_failure = gen_cfg.get("move_source_after_failure", True) and not no_move

    # Benchmark category: CLI flag overrides config default
    bench_cfg          = config.get("benchmark", {})
    benchmark_category = benchmark if benchmark is not None else bench_cfg.get("default_category")

    client   = make_openai_client()
    check_fal_key()
    provider = get_provider(config)

    for d in (source_dir, output_dir, processed_dir, failed_dir):
        d.mkdir(parents=True, exist_ok=True)
    init_db(db_path)

    variations = load_variations(var_file)

    if final_count > len(variations):
        typer.echo(
            f"[warn] {final_count} images requested but only {len(variations)} slots defined. "
            f"Generating {len(variations)}.",
            err=True,
        )
        final_count = len(variations)

    # Gather target images
    if source_image:
        candidate = source_dir / source_image
        if not candidate.exists():
            typer.echo(f"[error] Not found in source/: {source_image}", err=True)
            raise typer.Exit(1)
        targets = [candidate]
    else:
        targets = sorted(
            p for p in source_dir.iterdir()
            if p.is_file() and p.suffix.lower() in IMAGE_EXTENSIONS
        )
        if not targets:
            typer.echo(f"  No images found in {source_dir}. Drop some photos in and run again.")
            raise typer.Exit(0)

    typer.echo(f"\n🎞  Carousel Pack Builder")
    typer.echo(f"   Mode          : {'regenerate (versioned)' if regenerate else 'default (skip existing)'}")
    typer.echo(f"   Provider      : {provider.name}")
    typer.echo(f"   Source folder : {source_dir.resolve()}")
    typer.echo(f"   Output folder : {output_dir.resolve()}")
    typer.echo(f"   Images found  : {len(targets)}")
    typer.echo(f"   Frames/pack   : {final_count}")
    typer.echo(f"   Aspect ratio  : {gen_cfg.get('aspect_ratio', '3:4')}")
    if benchmark_category:
        typer.echo(f"   Benchmark     : {benchmark_category}")

    counts = {"completed": 0, "regenerated": 0, "partial": 0,
              "skipped": 0, "failed": 0, "blocked": 0}

    for img_path in targets:
        typer.echo(f"\n{'─' * 60}")
        typer.echo(f"  Source : {img_path.name}")
        typer.echo(f"{'─' * 60}")
        try:
            result = process_image(
                source_path=img_path,
                output_dir=output_dir,
                processed_dir=processed_dir,
                failed_dir=failed_dir,
                config=config,
                variations=variations,
                client=client,
                provider=provider,
                count=final_count,
                regenerate=regenerate,
                move_on_success=move_on_success,
                move_on_failure=move_on_failure,
                benchmark_category=benchmark_category,
                db_path=db_path,
            )
            counts[result] = counts.get(result, 0) + 1
        except Exception as e:
            typer.echo(f"\n  ❌ Unexpected error on {img_path.name}:", err=True)
            typer.echo(traceback.format_exc(), err=True)
            counts["failed"] += 1

    typer.echo(f"\n{'═' * 60}")
    summary_parts = [f"{v} {k}" for k, v in counts.items() if v > 0]
    typer.echo(f"  Done.  {' | '.join(summary_parts)}")
    typer.echo(f"{'═' * 60}\n")


def _find_continuable_packs(output_dir: Path) -> list[Path]:
    """
    Return pack directories under output_dir that have an original.jpg
    (i.e., are valid continue targets), sorted newest-first by mtime.
    """
    packs = []
    if not output_dir.exists():
        return packs
    for d in output_dir.iterdir():
        if d.is_dir() and (d / "original.jpg").exists():
            packs.append(d)
    return sorted(packs, key=lambda p: p.stat().st_mtime, reverse=True)


def _resolve_pack_dir(pack_name: str, output_dir: Path) -> Optional[Path]:
    """
    Resolve a pack name to its directory using a priority order:
      1. Direct path (absolute or relative) — avoids output/output/ double-prefix.
      2. Exact name under output_dir.
      3. Name + _pack suffix (user omitted the suffix).
      4. Unique prefix/substring match among continuable packs (fuzzy convenience).

    Returns the resolved Path, or None if no unique match is found.
    """
    pack_name_clean = pack_name.rstrip("/")

    # 1. Direct path
    direct = Path(pack_name_clean)
    if direct.exists() and direct.is_dir():
        return direct

    bare = Path(pack_name_clean).name   # strip any parent dirs the user typed

    # 2. Exact name
    candidate = output_dir / bare
    if candidate.exists() and candidate.is_dir():
        return candidate

    # 3. + _pack suffix
    candidate_pack = output_dir / f"{bare}_pack"
    if candidate_pack.exists() and candidate_pack.is_dir():
        return candidate_pack

    # 4. Fuzzy: prefix or substring match among continuable packs
    all_packs = _find_continuable_packs(output_dir)
    fragment  = bare.lower()
    matches   = [p for p in all_packs if fragment in p.name.lower()]
    if len(matches) == 1:
        return matches[0]

    return None


@app.command("continue")
def continue_command(
    pack_name: Optional[str] = typer.Argument(
        None,
        help="Pack folder name to continue (e.g. image_001_pack or a unique fragment). "
             "Omit to list available packs.",
    ),
    count: int = typer.Option(
        1, "--count", "-n",
        help="Number of additional carousel images to generate.",
    ),
    config_file: str = typer.Option("config.yaml", "--config", "-c"),
):
    """
    Append new carousel images to an existing pack.

    Omit PACK_NAME to see all available packs.
    Partial names are accepted if they match exactly one pack.

    Does not require the original source image — uses original.jpg already
    in the pack folder. New images become carousel_05.jpg, carousel_06.jpg, etc.
    Captions are written to caption_pack_v2.md; the original is preserved.
    Metadata is updated in-place, not replaced.
    """
    config = load_config(Path(config_file))

    gen_cfg    = config.get("generation", {})
    output_dir = Path(config["paths"]["output"])
    db_path    = Path(config["paths"]["db"])
    var_file   = Path(gen_cfg.get("variations_file", "./templates/variations.yaml"))

    # ── No argument → list available packs and exit ───────────────────────────
    if pack_name is None:
        packs = _find_continuable_packs(output_dir)
        if not packs:
            typer.echo(f"\n  No continuable packs found in {output_dir}.")
            typer.echo(f"  Run: python main.py pack\n")
            raise typer.Exit(0)

        typer.echo(f"\n📎 Available packs  ({output_dir})\n")
        typer.echo(f"  {'PACK NAME':<40} {'FRAMES':>6}  LAST MODIFIED")
        typer.echo(f"  {'─' * 40}  {'─' * 6}  {'─' * 16}")
        for p in packs:
            # Count carousel_*.jpg files as a proxy for frame count
            frames = len(list(p.glob("carousel_*.jpg")))
            mtime  = datetime.utcfromtimestamp(p.stat().st_mtime).strftime("%Y-%m-%d %H:%M")
            typer.echo(f"  {p.name:<40} {frames:>6}  {mtime}")
        typer.echo(f"\n  Run: python main.py continue <pack_name> [-n N]\n")
        raise typer.Exit(0)

    # ── Resolve pack dir ──────────────────────────────────────────────────────
    pack_dir = _resolve_pack_dir(pack_name, output_dir)

    if pack_dir is None:
        # Show what we tried and list available packs to help the user
        typer.echo(f"[error] No pack matched: {pack_name!r}", err=True)
        packs = _find_continuable_packs(output_dir)
        if packs:
            typer.echo(f"\n  Available packs:", err=True)
            for p in packs:
                typer.echo(f"    {p.name}", err=True)
        typer.echo(f"\n  Tip: partial names work if they match exactly one pack.\n", err=True)
        raise typer.Exit(1)

    client   = make_openai_client()
    check_fal_key()
    provider = get_provider(config)
    init_db(db_path)

    variations = load_variations(var_file)
    if count > len(variations):
        count = len(variations)
        typer.echo(f"[warn] Capping to {count} (number of defined variation slots).", err=True)

    typer.echo(f"\n📎 Carousel Pack Builder — Continue Mode")
    typer.echo(f"   Provider : {provider.name}")
    typer.echo(f"   Pack     : {pack_dir}")
    typer.echo(f"   Adding   : {count} image(s)")

    run_continue(
        pack_dir=pack_dir,
        output_dir=output_dir,
        config=config,
        variations=variations,
        client=client,
        provider=provider,
        count=count,
        db_path=db_path,
    )


@app.command("status")
def status(
    config_file: str = typer.Option("config.yaml", "--config", "-c"),
    all_records: bool = typer.Option(
        False, "--all",
        help="Show all records including older versions and skipped runs.",
    ),
    latest_only: bool = typer.Option(
        False, "--latest",
        help="Show only the most recent record per source image (hides earlier versions).",
    ),
):
    """
    Show history of processed packs.

    Default: newest-first, one row per run (excluding skipped no-ops).
    Use --latest to collapse multiple versions of the same source into one row.
    Use --all to include every record including skipped runs.
    """
    config  = load_config(Path(config_file))
    db_path = Path(config["paths"]["db"])
    init_db(db_path)

    packs = get_all_packs(db_path)  # already newest-first
    if not packs:
        typer.echo("No packs in history yet. Run: python main.py pack")
        return

    # Filter: by default hide pure skipped no-ops
    if not all_records:
        packs = [p for p in packs if p["status"] != "skipped"]

    # --latest: keep only the first (newest) record per source filename
    if latest_only:
        seen: set[str] = set()
        deduped = []
        for p in packs:
            key = p["source_filename"]
            if key not in seen:
                seen.add(key)
                deduped.append(p)
        packs = deduped

    status_icons = {
        "completed":   "✅",
        "regenerated": "✅",
        "continued":   "📎",
        "partial":     "⚠️ ",
        "failed":      "❌",
        "blocked":     "⛔",
        "skipped":     "⚡",
        "pending":     "⏳",
    }

    typer.echo(f"\n{'─' * 88}")
    typer.echo(
        f"  {'':2} {'SOURCE IMAGE':<26} {'STATUS':<12} "
        f"{'FR':>3} {'BL':>3} {'V':>2}  {'DATE':<10}  PACK FOLDER"
    )
    typer.echo(f"{'─' * 88}")
    for p in packs:
        icon      = status_icons.get(p["status"], "• ")
        date      = p["generated_at"][:10] if p.get("generated_at") else "—"
        ver       = p.get("pack_version", 1)
        fr        = p.get("images_generated", 0)
        bl        = p.get("images_blocked", 0)
        # Show just the pack folder name (not the full path)
        pack_path = p.get("pack_output_path", "")
        pack_name = Path(pack_path).name if pack_path else "—"
        # Truncate long pack names
        if len(pack_name) > 28:
            pack_name = pack_name[:25] + "..."
        typer.echo(
            f"  {icon} {p['source_filename']:<26} {p['status']:<12} "
            f"{fr:>3} {bl:>3} {ver:>2}  {date:<10}  {pack_name}"
        )
    typer.echo(f"{'─' * 88}")
    typer.echo(
        f"  {len(packs)} record(s)  "
        f"FR=frames generated  BL=frames blocked  V=pack version\n"
    )


@app.command("setup")
def setup(config_file: str = typer.Option("config.yaml", "--config", "-c")):
    """Verify config, API keys, and dependencies."""
    typer.echo("\n🔧 Carousel Pack Builder — Setup Check\n")

    cfg_path = Path(config_file)
    typer.echo(f"  {'✓' if cfg_path.exists() else '✗'} config.yaml")
    typer.echo(f"  {'✓' if Path('.env').exists() else '✗'} .env")

    openai_key = os.getenv("OPENAI_API_KEY", "")
    typer.echo(f"  {'✓' if openai_key else '✗'} OPENAI_API_KEY {'(set)' if openai_key else '(NOT SET)'}")

    fal_key = os.getenv("FAL_KEY", "")
    typer.echo(f"  {'✓' if fal_key else '✗'} FAL_KEY {'(set)' if fal_key else '(NOT SET)'}")

    if cfg_path.exists():
        cfg = load_config(cfg_path)
        var_file = Path(cfg.get("generation", {}).get("variations_file", "./templates/variations.yaml"))
        if var_file.exists():
            with open(var_file) as f:
                slots = yaml.safe_load(f).get("slots", [])
            typer.echo(f"  ✓ variations.yaml ({len(slots)} slots: {', '.join(s.get('label', '?') for s in slots)})")
        else:
            typer.echo(f"  ✗ variations.yaml not found at {var_file}")

    for pkg in ["openai", "fal_client", "imagehash", "PIL", "typer", "httpx", "yaml"]:
        try:
            __import__(pkg)
            typer.echo(f"  ✓ {pkg}")
        except ImportError:
            typer.echo(f"  ✗ {pkg}  →  pip install -r requirements.txt")

    typer.echo("\n  Ready when all checks show ✓.\n  Run: python main.py pack\n")


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    app()
