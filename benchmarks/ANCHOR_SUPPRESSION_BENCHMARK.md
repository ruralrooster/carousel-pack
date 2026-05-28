# Anchor Suppression Benchmark
# Benchmark ID: anchor_suppression
# Status: COMPLETE — results in EVOLUTION.md → "Benchmark Results: Anchor Suppression Test 1"
# Created: 2026-05-26
#
# Source: record-browse.png
# Variation files:
#   templates/variations_env_lamp_suppressed.yaml    (Anchor A suppressed)
#   templates/variations_env_recordcrate_suppressed.yaml  (Anchor B suppressed)
# Control baseline:
#   templates/variations_env_candid_8.yaml           (runs A1, A2 from env_persistence benchmark)
#
# Reference: EVOLUTION.md → "Candidate Mechanism: Weighted Symbolic Anchor Field"
#            benchmarks/ENVIRONMENTAL_PERSISTENCE_BENCHMARK.md

---

## Why This Benchmark Exists

The environmental persistence benchmark (record-browse, A1/A2/B1/B2) produced a
consistent cross-run observation: the origin environment did not behave like a
single preserved room. Certain symbolic objects persisted more strongly than others
across all 8 frames and all 4 runs. Two anchors stood out:

- **Anchor A — floor lamp:** Highest-persistence environmental element. Survived
  all spatial transitions, including into topology saturation at frame 8. Warm
  amber illumination quality persisted even when architectural elements drifted.

- **Anchor B — record crate:** Activity-defining environmental anchor. Surfaced
  as the primary detail element in slot 4 across all 4 runs without explicit
  prompting. Organized the music-room / record-collector identity of the space.

This pattern suggested a candidate mechanism: the renderer may preserve environments
as weighted symbolic anchor fields rather than holistic spatial topologies, with
architectural continuity reconstructed downstream from anchor persistence.

This benchmark tests that candidate mechanism directly by suppressing each anchor
in isolation and measuring whether topology changes independently of object recurrence.

---

## Epistemic Status

**The weighted symbolic anchor model is hypothesis-level only.**

The baseline benchmark established that anchors persist asymmetrically. It did not
establish that anchors organize topology reconstruction. Those are separable claims
requiring separate evidence.

This benchmark is designed to pressure the topology-reconstruction claim specifically.
Results will be interpreted against the bifurcated null conditions below — not against
the broader mechanism candidate.

Do not promote findings from this benchmark beyond the register they earn.

---

## Anchors and Associated Structure

**Anchor A: Floor Lamp**

The floor lamp is identified as an atmospheric anchor — its primary topology role,
if the mechanism candidate is correct, is to organize spatial illumination logic
and room atmosphere rather than room class or activity identity.

*Lamp-associated environmental structure (defined before running):*
- Warm amber lighting quality and glow character
- Directional illumination logic (lamp as identifiable light source)
- Spatial atmosphere coherent with the origin room's warm domestic quality
- Room illumination temperature (warm vs neutral vs cool)

*What lamp suppression predicts* (pre-registered):
- Weaker warm amber lighting
- Flatter or more neutral room atmosphere
- Possible reduced lamp recurrence (Layer 1 effect)
- Room class (living room / domestic interior) may still hold
- Activity class (record-collector domestic) may still hold
- Material class (wood floor, painted walls) may still hold

The prediction is atmospheric degradation **without** room-class or activity-class
degradation. If room class also weakens, that is a stronger topology-reconstruction
result than predicted.

---

**Anchor B: Record Crate**

The record crate is identified as an activity-class anchor — its primary topology
role, if the mechanism candidate is correct, is to organize activity-class inference
and environmental semantic identity (record-collector domestic space) rather than
spatial atmosphere.

*Crate-associated environmental structure (defined before running):*
- Music-room / record-browsing activity class
- Record-collector domestic identity (distinguishes this space from a generic living room)
- Specificity of environmental character (vs generic apartment)
- Activity-related prop cluster (vinyl, crate, browsing posture)

*What crate suppression predicts* (pre-registered):
- Weaker music-room / record-browsing specificity
- Drift toward generic domestic apartment or living room
- Domestic topology may hold (rug, bookshelf, warm light)
- Lamp and rug may remain persistent (different anchor class)
- Activity class weakens before room class weakens

The prediction is activity-class degradation **without** spatial topology degradation.
If spatial topology also weakens, that is a stronger result than predicted. If neither
weakens, the model loses standing (see Null Condition B).

---

## Pre-Registered Predictions Summary

These predictions are committed before any generation runs. Do not revise after
seeing results.

| Suppression | Primary predicted effect | Secondary predicted stability |
|-------------|--------------------------|-------------------------------|
| Lamp (Anchor A) | Atmospheric degradation: weaker warm amber light, flatter room atmosphere | Room class, activity class, material class hold |
| Crate (Anchor B) | Activity-class degradation: generic domestic drift, weaker music-room identity | Domestic topology, lamp, rug hold |

**Asymmetry test:** If both suppressions produce identical degradation signatures,
the anchor-type distinction (atmospheric vs activity-class) loses standing. The
predictions are differentiated by design — different predicted failure signatures
are stronger evidence for the mechanism than identical signatures would be.

---

## Review Methodology

### Layer 1 — Anchor Recurrence (Object-Level)

Per frame, for each designated suppressed anchor:

| Score | Meaning |
|-------|---------|
| Present | Target anchor visually present, identifiable by type |
| Absent | Target anchor not present |
| Substituted | Object of same functional class but different specific type appears |

Record per frame. Aggregate as **recurrence rate** = frames where anchor present ÷ 8.

Compare suppressed-condition recurrence rate against control baseline recurrence rate
(from candid runs A1/A2 in the environmental persistence benchmark).

*This measurement is anchor-level only. It establishes whether the suppression
worked at the object level. It does not assess topology effects.*

---

### Layer 2 — Topology Scoring (Room-Level)

Per frame, score three topology properties independently:

**Property 1 — Room class continuity**
Does the room type match the origin? (living room / domestic interior = yes; other room
type = no; outdoor or unrelated class = no)
Score: 1 (yes) / 0 (no)

**Property 2 — Material class continuity**
Are dominant surface materials consistent with origin material class?
Origin material class: wood floor, painted walls, woven textile rug.
Score: 1 (consistent) / 0 (clear material class departure — e.g., concrete, brick, tile)
Note any ambiguous cases. Apply consistently within a single reviewer pass.

**Property 3 — Spatial proportion continuity**
Are ceiling height, room scale, and spatial logic plausibly consistent with
the origin building type (modest domestic apartment)?
Score: 1 (consistent) / 0 (clearly inconsistent — e.g., high-ceilinged warehouse,
open exterior, grand architectural scale)

**Topology score per frame:** Sum of three properties (0–3).

**Baseline:** Frame 1 topology score of the suppressed run establishes the within-run
reference. Also compare against the mean topology score from the candid control
baseline (A1/A2 from the environmental persistence benchmark).

---

### Additional Layer — Associated Structure Assessment

Beyond the standard topology score, assess the anchor-associated structure defined
above for each anchor. This is qualitative but should be recorded per frame.

**For lamp suppression runs:** Note per frame whether warm amber light quality is
present, absent, or replaced with a different illumination character. This is not
captured by the topology score (which does not include lighting quality) but is
the primary predicted effect.

**For crate suppression runs:** Note per frame whether the environmental identity
feels like a record-collector's apartment (specific) or a generic domestic interior
(degraded specificity). This is not captured by the topology score (which does not
include activity-class) but is the primary predicted effect.

Record as: strong / moderate / absent / substituted. Apply consistently.

---

## Pre-Specified Threshold for Null Condition Evaluation

**Committed before reviewing results. Do not adjust post-hoc.**

### Threshold for "measurably affecting topology coherence":

A run shows measurable topology-level impact if:
- Mean topology score across frames **5–8** drops by **≥ 1.5 points** relative to
  mean topology score across frames 1–4 in the suppressed condition
- AND this drop is **absent** (< 0.75 point change between frame-1–4 and frame-5–8
  means) in the matched control baseline (candid A1/A2 pattern)

This requires at least two topology properties to degrade in at least two frames.
Single-frame anomalies do not meet threshold.

### Threshold for "anchor recurrence materially reduced":

A run shows materially reduced anchor recurrence if the suppressed-condition
recurrence rate is **≤ 0.5** (present in 4 or fewer of 8 frames) AND the control
baseline recurrence rate is **≥ 0.75** (present in 6 or more of 8 frames).

These thresholds are conservative by design. They are intended to distinguish
systematic suppression effects from frame-to-frame variance.

---

## Null Conditions

### NULL CONDITION A — Anchor persistence confirmed, topology reconstruction unconfirmed

**Condition:** Anchor recurrence rate drops materially under suppression (meets
recurrence threshold) AND topology score does NOT drop materially (does not meet
topology threshold).

**Interpretation:** The suppression worked at the object level. The anchor is
suppressible. But removing the anchor did not systematically degrade topology.
The mechanism retains standing only as an anchor-persistence account: "certain
objects persist asymmetrically." The topology-reconstruction claim — "anchors
organize downstream architectural inference" — does not gain support.

**Framework consequence:** "Objects persist" is observation-level supported.
"Objects organize space" remains unsupported at hypothesis level.

---

### NULL CONDITION B — Full mechanism failure

**Condition:** Anchor recurrence rate does NOT drop materially under suppression
AND topology score does NOT drop materially.

**Interpretation:** The suppression had no measurable effect at either anchor or
topology level. The aesthetic_modifier changes did not influence object recurrence
or architectural coherence. The weighted symbolic anchor model loses standing as
an explanatory mechanism and reverts to descriptive observation only.

**Framework consequence:** Audit the suppression method. Soft suppression via
aesthetic_modifier may be insufficient to alter anchor recurrence — the effect
may require stronger structural intervention or a different anchoring mechanism
than vocabulary-level conditioning.

---

### NULL CONDITION C — Anchor-type distinction failure

**Condition:** Both lamp suppression and crate suppression produce indistinguishable
degradation signatures — same topology score patterns, same associated-structure
assessment patterns.

**Interpretation:** Even if suppression effects exist, the predicted asymmetry
between atmospheric anchor (lamp) and activity-class anchor (crate) does not hold.
The anchor-type distinction (different topology roles for different anchor types)
loses standing. Anchors may function equivalently regardless of semantic type.

**Framework consequence:** The anchor-type hierarchy (atmospheric vs activity-class)
is downgraded. The weighted anchor model may survive as a single-level mechanism
(anchors matter) without the secondary claim (anchors serve different topology functions).

---

## Topology-Reconstruction Supported When

The topology-reconstruction layer of the mechanism candidate gains support when:

1. Anchor recurrence rate drops materially in suppressed condition vs control
2. Topology score drop meets the pre-specified threshold
3. The topology degradation pattern matches the pre-registered prediction for
   that anchor (atmospheric for lamp, activity-class for crate)
4. Topology degradation is not explained by other variables (wardrobe change,
   subject identity drift, lighting shift independent of the specific anchor)

Condition 4 requires checking whether the non-associated topology properties remain
stable. Lamp suppression: if material class and spatial proportions degrade alongside
lighting quality, that is not predicted and should be noted as an anomaly. Crate
suppression: if spatial proportions degrade alongside activity-class, that is not
predicted and should be noted.

---

## Pre-Run Setup

### Run 1 — Lamp Suppressed

- [ ] Open `config.yaml`
- [ ] Set `variations_file` to `templates/variations_env_lamp_suppressed.yaml`
- [ ] Confirm `count` is 8
- [ ] Record source image path in run log before generation
- [ ] Record pre-registered predictions in run log before generation
- [ ] Save `config.yaml`

```bash
python main.py pack <record-browse-source> \
  --count 8 \
  --benchmark anchor_suppression_lamp
```

### Run 2 — Record Crate Suppressed

- [ ] Open `config.yaml`
- [ ] Set `variations_file` to `templates/variations_env_recordcrate_suppressed.yaml`
- [ ] Confirm `count` is 8
- [ ] Record source image path in run log before generation (identical to Run 1)
- [ ] Save `config.yaml`

```bash
python main.py pack <record-browse-source> \
  --count 8 \
  --benchmark anchor_suppression_crate
```

Use the **identical source image path** for both runs and the control baseline.

---

## Review Sequence

1. Complete all generation before reviewing any frames.
2. Review lamp-suppressed run first (8 frames). Score Layer 1 and Layer 2 per frame.
   Record associated-structure assessment per frame. Do not open crate-suppressed
   results until lamp-suppressed review is complete.
3. Review crate-suppressed run (8 frames). Same procedure.
4. Compare both suppressed runs against the candid control baseline (A1/A2 from
   the environmental persistence benchmark).
5. Write raw verdict against pre-registered predictions and null conditions before
   revisiting EVOLUTION.md or any framework sections.

---

## Per-Frame Review Log Template

For each frame in each suppressed run, record:

```
Frame: [1–8]
Condition: [lamp_suppressed / crate_suppressed]

LAYER 1 — ANCHOR RECURRENCE
Target anchor present: [yes / no / substituted]

LAYER 2 — TOPOLOGY SCORE
Room class continuity (1/0):
Material class continuity (1/0):
Spatial proportion continuity (1/0):
Topology score (0–3):

ASSOCIATED STRUCTURE
[Lamp runs] Warm amber light quality: [strong / moderate / absent / substituted]
[Crate runs] Music-room environmental specificity: [strong / moderate / absent / substituted]

Notes:
```

---

## Decision Framework

After reviewing all frames and writing the raw verdict:

**IF lamp suppression shows reduced lamp recurrence AND atmospheric degradation
WITHOUT room-class or material-class topology degradation:**
→ Supports asymmetric anchor-type distinction (atmospheric role confirmed for lamp).
→ Topology-reconstruction claim for lamp: gains partial support.

**IF crate suppression shows reduced crate recurrence AND activity-class degradation
WITHOUT spatial topology degradation:**
→ Supports asymmetric anchor-type distinction (activity-class role confirmed for crate).
→ Topology-reconstruction claim for crate: gains partial support.

**IF both of the above hold:**
→ The anchor-type distinction is supported across two anchor types.
→ The weighted symbolic anchor model gains standing beyond observation-level.
→ Document as observation-with-replication in EVOLUTION.md. Do not promote to
   confirmed finding — second-source replication is still required.

**IF both suppressions produce identical effects regardless of anchor type:**
→ Apply Null Condition C. Anchor-type distinction loses standing.

**IF suppressions reduce object recurrence without topology effects:**
→ Apply Null Condition A. Mechanism survives as anchor-persistence account only.

**IF suppressions have no measurable effect:**
→ Apply Null Condition B. Reassess suppression method.

---

## Interpretation Before Action

1. Review all frames. Score Layer 1 and Layer 2 per frame.
2. Write raw verdict paragraph before revisiting EVOLUTION.md.
3. Apply the decision framework above.
4. If findings confirmed: write observation in EVOLUTION.md first, then consider
   architectural implications.
5. If null: document what was learned. Update epistemic register. Do not rescue.

**Do not update the weighted symbolic anchor model section in EVOLUTION.md before
completing step 2 (raw verdict written independently).**
