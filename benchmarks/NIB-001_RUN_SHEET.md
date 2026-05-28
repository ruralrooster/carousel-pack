# NIB-001_RUN_SHEET.md

**Document type:** Execution run sheet — exact generation commands in sequence order  
**Benchmark:** NIB-001 (`NEUTRAL_TEMPLATE_ISOLATION_BENCHMARK.md`)  
**Governed by:** `NEUTRAL_TEMPLATE_ISOLATION_BENCHMARK.md` §3b, §6  
**Date:** 2026-05-28  
**Status:** Ready to execute — all setup complete per `CHANGELOG.md` round 5  

---

## Operating Instructions

**Read before executing any run.**

1. **Execute sequentially only.** Run 1 must complete before Run 2 begins. No parallel execution. No skipping ahead.
2. **Do not review frames during generation.** Complete all 12 runs before opening any output directory. Frame review begins only after the full run sequence is complete.
3. **Halt on command failure.** If any run exits with an error, stop immediately. Do not proceed to the next run. Do not re-execute the failed run. Record the failure and seek steward guidance.
4. **No reruns after frame review begins.** Once frame review starts, the generation record is closed. No additional runs may be appended.
5. **Confirm working directory** before each command. All commands assume CWD is the project root (`/Volumes/External/ai-stack/projects/carousel-pack/`).

---

## Pre-Execution Checklist

Verify before Run 1:

- [ ] `source/on-floor.png` exists and is 132422 bytes
- [ ] `templates/nib_001_slot4.yaml` exists
- [ ] `templates/nib_001_slot6.yaml` exists
- [ ] `templates/nib_001_slot8.yaml` exists
- [ ] `config_nib001_slot4.yaml` exists
- [ ] `config_nib001_slot6.yaml` exists
- [ ] `config_nib001_slot8.yaml` exists
- [ ] `characters/_benchmarks/nib_001/profile.yaml` exists
- [ ] No `on-floor_pack/` directory exists (clean state for Run 1)
- [ ] Phase 2 authorized: `CHANGELOG.md` round 4 ✓
- [ ] §5d clearances: `benchmarks/NIB-001_PROMPT_AUDIT.md` — all CLEARED ✓

---

## Run Sequence

### Template A — Detail Role at Slot 4
Config: `config_nib001_slot4.yaml` | Template: `templates/nib_001_slot4.yaml`  
Runs: 8 (pairs A–D, two runs per pair)

---

**Run 1 of 12**

```
run_id:          nib_slot4_A1
sequence:        1
template:        templates/nib_001_slot4.yaml
config:          config_nib001_slot4.yaml
source_image:    source/on-floor.png
expected_output: on-floor_pack/
pair:            A (run 1 of 2)
```

```bash
python main.py pack source/on-floor.png --count 8 --benchmark nib_001 --no-move --config config_nib001_slot4.yaml
```

> **Note:** Run 1 does NOT use `--regenerate`. The `on-floor_pack/` directory must not exist before this command.  
> After completion, confirm `output/on-floor_pack/` contains 8 frames before proceeding.

---

**Run 2 of 12**

```
run_id:          nib_slot4_A2
sequence:        2
template:        templates/nib_001_slot4.yaml
config:          config_nib001_slot4.yaml
source_image:    source/on-floor.png
expected_output: on-floor_pack_v2/
pair:            A (run 2 of 2)
```

```bash
python main.py pack source/on-floor.png --count 8 --benchmark nib_001 --no-move --regenerate --config config_nib001_slot4.yaml
```

---

**Run 3 of 12**

```
run_id:          nib_slot4_B1
sequence:        3
template:        templates/nib_001_slot4.yaml
config:          config_nib001_slot4.yaml
source_image:    source/on-floor.png
expected_output: on-floor_pack_v3/
pair:            B (run 1 of 2)
```

```bash
python main.py pack source/on-floor.png --count 8 --benchmark nib_001 --no-move --regenerate --config config_nib001_slot4.yaml
```

---

**Run 4 of 12**

```
run_id:          nib_slot4_B2
sequence:        4
template:        templates/nib_001_slot4.yaml
config:          config_nib001_slot4.yaml
source_image:    source/on-floor.png
expected_output: on-floor_pack_v4/
pair:            B (run 2 of 2)
```

```bash
python main.py pack source/on-floor.png --count 8 --benchmark nib_001 --no-move --regenerate --config config_nib001_slot4.yaml
```

---

**Run 5 of 12**

```
run_id:          nib_slot4_C1
sequence:        5
template:        templates/nib_001_slot4.yaml
config:          config_nib001_slot4.yaml
source_image:    source/on-floor.png
expected_output: on-floor_pack_v5/
pair:            C (run 1 of 2)
```

```bash
python main.py pack source/on-floor.png --count 8 --benchmark nib_001 --no-move --regenerate --config config_nib001_slot4.yaml
```

---

**Run 6 of 12**

```
run_id:          nib_slot4_C2
sequence:        6
template:        templates/nib_001_slot4.yaml
config:          config_nib001_slot4.yaml
source_image:    source/on-floor.png
expected_output: on-floor_pack_v6/
pair:            C (run 2 of 2)
```

```bash
python main.py pack source/on-floor.png --count 8 --benchmark nib_001 --no-move --regenerate --config config_nib001_slot4.yaml
```

---

**Run 7 of 12**

```
run_id:          nib_slot4_D1
sequence:        7
template:        templates/nib_001_slot4.yaml
config:          config_nib001_slot4.yaml
source_image:    source/on-floor.png
expected_output: on-floor_pack_v7/
pair:            D (run 1 of 2)
```

```bash
python main.py pack source/on-floor.png --count 8 --benchmark nib_001 --no-move --regenerate --config config_nib001_slot4.yaml
```

---

**Run 8 of 12**

```
run_id:          nib_slot4_D2
sequence:        8
template:        templates/nib_001_slot4.yaml
config:          config_nib001_slot4.yaml
source_image:    source/on-floor.png
expected_output: on-floor_pack_v8/
pair:            D (run 2 of 2)
```

```bash
python main.py pack source/on-floor.png --count 8 --benchmark nib_001 --no-move --regenerate --config config_nib001_slot4.yaml
```

---

### Template B — Detail Role at Slot 6
Config: `config_nib001_slot6.yaml` | Template: `templates/nib_001_slot6.yaml`  
Runs: 2 (pair A, two runs)

---

**Run 9 of 12**

```
run_id:          nib_slot6_A1
sequence:        9
template:        templates/nib_001_slot6.yaml
config:          config_nib001_slot6.yaml
source_image:    source/on-floor.png
expected_output: on-floor_pack_v9/
pair:            A (run 1 of 2)
```

```bash
python main.py pack source/on-floor.png --count 8 --benchmark nib_001 --no-move --regenerate --config config_nib001_slot6.yaml
```

---

**Run 10 of 12**

```
run_id:          nib_slot6_A2
sequence:        10
template:        templates/nib_001_slot6.yaml
config:          config_nib001_slot6.yaml
source_image:    source/on-floor.png
expected_output: on-floor_pack_v10/
pair:            A (run 2 of 2)
```

```bash
python main.py pack source/on-floor.png --count 8 --benchmark nib_001 --no-move --regenerate --config config_nib001_slot6.yaml
```

---

### Template C — Detail Role at Slot 8
Config: `config_nib001_slot8.yaml` | Template: `templates/nib_001_slot8.yaml`  
Runs: 2 (pair A, two runs)

---

**Run 11 of 12**

```
run_id:          nib_slot8_A1
sequence:        11
template:        templates/nib_001_slot8.yaml
config:          config_nib001_slot8.yaml
source_image:    source/on-floor.png
expected_output: on-floor_pack_v11/
pair:            A (run 1 of 2)
```

```bash
python main.py pack source/on-floor.png --count 8 --benchmark nib_001 --no-move --regenerate --config config_nib001_slot8.yaml
```

---

**Run 12 of 12**

```
run_id:          nib_slot8_A2
sequence:        12
template:        templates/nib_001_slot8.yaml
config:          config_nib001_slot8.yaml
source_image:    source/on-floor.png
expected_output: on-floor_pack_v12/
pair:            A (run 2 of 2)
```

```bash
python main.py pack source/on-floor.png --count 8 --benchmark nib_001 --no-move --regenerate --config config_nib001_slot8.yaml
```

---

## Post-Run Directory Rename Map

After all 12 runs complete and before frame review begins, rename output directories to match NIB-001 run IDs. All directories are under `output/`.

| Generator output name | NIB-001 run ID  | Template |
|-----------------------|-----------------|----------|
| `on-floor_pack/`      | `nib_slot4_A1/` | A (slot 4) |
| `on-floor_pack_v2/`   | `nib_slot4_A2/` | A (slot 4) |
| `on-floor_pack_v3/`   | `nib_slot4_B1/` | A (slot 4) |
| `on-floor_pack_v4/`   | `nib_slot4_B2/` | A (slot 4) |
| `on-floor_pack_v5/`   | `nib_slot4_C1/` | A (slot 4) |
| `on-floor_pack_v6/`   | `nib_slot4_C2/` | A (slot 4) |
| `on-floor_pack_v7/`   | `nib_slot4_D1/` | A (slot 4) |
| `on-floor_pack_v8/`   | `nib_slot4_D2/` | A (slot 4) |
| `on-floor_pack_v9/`   | `nib_slot6_A1/` | B (slot 6) |
| `on-floor_pack_v10/`  | `nib_slot6_A2/` | B (slot 6) |
| `on-floor_pack_v11/`  | `nib_slot8_A1/` | C (slot 8) |
| `on-floor_pack_v12/`  | `nib_slot8_A2/` | C (slot 8) |

Rename commands (run from project root):

```bash
mv output/on-floor_pack    output/nib_slot4_A1
mv output/on-floor_pack_v2  output/nib_slot4_A2
mv output/on-floor_pack_v3  output/nib_slot4_B1
mv output/on-floor_pack_v4  output/nib_slot4_B2
mv output/on-floor_pack_v5  output/nib_slot4_C1
mv output/on-floor_pack_v6  output/nib_slot4_C2
mv output/on-floor_pack_v7  output/nib_slot4_D1
mv output/on-floor_pack_v8  output/nib_slot4_D2
mv output/on-floor_pack_v9  output/nib_slot6_A1
mv output/on-floor_pack_v10 output/nib_slot6_A2
mv output/on-floor_pack_v11 output/nib_slot8_A1
mv output/on-floor_pack_v12 output/nib_slot8_A2
```

> Do not rename during generation. Rename only after all 12 runs are complete.

---

## Frame Review Entry Condition

Frame review (§6 of `NEUTRAL_TEMPLATE_ISOLATION_BENCHMARK.md`) may begin after:

- [ ] All 12 runs complete without error
- [ ] All 12 output directories confirmed present (12 × 8 = 96 frames total)
- [ ] Post-run directory rename complete
- [ ] Raw verdict written before `EVOLUTION.md` is consulted (§6g — hard requirement)

Frame review protocol: `NEUTRAL_TEMPLATE_ISOLATION_BENCHMARK.md` §6.

---

## Run Summary Table

| Seq | Run ID        | Template | Config                   | Flag notes                    | Expected output dir   |
|-----|---------------|----------|--------------------------|-------------------------------|-----------------------|
| 1   | nib_slot4_A1  | A        | config_nib001_slot4.yaml | --no-move (no --regenerate)   | on-floor_pack/        |
| 2   | nib_slot4_A2  | A        | config_nib001_slot4.yaml | --no-move --regenerate        | on-floor_pack_v2/     |
| 3   | nib_slot4_B1  | A        | config_nib001_slot4.yaml | --no-move --regenerate        | on-floor_pack_v3/     |
| 4   | nib_slot4_B2  | A        | config_nib001_slot4.yaml | --no-move --regenerate        | on-floor_pack_v4/     |
| 5   | nib_slot4_C1  | A        | config_nib001_slot4.yaml | --no-move --regenerate        | on-floor_pack_v5/     |
| 6   | nib_slot4_C2  | A        | config_nib001_slot4.yaml | --no-move --regenerate        | on-floor_pack_v6/     |
| 7   | nib_slot4_D1  | A        | config_nib001_slot4.yaml | --no-move --regenerate        | on-floor_pack_v7/     |
| 8   | nib_slot4_D2  | A        | config_nib001_slot4.yaml | --no-move --regenerate        | on-floor_pack_v8/     |
| 9   | nib_slot6_A1  | B        | config_nib001_slot6.yaml | --no-move --regenerate        | on-floor_pack_v9/     |
| 10  | nib_slot6_A2  | B        | config_nib001_slot6.yaml | --no-move --regenerate        | on-floor_pack_v10/    |
| 11  | nib_slot8_A1  | C        | config_nib001_slot8.yaml | --no-move --regenerate        | on-floor_pack_v11/    |
| 12  | nib_slot8_A2  | C        | config_nib001_slot8.yaml | --no-move --regenerate        | on-floor_pack_v12/    |

**Total runs:** 12  
**Total frames:** 96 (12 runs × 8 frames)  
**Estimated cost:** $0.06 × 96 = $5.76 (image generation only; profile + caption costs additional per config)

---

*Governed by `NEUTRAL_TEMPLATE_ISOLATION_BENCHMARK.md`. Run sheet created 2026-05-28. No generation has occurred as of this document's creation.*
