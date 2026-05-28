# Changelog
**Carousel Pack Builder — Project Repo**

All notable changes to this project are recorded here.  
Format: `[YYYY-MM-DD] <type>: <description>` — types are `init`, `add`, `update`, `fix`, `remove`, `approval`.

This log covers structural changes, governance actions, and benchmark lifecycle events.  
Research findings are recorded in `EVOLUTION.md`. This log records what changed and when.

---

## 2026-05-28 (round 1)

**[approval]** `NIB-001` — `NEUTRAL_TEMPLATE_ISOLATION_BENCHMARK.md` approved for governed execution.

```
benchmark_id:       NIB-001
approval_timestamp: 2026-05-28
approver:           JJ / steward
approval_scope:     execution as specified only
```

**Scope of approval:**

- Execution of NIB-001 as fully specified in `NEUTRAL_TEMPLATE_ISOLATION_BENCHMARK.md` is approved.
- Approval covers: prompt design phase, run generation, frame review, and findings registration.
- Approval does NOT extend to: any modification of `generator.py`, any modification of the provider layer, any modification of `config.yaml` or template files, any deviation from the Section 5 forbidden semantic leakage list, and any addition of runs after frame review begins.

**Frozen constraints confirmed active at time of approval:**

- `generator.py` — frozen, do not modify
- Provider layer (`providers/fal_flux_kontext.py`, `providers/base.py`, `providers/__init__.py`) — frozen, do not modify
- `config.yaml` — frozen, do not modify
- All files under `templates/` — frozen, do not modify for this benchmark series
- `EVOLUTION.md` — append-only; no prior entries may be edited based on NIB-001 findings

**Required preconditions before any prompt execution:**

- Section 5d prompt audit clearance must be produced in writing for each run
- Clearance format: `PROMPT AUDIT — [run_id] / Contamination found: NO / Clearance: CLEARED`
- No run may execute without a CLEARED statement on file
- Raw verdict must be written before `EVOLUTION.md` is consulted (Section 6g)

**Status change recorded:** `pending_approval` → `approved`

**No generation has occurred as of this approval. Benchmark is at Phase 0 (pre-execution).**

---

*This file was created 2026-05-28 to track project-level changes. Prior benchmark work is recorded in `EVOLUTION.md` and the individual benchmark documents under `benchmarks/`.*
