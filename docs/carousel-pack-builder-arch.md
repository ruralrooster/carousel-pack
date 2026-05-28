# Carousel Pack Builder — Architecture Brief
*Generated: 2026-05-22 | Status: Working Draft v1*

---

## The Core Technical Problem (and Why It Shapes Everything)

Before stack choices or folder structure, the honest framing: **subject consistency across generated images is the hardest unsolved piece of this system.** Standard text-to-image APIs produce great single images but don't inherently "remember" who your subject is across generations. This is the design constraint that should drive every API and architecture choice.

The rest — folder watching, metadata, CLI, packaging — is plumbing. Get the generation model right first.

---

## 1. Recommended Image Generation Strategy

### The Spectrum of Options (Ranked by Subject Consistency)

**Tier 1 — Reference-Image-Guided Models (Recommended for MVP)**

These models accept your source photo as a visual reference and generate continuations conditioned on it. This is the right primitive for your use case.

- **fal.ai `flux-kontext-pro`** — Flux Kontext is purpose-built for reference-guided continuation. You pass the source image, describe a new scenario, and it generates a frame that feels like the same shoot. Best balance of quality, API simplicity, and consistency. Cost: ~$0.04–0.08/image.
- **Replicate `flux-1.1-pro-ultra` with img2img** — Slightly less subject-locked but widely used, good variety.
- **Replicate `photo-maker` or `instant-id`** — Face-specific consistency models, ideal if your source images are portrait-dominant.

**Tier 2 — Local ComfyUI (Maximum control, steepest setup)**

- ComfyUI + IP-Adapter + ControlNet + SDXL or Flux
- InstantID node for face consistency
- Full local, zero API cost, but requires a capable GPU (RTX 3080+) and significant workflow setup
- Worth building toward for v2; not the fastest MVP path

**Tier 3 — Prompt-only APIs (Do not use for this workflow)**

- DALL-E 3, Midjourney alone
- No reference-image grounding → no subject consistency
- Fine for mood/environment variants but not for "same person, different frame"

### Recommended MVP: fal.ai + OpenAI Vision

- **OpenAI GPT-4o** (vision): Analyzes the source image → extracts shoot profile (subject description, aesthetic, lighting, setting, mood)
- **fal.ai Flux Kontext Pro**: Takes source image + variation prompt → generates continuation frame

---

## 2. System Architecture

### High-Level Pipeline

```
/source/
  image_001.jpg
  image_002.jpg

        ↓  [ run carousel pack ]

┌─────────────────────────────────────────────┐
│              ORCHESTRATOR (Python CLI)       │
│                                             │
│  1. Scan /source → detect new images        │
│  2. Hash check → skip already-processed     │
│  3. For each new image:                     │
│     a. Extract shoot profile (GPT-4o)       │
│     b. Build variation prompt set           │
│     c. Generate N continuation images       │
│     d. Generate caption pack (GPT-4o)       │
│     e. Write metadata.json                  │
│     f. Optionally ZIP the pack              │
│  4. Update processed.db (SQLite)            │
└─────────────────────────────────────────────┘

/output/
  image_001_pack/
    original.jpg
    carousel_01.jpg
    carousel_02.jpg
    carousel_03.jpg
    carousel_04.jpg
    caption_pack.md
    metadata.json
  image_001_pack.zip  (optional)
```

### Component Breakdown

```
carousel-pack-builder/
├── main.py               # CLI entry point (Typer)
├── config.yaml           # API keys, defaults, paths
├── scanner.py            # Folder scanning + hash dedup
├── profiler.py           # GPT-4o shoot profile extraction
├── generator.py          # Image generation via fal.ai
├── captioner.py          # Caption pack generation
├── packager.py           # Folder org + ZIP export
├── db.py                 # SQLite history tracking
├── templates/
│   ├── variation_categories.yaml   # Pose/angle/mood/etc
│   ├── caption_prompt.txt          # Caption generation prompt
│   └── shoot_profile_prompt.txt    # Vision analysis prompt
├── /source/              # Drop source images here
├── /output/              # Generated packs appear here
└── processed.db          # SQLite history
```

---

## 3. Tech Stack (MVP)

| Layer | Tool | Why |
|---|---|---|
| Language | Python 3.11+ | Ecosystem, async support, fast iteration |
| CLI | Typer | Intuitive commands, auto-help, shell completion |
| Image generation | fal.ai (`flux-kontext-pro`) | Reference-image-guided, best subject consistency |
| Vision analysis | OpenAI GPT-4o | Shoot profile extraction + caption generation |
| Dedup/hashing | `imagehash` (pHash) | Perceptual hashing, robust to resaves/recompression |
| History DB | SQLite via `peewee` ORM | Zero-server, local-first, queryable |
| Image processing | Pillow | Resize, EXIF strip, thumbnail generation |
| Config | `python-dotenv` + YAML | .env for secrets, YAML for behavior config |
| HTTP | `httpx` (async) | Non-blocking API calls for batch generation |
| Packaging | stdlib `zipfile` | No dependencies for ZIP export |
| Folder watching | `watchdog` (optional v1.5) | For daemon/auto-trigger mode |

---

## 4. Shoot Profile Extraction

The shoot profile is the core memory object. GPT-4o analyzes the source image and returns a structured JSON profile used to seed all generation prompts.

### Sample Shoot Profile (extracted from source image)

```json
{
  "subject": {
    "gender": "woman",
    "apparent_age": "late 20s",
    "hair": "dark brown, shoulder length, natural wave",
    "build": "athletic, lean",
    "distinguishing": "strong jawline, expressive eyes, natural brow"
  },
  "style": {
    "wardrobe": "casual-elevated — white linen top, relaxed denim",
    "aesthetic": "editorial lifestyle, minimal, clean",
    "color_palette": ["warm white", "soft denim", "warm skin tones"]
  },
  "shoot": {
    "lighting": "soft natural window light, slight warmth",
    "setting": "indoor modern interior, minimalist",
    "mood": "calm, confident, approachable",
    "camera_feel": "35mm prime, shallow depth of field"
  },
  "instagram_vibe": "aspirational everyday lifestyle"
}
```

This profile is stored in `metadata.json` and reused for every variation prompt in the pack.

---

## 5. Variation Prompt Template System

Prompts are built by combining the shoot profile with variation categories from `variation_categories.yaml`.

### variation_categories.yaml (sample)

```yaml
poses:
  - "looking directly at camera, slight smile"
  - "three-quarter turn, looking off-frame left"
  - "candid laugh, looking down"
  - "over-the-shoulder glance, relaxed"
  - "seated, elbows on surface, leaning forward"
  - "walking, movement blur on edges"

framings:
  - "full body"
  - "medium shot, waist up"
  - "tight crop, chest and face"
  - "extreme close-up, face only"

environments:
  - "same interior setting"
  - "outdoor golden hour, urban background"
  - "coffee shop window seat"
  - "Barton Springs waterfront"
  - "rooftop at dusk, city lights"

moods:
  - "contemplative, soft gaze"
  - "energetic, mid-motion"
  - "intimate, low key"
  - "editorial sharp, high contrast mood"

aesthetics:
  - "cinematic realism, natural color"
  - "film photography grain, slightly desaturated"
  - "bright editorial, airy"
  - "moody, underexposed shadows"
```

### Prompt Assembly Logic

```python
def build_variation_prompt(profile: dict, variation: dict) -> str:
    return f"""
    Continuation frame from the same professional photo shoot.
    Subject: {profile['subject']['gender']}, {profile['subject']['apparent_age']},
    {profile['subject']['hair']}, {profile['style']['wardrobe']}.
    
    This frame: {variation['pose']}. {variation['framing']}.
    Setting: {variation['environment']}.
    Mood: {variation['mood']}.
    
    Lighting: {profile['shoot']['lighting']}.
    Aesthetic: {variation['aesthetic']}.
    Style: {profile['shoot']['camera_feel']}, authentic lifestyle photography,
    Instagram editorial quality. Avoid AI artifacts. Cinematic realism.
    """
```

---

## 6. Duplicate Prevention & History Tracking

### Two-layer dedup

**Layer 1 — Perceptual hash (pHash)**
Before processing any source image, compute its pHash. If within Hamming distance threshold of a previously-processed image, skip. This catches re-saves, slight crops, color adjustments of the same photo.

**Layer 2 — SQLite history**

```sql
CREATE TABLE processed_images (
    id INTEGER PRIMARY KEY,
    source_filename TEXT,
    phash TEXT,
    pack_output_path TEXT,
    shoot_profile JSON,
    images_generated INTEGER,
    generated_at TIMESTAMP,
    version INTEGER DEFAULT 1,
    status TEXT  -- 'completed', 'failed', 'partial'
);
```

### Regeneration Support
- `run carousel pack --regenerate image_001.jpg` — force re-process, creates `image_001_pack_v2/`
- `run carousel pack --continue image_001.jpg` — adds to existing pack (appends carousel_05+)

---

## 7. Caption Pack Generation

After image generation, GPT-4o receives the full image set (or just the shoot profile) and generates a multi-version caption pack.

### caption_pack.md format

```markdown
# Caption Pack — image_001

## Short Form (Instagram grid)
Chasing light and taking up space. ✨

## Medium Form (carousel intro)
Some days the light just hits different. Here's to the moments worth holding onto —
the quiet ones, the confident ones, the ones that feel like yours.

## Long Form (carousel story)
[3-5 sentences telling a mini narrative that works as a carousel caption arc]

## Hashtag Set A — Lifestyle/Editorial
#editorialstyle #lifestylephotography #cinematicrealism #authenticmoments
#austinlife #goldenhour #visualstorytelling

## Hashtag Set B — Reach/Discovery
#ootd #contentcreator #instagramcreator #solotravel #creativelife

## Alt Text (accessibility)
[Generated descriptive alt text for each image in sequence]

## CTA Variations
- "Save this for your next shoot mood board."
- "Which frame is your favorite? Drop it below."
- "Tag someone who makes you feel like this."
```

---

## 8. CLI Commands (Typer)

```bash
# Core
run carousel pack                     # Process all new images in /source
run carousel pack image_001.jpg       # Process single image
run carousel pack --count 6           # Generate 6 images instead of default 4
run carousel pack --zip               # Auto-ZIP completed packs
run carousel pack --regenerate img.jpg # Force reprocess, creates v2

# Shorthand expansions
run +1 image_001.jpg                  # Add one more image to existing pack
run caption pack image_001_pack/      # Regenerate captions only
run caption last 4                    # Caption last 4 generated images

# Status
run status                            # Show processed/pending/failed
run history                           # List all processed packs

# Aesthetic modifiers (future)
run carousel pack --vibe "nighttime rooftop"
run carousel pack --vibe "Barton Springs summer"
run carousel pack --aesthetic "film grain"
```

---

## 9. Metadata Schema (metadata.json per pack)

```json
{
  "pack_id": "image_001_pack",
  "version": 1,
  "source_image": "image_001.jpg",
  "source_phash": "a8f3c2d1...",
  "generated_at": "2026-05-22T14:32:00Z",
  "model_used": "fal-ai/flux-kontext-pro",
  "shoot_profile": { ... },
  "images": [
    {
      "filename": "carousel_01.jpg",
      "prompt": "...",
      "variation": { "pose": "...", "framing": "...", "mood": "..." },
      "generation_time_ms": 4200,
      "seed": 12345
    }
  ],
  "caption_pack": "caption_pack.md",
  "total_cost_usd": 0.24
}
```

---

## 10. MVP Build Path (Fastest Realistic Path)

### Phase 1 — Working Prototype (1–2 days)
- [ ] `scanner.py`: walk `/source`, detect images, compute pHash
- [ ] `db.py`: SQLite setup, check/write processed record
- [ ] `profiler.py`: send image to GPT-4o, return shoot profile JSON
- [ ] `generator.py`: call fal.ai with source image + single variation prompt, save output
- [ ] `captioner.py`: call GPT-4o with profile, write `caption_pack.md`
- [ ] `main.py`: wire it all together with basic CLI
- **Milestone**: `python main.py` processes one image, produces output folder

### Phase 2 — Batch + Variation System (2–3 days)
- [ ] Variation template YAML system
- [ ] Prompt builder combining profile + variations
- [ ] Async batch generation (4 images per pack, parallel requests)
- [ ] `packager.py`: folder org, ZIP export
- [ ] Regenerate + continue flags
- **Milestone**: Full carousel packs, batch processing, dedup working

### Phase 3 — Robustness + Polish (1–2 days)
- [ ] Retry logic with exponential backoff
- [ ] Cost tracking per pack
- [ ] `run status` / `run history` commands
- [ ] Config YAML for defaults
- [ ] Watchdog daemon mode (`run watch`)
- **Milestone**: Production-ready CLI tool

### Phase 4 — Optional UI Layer (future)
- Lightweight FastAPI + HTMX web UI (no frontend build step)
- Or: Textual TUI for terminal-native dashboard
- Or: Electron wrapper (if this becomes a standalone app)

---

## 11. Local-First vs Cloud Considerations

| Concern | Local-First | Cloud API |
|---|---|---|
| Privacy | Source images never leave your machine | Images sent to API |
| Cost | One-time GPU cost (if local gen) | Pay-per-image (~$0.05–0.10/image) |
| Setup | ComfyUI + model downloads (days) | API key, `pip install` (hours) |
| Quality | Highest with right setup | Very good with Flux Kontext |
| Consistency | Full control (IP-Adapter weights) | Model-dependent |
| Scalability | Limited to GPU headroom | Unlimited |

**Recommendation**: Start cloud-API (fal.ai + OpenAI). Plan a local ComfyUI path as v2 for cost reduction at volume. The architecture is the same — just swap `generator.py`'s backend.

---

## 12. Evolution Path

```
v0.1  Script          →  Manual Python run, single image, proof of concept
v0.2  CLI Tool        →  Typer commands, batch, dedup, full pack output
v0.3  Daemon Mode     →  Folder watcher, auto-trigger on drop
v1.0  Desktop App     →  Textual TUI or Electron wrapper
v1.5  RRUMBI Module   →  Integrated into broader creative workflow system
v2.0  Local Gen       →  ComfyUI backend option, zero API cost
v2.5  Style Memory    →  Named aesthetic profiles, "Austin summer mode" etc
v3.0  Web App         →  Multi-user, cloud storage, shareable packs
```

---

## 13. Naming Conventions

| Thing | Convention | Example |
|---|---|---|
| Source images | Original filename preserved | `portrait_session_01.jpg` |
| Pack folder | `{source_stem}_pack` | `portrait_session_01_pack/` |
| Pack folder v2+ | `{source_stem}_pack_v{n}` | `portrait_session_01_pack_v2/` |
| Continuation images | `carousel_{nn}.jpg` | `carousel_01.jpg` |
| Caption file | `caption_pack.md` | static name per pack |
| Metadata | `metadata.json` | static name per pack |
| ZIP export | `{pack_folder}.zip` | `portrait_session_01_pack.zip` |
| SQLite DB | `processed.db` | in project root |

---

## 14. Key Design Principles (Philosophical Alignment)

**Coherence over quantity.** 4 excellent, consistent frames beats 12 random ones. Default generation count is 4. The `--count` flag lets you go deeper.

**The shoot profile is sacred.** Every generation decision flows through it. Garbage in = garbage out. Invest in the GPT-4o vision prompt that extracts it.

**The system should feel like an art director, not a slot machine.** Variation categories are curated. Prompts are crafted. The model has taste baked in.

**Idempotent by default.** Running `run carousel pack` twice should produce the same result as running it once. Nothing gets duplicated unless you ask.

**Metadata is a first-class citizen.** Every image knows where it came from, what prompted it, what it cost, and when it was made. This enables future features: regeneration, continuation, style audit, cost reporting.

---

## 15. First Three Files to Write

If building the MVP tomorrow, write these three first:

1. **`config.yaml`** — establish paths, API keys, defaults
2. **`db.py`** — SQLite schema and hash lookup (the dedup engine)
3. **`profiler.py`** — GPT-4o shoot profile extraction (the brain of the system)

Everything else builds on these three.

---

## Open Questions / Decisions to Make

- **fal.ai vs Replicate** for image generation? (fal.ai has slightly better Flux Kontext access; Replicate has a larger model catalog)
- **4 or 5 images per pack default?** (4 is the Instagram carousel sweet spot; 5+ if including a cover slide)
- **Should the original source image be the cover, or should a generated "hero" image be?**
- **Async parallel generation or sequential?** (Parallel is faster but harder to debug early on)
- **Caption language/tone**: Single tone or multiple options (professional, casual, playful)?
- **ComfyUI timeline**: When does local generation make sense vs API? (Rough break-even: ~200 images/month)
