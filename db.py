"""
db.py — SQLite history tracking and perceptual-hash dedup.

Two guarantees:
  1. is_processed(phash) → True means this source image has a completed pack.
  2. record_pack(...) writes the permanent record after a successful run.

Status values:
  completed   Full successful pack — all images generated and valid.
  partial     Some images generated successfully; others blocked or failed.
  failed      Generation error — no usable images produced.
  blocked     All generated images detected as blocked/invalid placeholders.
  skipped     Source already processed; run was a no-op.
  regenerated New versioned pack created from a previously processed source.
  continued   New images appended to an existing pack.
"""

from __future__ import annotations

import json
import sqlite3
from datetime import datetime
from pathlib import Path
from typing import Optional

DEFAULT_DB = Path("processed.db")


# ---------------------------------------------------------------------------
# Schema
# ---------------------------------------------------------------------------

SCHEMA = """
CREATE TABLE IF NOT EXISTS processed_images (
    id               INTEGER PRIMARY KEY AUTOINCREMENT,
    source_filename  TEXT    NOT NULL,
    source_path      TEXT    NOT NULL,
    phash            TEXT    NOT NULL,
    pack_output_path TEXT,
    pack_version     INTEGER DEFAULT 1,
    shoot_profile    TEXT,           -- JSON blob
    images_generated INTEGER DEFAULT 0,
    images_blocked   INTEGER DEFAULT 0,
    generated_at     TEXT,           -- ISO-8601 UTC
    status           TEXT    DEFAULT 'pending'
);
"""

# All valid status values — enforced at the application layer
VALID_STATUSES = frozenset({
    "pending", "completed", "partial", "failed",
    "blocked", "skipped", "regenerated", "continued",
})


def init_db(db_path: Path = DEFAULT_DB) -> None:
    """
    Create the database and table if they don't exist yet, then run
    any pending column migrations so existing processed.db files are
    automatically brought up to the current schema.

    Migrations are idempotent — safe to call on every startup.
    Never requires deleting processed.db manually.
    """
    conn = sqlite3.connect(db_path)

    # Create table with full current schema (no-op if it already exists)
    conn.executescript(SCHEMA)
    conn.commit()

    # Discover which columns actually exist in this DB file
    existing_cols = {
        row[1]  # row[1] = column name from PRAGMA table_info
        for row in conn.execute("PRAGMA table_info(processed_images)").fetchall()
    }

    # Columns added in Phase 3 — each entry is (column_name, column_definition)
    # Add new columns here as the schema evolves; existing DBs will auto-migrate.
    migrations: list[tuple[str, str]] = [
        ("pack_version",   "INTEGER DEFAULT 1"),
        ("images_blocked", "INTEGER DEFAULT 0"),
    ]

    for col_name, col_def in migrations:
        if col_name not in existing_cols:
            conn.execute(
                f"ALTER TABLE processed_images ADD COLUMN {col_name} {col_def}"
            )
            # Don't print here — init_db is called silently at startup

    conn.commit()
    conn.close()


# ---------------------------------------------------------------------------
# Dedup check
# ---------------------------------------------------------------------------

def is_processed(phash: str, db_path: Path = DEFAULT_DB) -> bool:
    """
    Return True if a completed or regenerated pack already exists for this
    perceptual hash. Partial/failed packs do NOT count as processed —
    the source image should be re-processable.
    """
    conn = sqlite3.connect(db_path)
    row = conn.execute(
        "SELECT id FROM processed_images WHERE phash = ? AND status IN ('completed', 'regenerated')",
        (phash,),
    ).fetchone()
    conn.close()
    return row is not None


# ---------------------------------------------------------------------------
# Write record
# ---------------------------------------------------------------------------

def record_pack(
    *,
    source_filename: str,
    source_path: Path,
    phash: str,
    pack_output_path: Path,
    shoot_profile: dict,
    images_generated: int,
    images_blocked: int = 0,
    status: str = "completed",
    pack_version: int = 1,
    db_path: Path = DEFAULT_DB,
) -> int:
    """
    Insert a pack record into the history database.
    Returns the new row id.
    """
    if status not in VALID_STATUSES:
        raise ValueError(f"Invalid status '{status}'. Must be one of: {sorted(VALID_STATUSES)}")

    conn = sqlite3.connect(db_path)
    cur = conn.execute(
        """
        INSERT INTO processed_images
            (source_filename, source_path, phash, pack_output_path, pack_version,
             shoot_profile, images_generated, images_blocked, generated_at, status)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (
            source_filename,
            str(source_path),
            phash,
            str(pack_output_path),
            pack_version,
            json.dumps(shoot_profile, indent=2),
            images_generated,
            images_blocked,
            datetime.utcnow().isoformat(),
            status,
        ),
    )
    row_id = cur.lastrowid
    conn.commit()
    conn.close()
    return row_id


def update_pack_status(
    row_id: int,
    status: str,
    images_generated: Optional[int] = None,
    images_blocked: Optional[int] = None,
    db_path: Path = DEFAULT_DB,
) -> None:
    """Update the status (and optionally image counts) of an existing pack record."""
    if status not in VALID_STATUSES:
        raise ValueError(f"Invalid status '{status}'. Must be one of: {sorted(VALID_STATUSES)}")

    fields = ["status = ?"]
    values: list = [status]

    if images_generated is not None:
        fields.append("images_generated = ?")
        values.append(images_generated)
    if images_blocked is not None:
        fields.append("images_blocked = ?")
        values.append(images_blocked)

    values.append(row_id)
    conn = sqlite3.connect(db_path)
    conn.execute(f"UPDATE processed_images SET {', '.join(fields)} WHERE id = ?", values)
    conn.commit()
    conn.close()


# ---------------------------------------------------------------------------
# Read / status helpers
# ---------------------------------------------------------------------------

def get_all_packs(db_path: Path = DEFAULT_DB) -> list[dict]:
    """Return all pack records as a list of dicts (newest first)."""
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    rows = conn.execute(
        "SELECT * FROM processed_images ORDER BY id DESC"
    ).fetchall()
    conn.close()
    return [dict(r) for r in rows]


# ---------------------------------------------------------------------------
# Image hashing
# ---------------------------------------------------------------------------

def compute_phash(image_path: Path) -> str:
    """Compute a perceptual hash for the given image file."""
    import imagehash
    from PIL import Image

    img = Image.open(image_path).convert("RGB")
    return str(imagehash.phash(img))

