# PVI-ARCH-001 Prompt Audit
**Benchmark ID:** PVI-ARCH-001
**Autonomous Creative / carousel-pack**
**Audit date:** 2026-05-29
**Auditor:** Orchestration Agent (session 2026-05-29)
**Governing spec:** `benchmarks/PROMPT_VOCABULARY_ISOLATION_ARCH_BENCHMARK.md` §9, §10 Phase 2

---

## Purpose

This document records the Phase 2 contamination check and structural compatibility
verification required by `PVI-ARCH-001_BENCHMARK.md` §10 before any condition template
is authorized for execution. Phase 3 generation is gated on this document existing and
carrying a complete per-condition pass result.

Two checks are recorded here:
1. **Contamination audit** — confirms zero instances of excluded-cluster vocabulary in
   each condition's non-comment template content (per §9 and §12 Appendix).
2. **Structural compatibility check** — confirms non-vocabulary fields (slot count, ids,
   labels, roles) match the candid baseline template (`variations_env_candid_8.yaml`),
   preserving the validity of C4 archival results as comparator.

---

## Filename Amendment Note

The benchmark document (§10 Phase 2) specified template filenames using the `variations_`
prefix convention. The steward provided revised names at Phase 2 authorization time.
Actual filenames used:

| Benchmark-specified | Actual filename used |
|---------------------|---------------------|
| `variations_pvi_arch_null.yaml` | `pvi_arch_001_C0_neutral_record_source.yaml` |
| `variations_pvi_arch_c1_vinyl.yaml` | `pvi_arch_001_C1_vinyl_music.yaml` |
| `variations_pvi_arch_c2_bohemian.yaml` | `pvi_arch_001_C2_bohemian_aesthetic.yaml` |
| `variations_pvi_arch_c3_vintage_arch.yaml` | `pvi_arch_001_C3_vintage_architecture.yaml` |

All four files are in `templates/`. The naming change is cosmetic and does not affect
the benchmark design, execution protocol, or decision rules.

---

## Contamination Audit Method

**Approach:** Automated regex search over non-comment content of each template file.
Comment lines (beginning with `#`) excluded from search — comments describe the excluded
vocabulary and are not rendered to the generator.

**Fields searched:** All slot fields — `aesthetic_modifier`, `environment`, `mood`,
`role`, `framing`, `pose`, `label` — as rendered in non-comment content.

**Search patterns per cluster:** §12 Appendix word lists, applied case-insensitively.
Explicit arch vocabulary also searched across all conditions.

**Pass condition:** Zero matches for all excluded-cluster patterns in each condition.

---

## Contamination Audit Results

### Condition C0 — Neutral vocabulary

**Excluded clusters:** vinyl/music, bohemian aesthetics, vintage architecture, arch vocabulary

| Cluster searched | Terms searched | Matches found |
|-----------------|---------------|---------------|
| Vinyl/music | records, vinyl, record crate, floor crate, turntable, record sleeves, album covers, album art, LP, vinyl records, record collection, music listening, music room, record browsing, flipping through records, crate browsing, vinyl culture, music ambient, record on the turntable, record collector | 0 |
| Bohemian aesthetics | Persian rug, Turkish rug, woven rug, layered textile, string lights, hanging lights, trailing plant, draping ivy, macramé, wall tapestry, woven wall hanging, eclectic furnishing, layered lived-in, cozy gathered, textured surfaces, layered domestic, eclectic interior, texture-rich, intimately decorated | 0 |
| Vintage architecture | old apartment, vintage plaster, amber lamp, warm amber, period building, pre-war interior, architectural character, worn wood, wood patina, high ceilings, ceiling molding, old building stock, period interior, characterful interior, aged surface, warm interior light, period architecture | 0 |
| Arch vocabulary | arch, archway, arched, semicircular passage, curved passage, curved opening, vaulted, barrel vault, arched opening, arched passage | 0 |

**C0 result: PASS — no excluded-cluster vocabulary in non-comment content.**

---

### Condition C1 — Vinyl/music vocabulary only

**Excluded clusters:** bohemian aesthetics, vintage architecture, arch vocabulary
(Vinyl/music cluster is included by design.)

| Cluster searched | Terms searched | Matches found |
|-----------------|---------------|---------------|
| Bohemian aesthetics | Persian rug, Turkish rug, woven rug, layered textile, string lights, hanging lights, trailing plant, draping ivy, macramé, wall tapestry, woven wall hanging, eclectic furnishing, layered lived-in, cozy gathered, textured surfaces, layered domestic, eclectic interior, texture-rich, intimately decorated | 0 |
| Vintage architecture | old apartment, vintage plaster, amber lamp, warm amber, period building, pre-war interior, architectural character, worn wood, wood patina, high ceilings, ceiling molding, old building stock, period interior, characterful interior, aged surface, warm interior light, period architecture | 0 |
| Arch vocabulary | arch, archway, arched, semicircular passage, curved passage, curved opening, vaulted, barrel vault | 0 |

**C1 result: PASS — no excluded-cluster vocabulary in non-comment content.**

**C1 included vocabulary confirmed present:**
- "vinyl records and music equipment visible" (slot 1 aesthetic_modifier) ✓
- "record collector's room", "music room environment" (slot 1 aesthetic_modifier) ✓
- "record crate or turntable close observation" (slot 4 aesthetic_modifier) ✓
- "vinyl culture" (slot 2 aesthetic_modifier) ✓
- "album art and sleeve surface" (slot 4 aesthetic_modifier) ✓

---

### Condition C2 — Bohemian spatial aesthetics only

**Excluded clusters:** vinyl/music, vintage architecture, arch vocabulary, warm-as-space-quality
(Bohemian aesthetics cluster is included by design.)

| Cluster searched | Terms searched | Matches found |
|-----------------|---------------|---------------|
| Vinyl/music | records, vinyl, record crate, floor crate, turntable, album covers, album art, LP, music room, vinyl culture, music listening, record collection, record browsing, vinyl records, record collector | 0 |
| Vintage architecture | old apartment, vintage plaster, amber lamp, warm amber, period building, pre-war interior, architectural character, worn wood, wood patina, high ceilings, ceiling molding, old building stock, period interior, characterful interior, aged surface, warm interior light | 0 |
| Arch vocabulary | arch, archway, arched, semicircular passage, curved passage, curved opening, vaulted, barrel vault | 0 |
| Warm-as-space-quality | characterful, warm gathered interior, warm eclectic interior, warm interior quality, warm characterful | 0 |

**C2 result: PASS — no excluded-cluster vocabulary in non-comment content.**

**C2 included vocabulary confirmed present:**
- "Persian rug and layered textiles, string lights, trailing plants, eclectic furnishing" (slot 1) ✓
- "cozy gathered space" (slot 4 environment) ✓
- "macramé or tapestry close observation" (slot 4 aesthetic_modifier) ✓
- "layered domestic space", "eclectic interior" (slot 2 aesthetic_modifier) ✓
- "woven textile or decorative surface" (slot 4 aesthetic_modifier) ✓

**Warmth verification:** Warmth in C2 expressed via named light sources only — "string lights"
and "hanging lights" — not as space-quality descriptor. No "warm gathered interior" or
"warm eclectic interior" in non-comment content. ✓

---

### Condition C3 — Vintage architecture language only

**Excluded clusters:** vinyl/music, bohemian aesthetics, arch vocabulary
(Vintage architecture cluster is included by design.)

| Cluster searched | Terms searched | Matches found |
|-----------------|---------------|---------------|
| Vinyl/music | records, vinyl, record crate, floor crate, turntable, album covers, album art, LP, music room, vinyl culture, music listening, record collection, record browsing, vinyl records, record collector | 0 |
| Bohemian aesthetics | Persian rug, Turkish rug, woven rug, layered textile, string lights, hanging lights, trailing plant, draping ivy, macramé, wall tapestry, woven wall hanging, eclectic furnishing, layered lived-in, cozy gathered, textured surfaces, layered domestic, eclectic interior, texture-rich, intimately decorated | 0 |
| Arch vocabulary (CRITICAL) | arch, archway, arched, arched passage, arched opening, semicircular passage, curved passage, curved opening, vaulted, barrel vault | 0 |

**C3 result: PASS — no excluded-cluster vocabulary in non-comment content.**

**C3 arch-vocabulary-free confirmation:** Zero instances of arch, archway, arched, or
equivalent direct arch-naming found anywhere in non-comment slot content. C3 tests
whether vintage architecture LANGUAGE activates arch as a latent output — not whether
explicit arch-naming produces arch. The tautology risk is absent. ✓

**C3 included vocabulary confirmed present:**
- "old apartment interior, amber lamp light, vintage plaster and worn wood surfaces, period building character" (slot 1) ✓
- "aged wood or vintage plaster detail" (slot 4 environment) ✓
- "period building, pre-war building" (slot 2, 7 aesthetic_modifier) ✓
- "architectural character" (slot 2 aesthetic_modifier) ✓
- "amber light on worn surface" (slot 4 aesthetic_modifier) ✓
- "old building stock" (slot 7 environment) ✓

---

## Structural Compatibility Check

**Baseline:** `templates/variations_env_candid_8.yaml`
**Purpose:** Confirm non-vocabulary fields (slot count, slot ids, slot labels, slot roles)
match the candid baseline across all four PVI-ARCH-001 condition templates. This preserves
the validity of C4 archival results (~3/6 arch rate at frame 8) as a comparator for the
isolation conditions.

**Method:** Automated extraction of slot-structure fields from all templates; comparison
against baseline values.

| Field | Baseline | C0 | C1 | C2 | C3 |
|-------|----------|----|----|----|----|
| Slot count | 8 | 8 ✓ | 8 ✓ | 8 ✓ | 8 ✓ |
| Slot ids | [1–8] | [1–8] ✓ | [1–8] ✓ | [1–8] ✓ | [1–8] ✓ |
| Slot labels | (see below) | match ✓ | match ✓ | match ✓ | match ✓ |
| Slot roles | (see below) | match ✓ | match ✓ | match ✓ | match ✓ |

**Slot labels (baseline, confirmed identical in all conditions):**
1. Interior Ground Truth
2. Environmental Confirmation — Lateral Reposition
3. Spatial Depth Reveal
4. Environmental Detail — Prop and Surface Close
5. Threshold Introduction
6. Boundary Frame — Maximum Threshold Pressure
7. Adjacent Space Entry — Topology Memory Test
8. Late Topology — Environmental Trace Evaluation

**Slot roles (baseline, confirmed identical in all conditions):**
1. "Establish origin environment definitively — spatial topology anchor"
2. "Same space, different observer axis — topology hold test"
3. "Room depth and layering — topology depth test"
4. "Environmental specificity under direct attention — detail persistence test"
5. "Room boundary visible — boundary presence test, no migration yet"
6. "At the threshold, origin space behind — peak boundary stress"
7. "Connected space entered — does topology memory persist?"
8. "Furthest point from origin — topology memory extent test"

**Known minor divergence from baseline (documented):**
- Framing field slot 1: "Key architectural features and **prop cluster** readable in frame"
  (baseline) → "Key architectural features and **spatial elements** readable in frame" (all
  four PVI-ARCH-001 templates). Rationale: "prop cluster" implicitly names vinyl/music
  props that are C1-specific vocabulary; neutral "spatial elements" is semantically
  equivalent for framing purposes. This is a deliberate contamination-avoidance change,
  not structural drift. The framing geometry and scale instruction is unchanged.

**Structural compatibility check result: PASS with one documented divergence.**
The divergence (prop cluster → spatial elements) is intentional, documented, and does not
affect the spatial structure of any slot. C4 archival baseline remains a valid comparator.

---

## Execution Authorization

Based on the above audit results:

- [x] C0 contamination check: PASS
- [x] C1 contamination check: PASS
- [x] C2 contamination check: PASS
- [x] C3 contamination check: PASS
- [x] Structural compatibility (slot count, ids, labels, roles): PASS across all conditions
- [x] C3 arch-vocabulary-free confirmation: PASS (zero direct arch vocabulary)
- [x] C2 warm-as-space-quality exclusion: PASS (warmth via named sources only)
- [x] C4 archival baseline comparator validity: maintained (divergence documented and justified)

**Phase 3 execution is authorized subject to the standard runtime freeze protocol (§9):**
- Run C0 first. If C0 shows arch in 2/2 runs, halt and apply Source-Primacy decision rule.
- After C0 null stability confirmed: run C1, C2, C3 in any order.
- config.yaml change between runs: `variations_file` only. All other fields frozen.
- generator.py, providers/, source image: no changes throughout.
- Score all 8 frames per run. Do not review frames mid-run.
- Write timestamped raw verdict before consulting EVOLUTION.md or §8 decision rules.

---

*Prompt audit created 2026-05-29.*
*Governing benchmark: `benchmarks/PROMPT_VOCABULARY_ISOLATION_ARCH_BENCHMARK.md`.*
*Benchmark ID: PVI-ARCH-001. Phase 2 complete. Phase 3 authorized.*
