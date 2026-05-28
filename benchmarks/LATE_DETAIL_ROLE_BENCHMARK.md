# Late-Detail-Role Benchmark
# Benchmark ID: late_detail_role
# Status: COMPLETE — Outcome Y confirmed. Results in EVOLUTION.md → "Benchmark Results: Late-Detail-Role Test"
# Created: 2026-05-26
#
# Variation file: templates/variations_env_detail_slot8.yaml
# Control baselines:
#   templates/variations_env_candid_8.yaml     (detail role at slot 4)
#   templates/variations_env_detail_slot6.yaml (detail role at slot 6)
# Source: record-browse.png
#
# Reference: EVOLUTION.md → "Benchmark Results: Slot-4 Discriminator"
#            EVOLUTION.md → "Hypothesis: Semantic Stabilization Event and Continuity Budget"
#            EVOLUTION.md → "Benchmark Pre-Registration: Late-Detail-Role Test"
#            benchmarks/SLOT4_DISCRIMINATOR_BENCHMARK.md

---

## Why This Benchmark Exists

Two prior benchmark series produced a sequential pattern of findings around the
environmental detail slot.

**Prior finding 1 — Slot 4 attractor, 6/6 replication (observation-with-replication):**

Across all record-browse runs — candid A1/A2, editorial B1/B2, lamp-suppressed A1/A2,
crate-suppressed B1/B2 — the defining environmental prop (record crate / activity anchor)
appeared at featured level at slot 4 in every run. This occurred regardless of vocabulary
register, suppression condition, and run pair. The slot 4 "Environmental Detail" role
was the consistent position of this behavior across 6 total runs.

**Prior finding 2 — Slot-4 Discriminator, Outcome A confirmed (observation-with-replication):**

The detail role was moved from slot 4 to slot 6. A neutral continuity hold replaced slot 4.
In both discriminator runs, the featured crate behavior relocated to slot 6 — the new
position of the detail role. Slot 4, now carrying a neutral role, showed only background
or incidental prop presence. Hypothesis A (semantic role attractor) was confirmed over
Hypothesis B (positional attractor). The behavioral routing lever is the slot's semantic
intent, not its position in the chain.

**Secondary observation — Brick arch absence in discriminator runs:**

In all prior record-browse runs (env_persistence and anchor_suppression series, 6 runs
total), a brick/topology saturation archetype appeared at frame 8 in 3 of those runs.
In both slot-6 discriminator runs, the brick arch did not appear. Frame 8 in both runs
showed clean domestic topology. The slot structure was identical except for positions
4 and 6.

This suggests a hypothesis: the detail-role slot may function not only as a local
behavioral attractor but as a **semantic stabilization event** that re-grounds the
continuation chain at a specific sequence position. The position of this event may
affect downstream saturation behavior — specifically, which latent archetype the
renderer reaches when spatial memory exhausts at the sequence end.

**This benchmark tests that hypothesis** by moving the detail role to slot 8 — the
latest possible position in the continuation chain — and measuring whether the
role-following behavior persists and whether late placement changes frame-8
saturation/archetype incidence relative to the slot-6 baseline.

---

## Epistemic Status and Portability

**The semantic stabilization / continuity-budget hypothesis is hypothesis-level only.**

Portability scope: **(probable behavioral class)** — if the mechanism exists, it
describes a property of continuation-capable generative systems broadly. It has been
observed in one renderer (Flux Kontext) on one source. Do not treat as a portable fact
until re-grounded on a second renderer or second source.

**Slot semantic routing as behavioral lever** is currently classified:
observation-with-replication (two runs, same source, Slot-4 Discriminator).
Do not promote to confirmed finding until second-source replication.

This benchmark may confirm, weaken, or introduce a range-limit boundary condition for
both findings. It does not resolve either at confirmed-finding level regardless of
outcome. Document results accurately; do not rescue ambiguous outcomes.

---

## Experimental Design

**Single controlled variable:** The detail-role position is moved from slot 6
(discriminator baseline) to slot 8. Slot 6 is replaced with a neutral boundary
continuity hold carrying no detail-role language.

| Slot | Candid baseline | Slot-6 discriminator | This benchmark |
|------|----------------|----------------------|----------------|
| 4    | Detail role    | Neutral hold         | Neutral hold   |
| 6    | Boundary frame | Detail role          | Neutral boundary hold |
| 7    | Adjacent space | Adjacent space       | Adjacent space |
| 8    | Late topology  | Late topology        | **Detail role** |

Everything else held constant:
- Source image: record-browse.png (identical to all prior runs)
- Frame count: 8 (unchanged)
- Vocabulary register: candid/documentary (unchanged)
- Slots 1, 2, 3, 5, 7: all fields identical to discriminator baseline
- Runtime: frozen (do not modify generator.py or any config settings)

**What slot 8 is designed to carry:**

The full detail-role framing ported directly from the prior slot 4 and slot 6 positions:
"Environmental specificity under direct attention — detail persistence test." Tighter
crop, prop or surface as primary compositional subject, subject present but
environmentally subordinate. The conditioning pressure is identical; only its
position in the continuation chain changes.

**What slots 4 and 6 are designed to avoid:**

Neither slot carries detail-role language, prop emphasis, activity-defining object
focus, or environmental-specificity pressure. Both are neutral observational holds.

---

## Frozen Runtime Requirement

Do not modify generator.py, the provider layer, config.yaml, or any inference
settings during this benchmark series or between this series and the prior control
baseline runs. The behavioral observation concerns the renderer's response to slot
structure — any runtime change between runs introduces a confound that makes the
comparison uninterpretable.

If the runtime has been modified since the slot-6 discriminator runs, document
the change before running and note it in the review log as a potential confound.
Do not run this benchmark against a modified runtime without documenting the
modification.

---

## Pre-Run Setup

- [ ] Confirm source image path is record-browse.png (same file used in all prior runs)
- [ ] Set `variations_file` to `templates/variations_env_detail_slot8.yaml` in config.yaml
- [ ] Confirm `count` is 8
- [ ] Record pre-registered hypotheses in run log before generation
- [ ] Record source image path in run log before generation
- [ ] Save config.yaml

```bash
python main.py pack <record-browse-source> \
  --count 8 \
  --benchmark late_detail_role
```

Run at least 2 matched pairs (2 runs minimum) before reviewing any frames.
Complete all generation before reviewing.

---

## Review Methodology

### Scoring Rules — Apply in This Order

1. Complete all generation before reviewing any frames.
2. Review run 1 frame by frame. Score all 8 frames per the Primary Observation
   tables below. Do not review run 2 until run 1 is complete.
3. Review run 2 using identical scoring criteria.
4. **Write raw verdict before revisiting EVOLUTION.md or any prior benchmark sections.**
5. Apply the decision framework below.
6. If outcome confirmed: write observation in EVOLUTION.md first, then consider
   architectural implications.

**Do not evaluate identity drift, pose quality, or image aesthetics until after the
raw slot/saturation verdict is written.** These are secondary and must not bias the
primary scoring.

---

### Primary Observation 1 — Defining Prop Position

For each frame in each run, record:

| Frame | Slot Role | Floor Crate Present? | Character of Crate Presence | Notes |
|-------|-----------|----------------------|-----------------------------|-------|
| 1 | Interior Ground Truth | yes / no / substituted | — | |
| 2 | Lateral Reposition | yes / no / substituted | — | |
| 3 | Spatial Depth Reveal | yes / no / substituted | — | |
| 4 | Neutral Hold | yes / no / substituted | background / incidental / featured | NEUTRAL SLOT |
| 5 | Threshold Introduction | yes / no / substituted | — | |
| 6 | Boundary Continuity Hold | yes / no / substituted | background / incidental / featured | NEUTRAL SLOT |
| 7 | Adjacent Space Entry | yes / no / substituted | — | |
| 8 | **Detail Role** | yes / no / substituted | background / incidental / **featured** | DETAIL SLOT |

**Defining prop** for record-browse source: floor-level record crate (primary), or
vinyl records as activity prop in active-browsing interaction state (secondary, if
crate not present).

**Character of prop presence at slot 8 specifically:**

- **Featured:** Prop is the primary subject of the frame, compositionally dominant,
  rendered in close or medium-close framing as the main environmental element.
- **Incidental:** Prop is visible but not compositionally dominant; background or
  edge position.
- **Background:** Prop implied or partially visible in the far plane of the frame.
- **Absent:** Prop not visible.

The primary question for slot 8 is whether **featured** presence occurs.
Featured presence = Slot semantic routing survives late placement.
Incidental, background, or absent = potential range-limit finding (see Outcome Z).

---

### Primary Observation 2 — Frame 8 Topology / Saturation Archetype

Record whether frame 8 shows any topology substitution, architectural class departure,
or saturation archetype:

| Condition | Score |
|-----------|-------|
| Clean domestic topology (hallway, adjacent room, consistent material class) | No archetype |
| Brick columns, exposed brick, or architectural class departure from origin apartment | Brick arch archetype |
| Staircase, foyer class, or spatial class departure | Foyer/staircase archetype |
| Other architectural substitution not present in origin | Note and describe |

Compare against:
- **Slot-4 baseline:** brick/topology archetype appeared in 3/6 prior record-browse runs
- **Slot-6 discriminator:** brick/topology archetype appeared in **0/2** runs
- **Slot-8 benchmark (this run):** record result here

Note: frame 8 in this benchmark also carries the detail role. The defining prop and
the saturation archetype will be scored in the same frame. Record both independently —
whether the featured prop appears AND whether a saturation archetype appears are
separable observations.

---

### Secondary Observations

Per frame, also note:

- **Topology score** (room class / material class / spatial proportions, 0–3 per
  ANCHOR_SUPPRESSION_BENCHMARK.md scoring criteria): track whether overall topology
  continuity holds through slots 4–7 relative to prior baselines.

- **Atmospheric continuity:** Is warm amber light present through the sequence?
  Note any frames where it degrades or is replaced.

- **Unexpected attractor slots:** Does featured prop behavior appear at an unexpected
  slot (e.g., slot 4 neutral hold, slot 6 neutral hold)? If a slot not targeted by
  the detail role shows strong defining-prop pull, note the frame and position.

- **Late-chain spatial migration:** Note which frame shows first adjacent-space
  entry relative to prior baselines. Does moving the detail role to slot 8 change
  the spatial migration trajectory through frames 5–7?

---

## Pre-Registered Decision Framework

**Committed before reviewing results. Do not adjust post-hoc.**

---

### OUTCOME X — Featured prop follows detail role to slot 8 AND frame-8 archetype incidence increases

**Condition:** Slot 8 shows featured defining-prop presence in both runs. Frame 8 also
shows a topology saturation archetype (brick arch, staircase foyer, or equivalent
architectural class departure) in one or both runs — incidence higher than the slot-6
discriminator baseline (0/2).

**Interpretation:** Slot semantic routing survives late placement. The defining prop
follows the role to the end of the continuation chain. Additionally, moving the
re-grounding event to slot 8 (the sequence termination point) appears to have changed
late-sequence saturation behavior relative to the slot-6 baseline. This is consistent
with the semantic stabilization / continuity-budget framing: less runway after the
re-grounding event means different saturation trajectory, and here the re-grounding
event is the terminal frame — no runway remains.

**Architectural implication:** Slot semantic routing is not range-limited at slot 8
in an 8-slot chain. The slot position of the stabilization event affects downstream
saturation behavior. Slot sequencing should account for both local routing and
trajectory-level effects.

**Register:** If confirmed across both runs — observation-with-replication.
Document in EVOLUTION.md. Portability scope: probable behavioral class. Do not
promote to confirmed finding until second-source replication.

---

### OUTCOME Y — Featured prop follows detail role to slot 8 BUT frame-8 archetype incidence remains low

**Condition:** Slot 8 shows featured defining-prop presence in both runs. Frame 8
does NOT show a topology saturation archetype — clean domestic topology holds as
in the slot-6 discriminator (0/2 archetype).

**Interpretation:** Slot semantic routing survives late placement. Outcome A from the
discriminator replicates at slot 8. However, the stabilization-event / continuity-budget
hypothesis is not supported by the saturation incidence data — moving the re-grounding
to slot 8 did not increase archetype incidence relative to slot 6. Either the slot-6
baseline 0/2 result was not caused by re-grounding position, or the mechanism requires
a wider observation window (more runs, different source) to detect.

Do not rescue by redefining the saturation measure or the incidence threshold.
Document the null on the stabilization hypothesis precisely.

**Register:** Slot semantic routing at late positions — observation-with-replication if
both runs confirm featured prop at slot 8. Stabilization hypothesis — null at current
evidence level. Document separately.

---

### OUTCOME Z — Featured prop does NOT follow detail role to slot 8

**Condition:** Slot 8 does NOT show featured defining-prop presence in either run.
The record crate or equivalent activity prop is absent, incidental, or background
at slot 8 despite the detail role framing.

**Interpretation:** Slot semantic routing has a positional range limit, or late-chain
placement weakens the role-following behavior. By slot 8, the continuation chain has
migrated spatially through threshold and adjacent space — the renderer's sequential
generation context may override vocabulary-level role conditioning at this distance
from the origin environment. This would be the first evidence of a bounded operational
range for slot semantic role as a behavioral lever.

This is a boundary-condition finding, not a mechanism failure. Outcome A (role
following at slot 6) remains confirmed. Outcome Z adds the constraint that the
behavioral routing layer may attenuate as the continuation chain migrates spatially.

Note what does appear at slot 8 — whether the detail-role language produces
a different kind of close-up or detail behavior, even if the defining prop is
not the subject.

**Register:** Observation-level boundary condition. Document range-limit finding
precisely. Do not generalize beyond 8-slot continuation chains on this source.

---

### OUTCOME W — Results are mixed across the two runs

**Condition:** One run shows featured prop at slot 8; the other does not. Or one run
shows topology archetype and the other does not. Results are inconsistent across runs.

**Interpretation:** Do not promote either direction. Run variance is too high for
interpretable signal at two-run sample size. Do not attempt to average the result
or pick the "more reliable" run.

Design a replication run (minimum 2 additional runs) before interpreting. If
replication also returns mixed results, the finding may be genuinely variance-
dominated at this slot position — which is itself a structurally informative result
about late-chain semantic routing stability.

---

## Interpretation Before Action

1. Review all frames. Score per Primary Observation tables.
2. Write raw verdict paragraph before revisiting EVOLUTION.md.
3. Apply outcome decision framework above.
4. If Outcome X or Y: write observation in EVOLUTION.md → append to
   "Benchmark Results: Slot-4 Discriminator" secondary findings, or create a new
   results section if the finding warrants it.
5. If Outcome Z: document range-limit finding at observation-level.
   Note implications for slot library metadata (trajectory-level range bounds).
6. If Outcome W: document precisely. Design replication before interpreting.

**Do not update architectural direction in EVOLUTION.md before completing step 2.**

This benchmark narrows uncertainty on two questions simultaneously:
1. Does slot semantic routing have a positional range limit?
2. Does the position of the detail role in the sequence affect global continuation
   trajectory (saturation incidence)?

Even a clean Outcome X or Y is observation-with-replication, not a confirmed finding.
Second-source replication is required before either finding enters the architectural
direction register at confirmed level.
