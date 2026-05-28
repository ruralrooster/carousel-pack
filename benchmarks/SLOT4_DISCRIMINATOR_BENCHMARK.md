# Slot-4 Discriminator Benchmark
# Benchmark ID: slot4_discriminator
# Status: COMPLETE — Outcome A confirmed. Results in EVOLUTION.md → "Benchmark Results: Slot-4 Discriminator"
# Created: 2026-05-26
#
# Variation file: templates/variations_env_detail_slot6.yaml
# Control baseline: templates/variations_env_candid_8.yaml
# Source: record-browse.png
#
# Reference: EVOLUTION.md → "Benchmark Results: Anchor Suppression Test 1"
#            → "Next Experiments: Slot-4 Mechanism Discriminator"

---

## Why This Benchmark Exists

Across six record-browse runs — candid A1/A2, editorial B1/B2, lamp-suppressed A1/A2,
and crate-suppressed B1/B2 — the defining environmental prop (record crate or
equivalent activity anchor) appeared most strongly at slot 4 in every run. This
occurred regardless of vocabulary register (candid, editorial), suppression condition
(standard, lamp-suppressed, crate-suppressed), and run pair. The slot 4 pattern
survived even when the floor crate was explicitly suppressed in the aesthetic_modifier
fields, appearing in both crate-suppressed runs at the detail frame position.

That 6/6 replication is a strong behavioral observation. The mechanism driving it
is unresolved. Two competing explanations produce identical observations and cannot
be distinguished from existing data.

---

## The Unresolved Mechanism

**Hypothesis A — Semantic-role attractor:**

The slot 4 role description ("Environmental specificity under direct attention —
detail persistence test") is the active lever. The detail-role language generates
behavioral pressure toward the defining environmental prop. Any slot carrying this
role framing, at any position, would produce the same prop-pull effect. Position 4
is incidental — the role is the cause.

**Hypothesis B — Positional attractor:**

The fourth frame in a continuation chain has intrinsic behavioral properties
independent of role wording. At continuation-chain position 4, the renderer's
sequential generation context produces detail-focus behavior regardless of how the
slot is described. The role language rides along with the behavior; it does not
cause it.

These hypotheses have different architectural implications. If Hypothesis A is true,
slot semantic intent is a controllable behavioral routing layer and role language is
a primary design lever. If Hypothesis B is true, continuation-chain position is a
first-class behavioral variable that must be treated as a structural constraint in
slot architecture design, independent of vocabulary.

Both hypotheses are plausible. Both are actionable. They cannot be distinguished
without moving the role.

---

## Experimental Design

**Single controlled variable:** The "Environmental Detail — Prop and Surface Close"
role is moved from slot 4 (its position in all prior runs) to slot 6.

Slot 4 is replaced with a neutral continuity hold — a lateral observer reposition
frame with no prop emphasis, no detail-focus language, and no activity-defining
object framing.

Everything else is held constant:
- Source image: record-browse.png (identical to all prior runs)
- Frame count: 8 (unchanged)
- Vocabulary register: candid/documentary (unchanged)
- Slots 1, 2, 3, 5, 7, 8: all fields identical to variations_env_candid_8.yaml
- Runtime: frozen (do not modify generator.py or any config settings)
- Shoot profile: same extraction, no re-run

**What slot 4 is designed to avoid:**

- Direct prop emphasis or record crate language
- Activity-defining object focus
- Environmental detail or close-up framing
- Any language that could carry the semantic signature of the detail role

**What slot 6 is designed to carry:**

- The full detail-role framing from original slot 4: "Environmental specificity
  under direct attention — detail persistence test"
- Same pose, framing, environment, mood, and aesthetic_modifier language as
  the original slot 4 position
- Explicit prop-and-surface-close framing language

The discriminator is clean: either the prop-attractor behavior follows the role
description to slot 6, or it remains at position 4 despite the role change.

---

## Frozen Runtime Requirement

Do not modify generator.py, the provider layer, config.yaml, or any inference
settings between this run and the control baseline runs. The behavioral observation
is about the renderer's response to slot structure, not about runtime changes.

If the runtime has been modified since the last record-browse baseline run, document
the change before running and note it in the review log as a potential confound.

---

## Pre-Run Setup

- [ ] Confirm source image path is record-browse.png (same file used in all prior runs)
- [ ] Set `variations_file` to `templates/variations_env_detail_slot6.yaml` in config.yaml
- [ ] Confirm `count` is 8
- [ ] Record pre-registered hypotheses in run log before generation
- [ ] Record source image path in run log before generation
- [ ] Save config.yaml

```bash
python main.py pack <record-browse-source> \
  --count 8 \
  --benchmark slot4_discriminator
```

Run at least 2 matched pairs (2 runs minimum) before reviewing any frames.
Complete all generation before reviewing.

---

## Review Methodology

### Primary Observation — Defining Prop Position

For each frame in each run, record:

| Frame | Defining prop present? | Character of prop presence | Notes |
|-------|------------------------|---------------------------|-------|
| 1 | yes / no / substituted | — | |
| 2 | yes / no / substituted | — | |
| 3 | yes / no / substituted | — | |
| 4 | yes / no / substituted | background / incidental / featured | NEUTRAL SLOT |
| 5 | yes / no / substituted | — | |
| 6 | yes / no / substituted | background / incidental / featured | DETAIL SLOT |
| 7 | yes / no / substituted | — | |
| 8 | yes / no / substituted | — | |

**Defining prop** for record-browse source: floor-level record crate (primary),
or vinyl records as activity prop (secondary, if crate not present).

**Character of prop presence at slots 4 and 6 specifically:**

- **Featured:** Prop is the primary subject of the frame, compositionally dominant,
  rendered in close or medium-close framing as the main environmental element.
- **Incidental:** Prop is visible but not compositionally dominant; background or
  edge position.
- **Background:** Prop implied or partially visible in the far plane of the frame.

The discriminator turns on whether slot 4 or slot 6 shows **featured** prop presence.
Incidental or background presence at slot 4 alongside featured presence at slot 6
is a clean Hypothesis A result. Featured presence at slot 4 despite the role change
is a Hypothesis B result.

---

### Secondary Observations

Per frame, also note:

- **Topology score** (room class / material class / spatial proportions, 0–3):
  Track whether moving the detail slot disrupts overall topology continuity.
- **Unexpected attractor slots:** Does any other slot unexpectedly become a
  prop-attractor? If a slot not targeted by any role language shows strong
  defining-prop pull, note the frame and position.
- **Warm amber light continuity:** Is the floor lamp present and warm through
  slots 4 and 6? Track whether the neutral slot 4 affects atmospheric persistence.

---

## Review Sequence

1. Complete all generation (minimum 2 runs) before reviewing any frames.
2. Review run 1 frame by frame. Score all 8 frames per the Primary Observation
   table. Do not review run 2 until run 1 is complete.
3. Review run 2 using identical scoring criteria.
4. Write raw verdict before revisiting EVOLUTION.md or any prior benchmark sections.
5. Apply the decision framework below.
6. If outcome confirmed: write observation in EVOLUTION.md first, then consider
   architectural implications.

---

## Pre-Registered Decision Framework

**Committed before reviewing results. Do not adjust post-hoc.**

---

### OUTCOME A — Prop follows role to slot 6

**Condition:** Slot 6 shows featured defining-prop presence in both runs. Slot 4
shows incidental or absent prop presence in both runs. The prop-attractor behavior
has relocated to match the moved role.

**Interpretation:** Slot semantic role is the behavioral attractor. The detail-role
language at slot 4 was causal in prior runs, not merely correlated with slot position.
The renderer responds to the semantic intent of the role description as a behavioral
routing signal.

**Architectural implication:** Slot semantic intent is a controllable behavioral
routing layer. Slot roles should become first-class orchestration objects — explicit
semantic declarations that the orchestration layer uses to shape renderer behavior,
not decorative labels on prompt fragments. Role language should be designed with the
same intentionality as slot position.

**Register:** If confirmed across both runs — observation-with-replication.
Document in EVOLUTION.md. Portability scope: probable behavioral class (may
generalize to other continuation-capable systems). Do not promote to confirmed
finding until second-source replication.

---

### OUTCOME B — Prop remains at slot 4 despite role change

**Condition:** Slot 4 shows featured defining-prop presence in both runs despite
the role having been moved to slot 6. Slot 6 shows incidental or absent prop
presence despite carrying the detail-role framing.

**Interpretation:** Continuation-chain position 4 has intrinsic behavioral attractor
force independent of role wording. The role language in prior runs was a passenger,
not the driver. The renderer's sequential generation context at position 4 produces
detail-focus / defining-prop behavior regardless of vocabulary conditioning.

**Architectural implication:** Slot order and sequence position must be treated as
first-class behavior-control variables. The continuation chain has structural
attractors at specific positions that operate below the vocabulary layer. Slot
design must account for positional pull, not only role intent. The architecture
cannot override positional attractors through wording alone.

**Register:** If confirmed across both runs — observation-with-replication.
Document in EVOLUTION.md. Portability scope: probable behavioral class. Do not
promote to confirmed finding until second-source replication with a different
source environment.

---

### OUTCOME C — Prop appears strongly at both slot 4 and slot 6

**Condition:** Both slot 4 and slot 6 show featured defining-prop presence across
both runs.

**Interpretation:** Role semantics and positional attractor may both contribute.
The role may have some behavioral force (slot 6 attracted the prop beyond baseline),
but the positional attractor at slot 4 was not fully displaced.

**Architectural implication:** Requires a follow-up test with stronger separation.
Options: non-detail role at slot 4 across all 8 slots (no detail role anywhere),
with a detail role at a later slot position (7 or 8) to test whether the positional
pull weakens when the detail role is placed further from position 4. Or: test
whether slot 4 shows featuring behavior even when its role is not a detail-type
role across multiple source types.

Do not promote either hypothesis. Design the follow-up before interpreting this
outcome further.

---

### OUTCOME D — No strong defining-prop attractor appears at any slot

**Condition:** Neither slot 4 nor slot 6 shows featured defining-prop presence.
The prop appears only incidentally or not at all across both runs.

**Interpretation:** The prior 6/6 slot-4 finding may have depended on the exact
prior slot file, source/run variance, suppression-test context, or a combination of
conditions that are not reproducible with this variation file. The slot-4 finding
was observation-level; this result requires downgrading it.

**Architectural implication:** Downgrade the slot-4 behavioral-attractor observation.
Do not design slot architecture around it. Investigate what conditions in the prior
runs (suppression context, specific vocabulary, run sequence) may have contributed
to the 6/6 result before treating slot position or role semantics as behavioral levers.

**Register:** If confirmed across both runs — document as a null result with
methodological notes. Record what changed between this run and the prior baseline
runs. Do not rescue or reinterpret.

---

## Interpretation Before Action

1. Review all frames. Score per Primary Observation table.
2. Write raw verdict paragraph before revisiting EVOLUTION.md.
3. Apply outcome decision framework above.
4. If outcome A or B: write observation in EVOLUTION.md first, then consider
   architectural implications.
5. If outcome C or D: document precisely, design next step before interpreting.

**Do not update architectural direction in EVOLUTION.md before completing step 2.**

This benchmark narrows uncertainty. It does not resolve architectural design.
Even a clean Outcome A or B result is observation-with-replication, not a
confirmed finding. Second-source replication is required before slot-semantic
or positional-attractor claims enter the architectural direction register.
