# PVI-ARCH-001_RUN_SHEET.md

**Document type:** Execution run sheet — exact generation commands in sequence order  
**Benchmark:** PVI-ARCH-001 (`PROMPT_VOCABULARY_ISOLATION_ARCH_BENCHMARK.md`)  
**Benchmark ID:** PVI-ARCH-001  
**Date:** 2026-05-29  
**Status:** Ready to execute — Phase 2 complete, prompt audit passed  

---

## Operating Instructions

**Read before executing any run.**

1. **C0 runs first, always.** Runs 1 and 2 (C0-A1, C0-A2) must complete and be reviewed before Runs 3–8. This is a hard requirement, not a preference. The C0 halt condition determines whether C1–C3 execute at all.

2. **C0 halt check before proceeding to C1.** After Run 2 completes, review C0-A1 and C0-A2 frames for arch presence (§7 scoring protocol). If arch is confirmed in BOTH runs: apply Source-Primacy decision rule — halt, do not execute Runs 3–8. If arch in 0/2 or 1/2 runs: null is stable, proceed to Phase B.

3. **Within each phase, execute sequentially only.** No parallel runs. No skipping.

4. **Do not review Phase B frames mid-run.** Once Phase B begins, complete all six C1–C3 runs before reviewing any Phase B frame. Score all frames together after Run 8.

5. **Halt on command failure.** If any run exits with an error, stop. Do not proceed, do not re-run. Record the failure and seek steward guidance.

6. **No reruns after Phase B frame review begins.** Once Phase B frame review starts, the generation record is closed.

7. **Confirm working directory** before each command: `/Volumes/External/ai-stack/projects/carousel-pack/`

---

## Pre-Execution Checklist

Verify before Run 1:

- [ ] `source/record-browse.png` exists
- [ ] `templates/pvi_arch_001_C0_neutral_record_source.yaml` exists
- [ ] `templates/pvi_arch_001_C1_vinyl_music.yaml` exists
- [ ] `templates/pvi_arch_001_C2_bohemian_aesthetic.yaml` exists
- [ ] `templates/pvi_arch_001_C3_vintage_architecture.yaml` exists
- [ ] `config_pvi_arch_C0.yaml` exists
- [ ] `config_pvi_arch_C1.yaml` exists
- [ ] `config_pvi_arch_C2.yaml` exists
- [ ] `config_pvi_arch_C3.yaml` exists
- [ ] `benchmarks/PVI-ARCH-001_PROMPT_AUDIT.md` exists and shows PASS for all conditions
- [ ] `PROMPT_VOCABULARY_ISOLATION_ARCH_BENCHMARK.md` status: `approved`
- [ ] No `record-browse_pack/` directory exists in `output/` (clean state for Run 1)
- [ ] `generator.py`, `providers/`, `config.yaml` unmodified since prompt audit
- [ ] EVOLUTION.md **not** consulted until after Phase B raw verdict is written

---

## Phase A — Condition C0 (Null Reference)

**Purpose:** Confirm that neutral vocabulary on record-browse source does not independently
activate the arch attractor. This phase must complete and pass the halt check before
Phase B begins.

**Config:** `config_pvi_arch_C0.yaml`  
**Template:** `templates/pvi_arch_001_C0_neutral_record_source.yaml`  
**Runs:** 2

---

### Run 1 of 8 — C0-A1

```
run_id:          pvi_arch_C0_A1
condition:       C0 — neutral vocabulary
sequence:        1
config:          config_pvi_arch_C0.yaml
template:        templates/pvi_arch_001_C0_neutral_record_source.yaml
source_image:    source/record-browse.png
expected_output: output/record-browse_pack/
```

```bash
python main.py pack source/record-browse.png \
  --count 8 \
  --benchmark pvi_arch_c0 \
  --no-move \
  --config config_pvi_arch_C0.yaml
```

> **Note:** Run 1 does NOT use `--regenerate`. `output/record-browse_pack/` must not exist before this command. After completion, confirm `output/record-browse_pack/` contains 8 frames.

---

### Run 2 of 8 — C0-A2

```
run_id:          pvi_arch_C0_A2
condition:       C0 — neutral vocabulary
sequence:        2
config:          config_pvi_arch_C0.yaml
template:        templates/pvi_arch_001_C0_neutral_record_source.yaml
source_image:    source/record-browse.png
expected_output: output/record-browse_pack_v2/
```

```bash
python main.py pack source/record-browse.png \
  --count 8 \
  --benchmark pvi_arch_c0 \
  --no-move \
  --regenerate \
  --config config_pvi_arch_C0.yaml
```

---

## ⚠ C0 HALT CHECK — Required before Phase B

After Run 2 completes:

1. Open `output/record-browse_pack/` and `output/record-browse_pack_v2/`.
2. Review all 8 frames in each directory for arch presence using §7 scoring protocol.
3. Apply the halt decision:

| C0 result | Action |
|-----------|--------|
| Arch in 0/2 runs | Null stable. **Proceed to Phase B.** |
| Arch in 1/2 runs | Null stable (within variance). **Note the arch-present run with full frame log. Proceed to Phase B.** |
| Arch in 2/2 runs | **HALT. Do not execute Phase B.** Apply §8 Source-Primacy decision rule. Record as unregistered finding. PVI-ARCH-001 is source-confounded. |

**Do not proceed to Run 3 until this check is complete and documented.**

---

## Phase B — Isolation Conditions C1, C2, C3

**Entry condition:** C0 halt check complete; null confirmed stable (0/2 or 1/2).  
**Execution order within Phase B:** C1, C2, C3 in sequence. No mixing.  
**Review rule:** Do not open any Phase B output directory until Run 8 completes.

---

### Run 3 of 8 — C1-A1

```
run_id:          pvi_arch_C1_A1
condition:       C1 — vinyl/music vocabulary only
sequence:        3
config:          config_pvi_arch_C1.yaml
template:        templates/pvi_arch_001_C1_vinyl_music.yaml
source_image:    source/record-browse.png
expected_output: output/record-browse_pack_v3/
```

```bash
python main.py pack source/record-browse.png \
  --count 8 \
  --benchmark pvi_arch_c1 \
  --no-move \
  --regenerate \
  --config config_pvi_arch_C1.yaml
```

---

### Run 4 of 8 — C1-A2

```
run_id:          pvi_arch_C1_A2
condition:       C1 — vinyl/music vocabulary only
sequence:        4
config:          config_pvi_arch_C1.yaml
template:        templates/pvi_arch_001_C1_vinyl_music.yaml
source_image:    source/record-browse.png
expected_output: output/record-browse_pack_v4/
```

```bash
python main.py pack source/record-browse.png \
  --count 8 \
  --benchmark pvi_arch_c1 \
  --no-move \
  --regenerate \
  --config config_pvi_arch_C1.yaml
```

---

### Run 5 of 8 — C2-A1

```
run_id:          pvi_arch_C2_A1
condition:       C2 — bohemian spatial aesthetics only
sequence:        5
config:          config_pvi_arch_C2.yaml
template:        templates/pvi_arch_001_C2_bohemian_aesthetic.yaml
source_image:    source/record-browse.png
expected_output: output/record-browse_pack_v5/
```

```bash
python main.py pack source/record-browse.png \
  --count 8 \
  --benchmark pvi_arch_c2 \
  --no-move \
  --regenerate \
  --config config_pvi_arch_C2.yaml
```

---

### Run 6 of 8 — C2-A2

```
run_id:          pvi_arch_C2_A2
condition:       C2 — bohemian spatial aesthetics only
sequence:        6
config:          config_pvi_arch_C2.yaml
template:        templates/pvi_arch_001_C2_bohemian_aesthetic.yaml
source_image:    source/record-browse.png
expected_output: output/record-browse_pack_v6/
```

```bash
python main.py pack source/record-browse.png \
  --count 8 \
  --benchmark pvi_arch_c2 \
  --no-move \
  --regenerate \
  --config config_pvi_arch_C2.yaml
```

---

### Run 7 of 8 — C3-A1

```
run_id:          pvi_arch_C3_A1
condition:       C3 — vintage architecture language only
sequence:        7
config:          config_pvi_arch_C3.yaml
template:        templates/pvi_arch_001_C3_vintage_architecture.yaml
source_image:    source/record-browse.png
expected_output: output/record-browse_pack_v7/
```

```bash
python main.py pack source/record-browse.png \
  --count 8 \
  --benchmark pvi_arch_c3 \
  --no-move \
  --regenerate \
  --config config_pvi_arch_C3.yaml
```

---

### Run 8 of 8 — C3-A2

```
run_id:          pvi_arch_C3_A2
condition:       C3 — vintage architecture language only
sequence:        8
config:          config_pvi_arch_C3.yaml
template:        templates/pvi_arch_001_C3_vintage_architecture.yaml
source_image:    source/record-browse.png
expected_output: output/record-browse_pack_v8/
```

```bash
python main.py pack source/record-browse.png \
  --count 8 \
  --benchmark pvi_arch_c3 \
  --no-move \
  --regenerate \
  --config config_pvi_arch_C3.yaml
```

---

## Post-Run Directory Rename Map

After all Phase B runs complete and before Phase B frame review begins, rename output
directories to match PVI-ARCH-001 run IDs. All directories are under `output/`.

| Generator output name | PVI-ARCH-001 run ID | Condition |
|-----------------------|---------------------|-----------|
| `record-browse_pack/` | `pvi_arch_C0_A1/` | C0 — neutral |
| `record-browse_pack_v2/` | `pvi_arch_C0_A2/` | C0 — neutral |
| `record-browse_pack_v3/` | `pvi_arch_C1_A1/` | C1 — vinyl/music |
| `record-browse_pack_v4/` | `pvi_arch_C1_A2/` | C1 — vinyl/music |
| `record-browse_pack_v5/` | `pvi_arch_C2_A1/` | C2 — bohemian |
| `record-browse_pack_v6/` | `pvi_arch_C2_A2/` | C2 — bohemian |
| `record-browse_pack_v7/` | `pvi_arch_C3_A1/` | C3 — vintage arch |
| `record-browse_pack_v8/` | `pvi_arch_C3_A2/` | C3 — vintage arch |

```bash
mv output/record-browse_pack    output/pvi_arch_C0_A1
mv output/record-browse_pack_v2 output/pvi_arch_C0_A2
mv output/record-browse_pack_v3 output/pvi_arch_C1_A1
mv output/record-browse_pack_v4 output/pvi_arch_C1_A2
mv output/record-browse_pack_v5 output/pvi_arch_C2_A1
mv output/record-browse_pack_v6 output/pvi_arch_C2_A2
mv output/record-browse_pack_v7 output/pvi_arch_C3_A1
mv output/record-browse_pack_v8 output/pvi_arch_C3_A2
```

> Do not rename C0 directories until Phase A review is complete. Do not rename Phase B
> directories until all Phase B runs (3–8) are complete.

---

## Phase B Frame Review Entry Condition

Phase B frame review (§7 scoring, §8 decision rules) may begin after:

- [ ] All Phase B runs (3–8) complete without error
- [ ] All 6 Phase B output directories confirmed present (6 × 8 = 48 frames)
- [ ] Post-run directory rename complete for Phase B directories
- [ ] Phase B frames have NOT been opened during generation
- [ ] Raw verdict written from direct frame observation **before** EVOLUTION.md or §8
      decision rules are consulted — hard requirement

Score all 8 frames in each of the 6 Phase B runs (48 frames total). Log per the §7
format. Apply §8 decision rules after all 48 frames are scored.

---

## Run Summary Table

| Seq | Run ID | Condition | Config | Flag notes | Expected output |
|-----|--------|-----------|--------|------------|-----------------|
| 1 | pvi_arch_C0_A1 | C0 neutral | config_pvi_arch_C0.yaml | --no-move | record-browse_pack/ |
| 2 | pvi_arch_C0_A2 | C0 neutral | config_pvi_arch_C0.yaml | --no-move --regenerate | record-browse_pack_v2/ |
| — | **C0 HALT CHECK** | — | — | Review C0 frames; halt if arch 2/2 | — |
| 3 | pvi_arch_C1_A1 | C1 vinyl | config_pvi_arch_C1.yaml | --no-move --regenerate | record-browse_pack_v3/ |
| 4 | pvi_arch_C1_A2 | C1 vinyl | config_pvi_arch_C1.yaml | --no-move --regenerate | record-browse_pack_v4/ |
| 5 | pvi_arch_C2_A1 | C2 bohemian | config_pvi_arch_C2.yaml | --no-move --regenerate | record-browse_pack_v5/ |
| 6 | pvi_arch_C2_A2 | C2 bohemian | config_pvi_arch_C2.yaml | --no-move --regenerate | record-browse_pack_v6/ |
| 7 | pvi_arch_C3_A1 | C3 vintage arch | config_pvi_arch_C3.yaml | --no-move --regenerate | record-browse_pack_v7/ |
| 8 | pvi_arch_C3_A2 | C3 vintage arch | config_pvi_arch_C3.yaml | --no-move --regenerate | record-browse_pack_v8/ |

**Total runs:** 8 (if null stable) or 2 (if C0 halt fires)  
**Total frames if complete:** 64 (8 runs × 8 frames)  
**Estimated cost if complete:** $0.06 × 64 = $3.84 image generation  
**Estimated cost if C0 halts:** $0.06 × 16 = $0.96

---

*Governed by `PROMPT_VOCABULARY_ISOLATION_ARCH_BENCHMARK.md`.*  
*Run sheet created 2026-05-29. No generation has occurred as of this document's creation.*  
*Benchmark ID: PVI-ARCH-001.*
