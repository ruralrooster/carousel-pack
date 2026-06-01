# PVI-ARCH-001 — Archive Confirmation
**Benchmark ID:** PVI-ARCH-001
**Phase archived:** Phase A — Condition C0 (null reference runs only)
**Archive date:** 2026-05-31
**Autonomous Creative / carousel-pack**

---

## Archive Record

| Field | Value |
|-------|-------|
| Archive path | `archives/pvi_arch_001/pvi_arch_001_C0_outputs_2026-05-31.zip` |
| Archive size | 4.7 MB |
| Archived runs | C0-A1, C0-A2 |
| Total files | 26 (12 files per run + 1 original.jpg each = 26 total) |
| Total generated frames | 16 (8 per run × 2 runs) |
| Archive format | ZIP |

## Contents

**Run C0-A1** (`output/pvi_arch_C0_A1/`):
- `carousel_01.jpg` through `carousel_08.jpg` — 8 generated frames
- `original.jpg` — source reference
- `shoot_profile.json` — extracted shoot profile
- `metadata.json` — generation metadata
- `caption_pack.md` — generated captions

**Run C0-A2** (`output/pvi_arch_C0_A2/`):
- `carousel_01.jpg` through `carousel_08.jpg` — 8 generated frames
- `original.jpg` — source reference
- `shoot_profile.json` — extracted shoot profile
- `metadata.json` — generation metadata
- `caption_pack.md` — generated captions

## Conditions at Archive Time

- **EVOLUTION.md consulted:** No — arch scoring was performed in isolation per §7 protocol
- **Raw verdict written:** Yes — `benchmarks/PVI-ARCH-001_C0_HALT_GATE_REVIEW.md` (2026-05-31)
- **Halt gate review complete:** Yes — 2/2 arch at frame 8; Source-Primacy halt triggered
- **Benchmark status:** `invalidated — source-confounded`
- **Phase B executed:** No — halt gate fired after Phase A

## Phase B Status

Phase B (C1, C2, C3 isolation conditions) was not executed. No Phase B output directories exist. This archive covers Phase A only — the C0 null reference runs that triggered the halt.

The Phase B templates, configs, and run sheet are present in the repository but no generation occurred under those conditions. They are preserved as design artifacts for the successor benchmark (PVI-ARCH-002).

## Governance Reference

- Halt decision: `benchmarks/PVI-ARCH-001_HALT_DECISION.md`
- C0 frame review: `benchmarks/PVI-ARCH-001_C0_HALT_GATE_REVIEW.md`
- Benchmark document: `benchmarks/PROMPT_VOCABULARY_ISOLATION_ARCH_BENCHMARK.md` (status: invalidated)

---

*Archive confirmation created 2026-05-31. Benchmark ID: PVI-ARCH-001.*
*Governing spec: `PROMPT_VOCABULARY_ISOLATION_ARCH_BENCHMARK.md` §8 Source-Primacy Outcome.*
*This document satisfies the `pvi_arch_001_archive_confirmed` gate condition.*
