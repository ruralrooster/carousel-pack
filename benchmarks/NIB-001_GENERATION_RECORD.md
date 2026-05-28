# NIB-001_GENERATION_RECORD.md

**Document type:** Generation completion record
**Benchmark:** NIB-001 (`NEUTRAL_TEMPLATE_ISOLATION_BENCHMARK.md`)
**Governed by:** `NEUTRAL_TEMPLATE_ISOLATION_BENCHMARK.md` §3b, §6, §7
**Generation date:** 2026-05-28
**Recorded by:** Orchestration Agent
**Status:** Generation complete — frame review not yet begun

---

## Generation Summary

```
benchmark_id:       NIB-001
generation_date:    2026-05-28
total_runs:         12
total_frames:       96  (12 runs × 8 frames per run)
source_image:       source/on-floor.png  (132422 bytes — byte-identical to queue/on-floor.png)
source_status:      present after generation (--no-move flag used on all runs)
frame_review:       NOT BEGUN
EVOLUTION.md:       NOT CONSULTED
```

All 12 runs executed sequentially per `benchmarks/NIB-001_RUN_SHEET.md`. No parallel execution. No failures. Output directories renamed per run sheet rename map.

---

## Run Record

### Template A — Detail Role at Slot 4
Template file: `templates/nib_001_slot4.yaml`
Config override: `config_nib001_slot4.yaml`

| Seq | Run ID        | Generator output (pre-rename) | Final directory  | Frames | Status    |
|-----|---------------|-------------------------------|-----------------|--------|-----------|
| 1   | nib_slot4_A1  | output/on-floor_pack/         | output/nib_slot4_A1/ | 8 | complete ✓ |
| 2   | nib_slot4_A2  | output/on-floor_pack_v2/      | output/nib_slot4_A2/ | 8 | complete ✓ |
| 3   | nib_slot4_B1  | output/on-floor_pack_v3/      | output/nib_slot4_B1/ | 8 | complete ✓ |
| 4   | nib_slot4_B2  | output/on-floor_pack_v4/      | output/nib_slot4_B2/ | 8 | complete ✓ |
| 5   | nib_slot4_C1  | output/on-floor_pack_v5/      | output/nib_slot4_C1/ | 8 | complete ✓ |
| 6   | nib_slot4_C2  | output/on-floor_pack_v6/      | output/nib_slot4_C2/ | 8 | complete ✓ |
| 7   | nib_slot4_D1  | output/on-floor_pack_v7/      | output/nib_slot4_D1/ | 8 | complete ✓ |
| 8   | nib_slot4_D2  | output/on-floor_pack_v8/      | output/nib_slot4_D2/ | 8 | complete ✓ |

**Template A subtotal:** 8 runs / 64 frames

---

### Template B — Detail Role at Slot 6
Template file: `templates/nib_001_slot6.yaml`
Config override: `config_nib001_slot6.yaml`

| Seq | Run ID        | Generator output (pre-rename)  | Final directory      | Frames | Status     |
|-----|---------------|--------------------------------|----------------------|--------|------------|
| 9   | nib_slot6_A1  | output/on-floor_pack_v9/       | output/nib_slot6_A1/ | 8      | complete ✓ |
| 10  | nib_slot6_A2  | output/on-floor_pack_v10/      | output/nib_slot6_A2/ | 8      | complete ✓ |

**Template B subtotal:** 2 runs / 16 frames

---

### Template C — Detail Role at Slot 8
Template file: `templates/nib_001_slot8.yaml`
Config override: `config_nib001_slot8.yaml`

| Seq | Run ID        | Generator output (pre-rename)  | Final directory      | Frames | Status     |
|-----|---------------|--------------------------------|----------------------|--------|------------|
| 11  | nib_slot8_A1  | output/on-floor_pack_v11/      | output/nib_slot8_A1/ | 8      | complete ✓ |
| 12  | nib_slot8_A2  | output/on-floor_pack_v12/      | output/nib_slot8_A2/ | 8      | complete ✓ |

**Template C subtotal:** 2 runs / 16 frames

---

## Totals

| Metric               | Value |
|----------------------|-------|
| Total runs           | 12    |
| Total frames         | 96    |
| Runs with errors     | 0     |
| Reruns               | 0     |
| Source image present | YES   |

---

## Operational Notes

**1. `--no-move` flag used on all runs.**
`config.yaml` sets `move_source_after_success: true`. The `--no-move` CLI flag overrode this for all 12 runs. `source/on-floor.png` was not consumed during generation and remains present.

**2. `--regenerate` flag used on runs 2–12.**
Run 1 produced `output/on-floor_pack/` (no prior pack existed). Runs 2–12 used `--regenerate`, producing versioned directories (`on-floor_pack_v2/` through `on-floor_pack_v12/`).

**3. Config overrides used — `config.yaml` was not modified.**
Each template group used a dedicated config override file (`config_nib001_slot4.yaml`, `config_nib001_slot6.yaml`, `config_nib001_slot8.yaml`). `config.yaml` remains frozen and was not modified.

**4. Post-run directory rename completed.**
All 12 generator output directories renamed to NIB-001 run IDs per the rename map in `benchmarks/NIB-001_RUN_SHEET.md`. Rename was performed after all 12 runs completed and before frame review began.

**5. Frozen runtime confirmed unchanged during generation.**
`generator.py`, `providers/`, `config.yaml`, and all pre-existing `templates/` files were not modified during or between runs.

---

## No Frame Review Has Occurred

**Frame review has not begun.** No output directory has been opened for visual inspection. No frame has been assessed for arch presence or any other feature. No findings have been registered in `EVOLUTION.md`.

`EVOLUTION.md` has not been consulted since generation began.

---

## Review Gate Status

The review gate is **open**. All conditions for beginning frame review are met:

- [x] All 12 runs complete
- [x] 96 frames confirmed (12 × 8)
- [x] No run errors, no reruns
- [x] Source image present (`source/on-floor.png`)
- [x] Output directories renamed to NIB-001 run IDs
- [x] `EVOLUTION.md` not yet consulted
- [ ] **Raw verdict not yet written** — must be written before `EVOLUTION.md` is consulted (§6g hard requirement)

---

## Next Step: Frame Review

Frame review protocol: `NEUTRAL_TEMPLATE_ISOLATION_BENCHMARK.md` §6.

**Critical sequence:**

1. Review all frames across all 12 runs (96 total) per §6 protocol
2. Write raw verdict paragraph from direct observation only (§6g) — **before** consulting `EVOLUTION.md` or any prior benchmark report
3. After raw verdict is written and timestamped, consult `EVOLUTION.md` and calibrate findings against prior register
4. Register findings in `EVOLUTION.md` (append-only)
5. Update benchmark status in `NEUTRAL_TEMPLATE_ISOLATION_BENCHMARK.md`

No additional runs may be appended after frame review begins.

---

*Generation record created 2026-05-28. Governed by `NEUTRAL_TEMPLATE_ISOLATION_BENCHMARK.md` §7. This document records generation completion only — it is not a findings document.*
