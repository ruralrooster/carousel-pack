# NIB-001 — EVOLUTION.md Calibration Report
**Autonomous Creative / carousel-pack**
Created: 2026-05-29 | Status: Complete

---

## Provenance

This document preserves the calibration output produced in the carousel-pack repository
stewardship session (2026-05-29). The calibration was performed after:

- Generation complete (12 runs / 96 frames)
- Full frame review complete (GPT reviewer session, ungoverned observational review)
- Raw verdict written prior to EVOLUTION.md consultation
- Timestamp amendment applied (`benchmarks/NIB-001_RAW_VERDICT_PRE_EVOLUTION_REVIEW.md`)
- Reviewer disclosure recorded

**Source session:** Carousel Pack Builder repository stewardship (2026-05-29)
**Governing spec:** `NEUTRAL_TEMPLATE_ISOLATION_BENCHMARK.md` §8 Phase 4, §9 successor table
**Source documents read:** `EVOLUTION.md` (3393 lines, full document) and
`NEUTRAL_TEMPLATE_ISOLATION_BENCHMARK.md` were read directly before calibration began.

**Lineage position:**

```
Raw Verdict (NIB-001_RAW_VERDICT_PRE_EVOLUTION_REVIEW.md)
    ↓
This Document (NIB-001_CALIBRATION_REPORT.md)
    ↓
EVOLUTION.md Registration
```

---

## Calibration Basis

Before proceeding to register assignments: the pre-registered decision rule in NIB-001
§9 specifies three successor branches keyed to the observational outcome. The result
maps cleanly:

- Arch absent across all 96 frames → `successor_actions_if_arch_absent`
- Pre-registered register assignment for this branch: `confirmed_finding`
- Pre-registered conclusion: `semantic_field_is_primary_driver`

The governance framework's function is to translate benchmark outcomes into register
assignments through pre-specified rules. The analysis below applies those rules and
accounts for scope constraints the pre-registration does not automatically resolve.

---

## 1. Epistemic Register

**Primary finding (arch absence): Confirmed finding**

The benchmark meets the EVOLUTION.md confirmed-finding standard: a hypothesis survived
a controlled experiment with a pre-specified decision rule. The null was not confirmed
(arch absent = null requires arch present). Arch absence constitutes affirmative evidence
for the semantic-field hypothesis. The pre-specified decision rule maps this result to
confirmed_finding.

The result is uniform and unambiguous: 0/96 arch instances across 12 runs, 3 slot
positions, and all 8 frames per run. No run approached the arch threshold. No ambiguous
curved forms required secondary review. This is not a marginal result.

**Secondary finding (slot routing in neutral field): Observation-with-replication, cumulative**

Routing confirmation in NIB-001 (8 runs × slot 4, 2 runs × slot 6, 2 runs × slot 8,
all correctly resolved) adds substantial cumulative evidence to the slot-4 discriminator
finding already registered at observation-with-replication. NIB-001 used a different
source image (on-floor.png vs. record-browse), which may constitute the second-source
replication that HANDOFF.md identified as the threshold for portability upgrade.

However: NIB-001 was not designed as a routing replication benchmark and the routing
observation was secondary. The formal upgrade to confirmed-finding level at (probable
behavioral class) scope should be flagged as a register review question for a subsequent
session, rather than advanced here without a dedicated pre-specified decision rule for
the routing claim. The current standing: observation-with-replication, cumulative —
materially strengthened toward confirmed finding.

**Routing/arch decoupling (new observation): Observation-level**

The decoupling of routing from arch activation is an emergent observation from NIB-001,
not a pre-registered outcome. It is not pre-specified, not independently benchmarked,
and not designed to confirm a mechanism claim. Observation-level is the correct register.
It should not be promoted here regardless of how analytically clear the separation appears.

---

## 2. Portability Scope

**Primary finding (arch absence): (renderer-specific)**

The NIB-001 §9 portability classification specifies:

```
portability_class:
  if_negative: semantic_field_dependent
```

`semantic_field_dependent` maps to **(renderer-specific)** under EVOLUTION.md's portability
framework: the finding is about how this renderer's latent space organizes the arch
attractor. The specific arch topology, its cultural weighting, and its semantic-field
dependency are characteristics of this renderer's training distribution. They should not
be assumed to transfer to other backends without re-deriving from direct observation.

The EVOLUTION.md portability governance is explicit: "Claims introduced without an
explicit portability tag should be treated as renderer-specific by default. The
conservative direction is correct: an untagged observation is more likely to be a Flux
artifact than a general principle."

Could the finding support **(probable behavioral class)** — the narrower claim that
semantic fields can gate architectural attractor states while preserving slot routing?
Possibly. But the EVOLUTION.md standard requires: "likely to appear in other
continuation-capable generative systems, possibly expressed differently." One renderer,
one source class, one neutral semantic domain, one reviewer lineage. The evidence is
insufficient to claim behavioral class portability at this stage. That upgrade requires
cross-renderer evidence.

**Secondary finding (routing): (probable behavioral class)**

Consistent with the existing EVOLUTION.md entry for the slot-4 discriminator:
"Register: observation-with-replication (two runs, same source). Portability scope:
probable behavioral class — the mechanism likely generalizes to other continuation-capable
generative systems." NIB-001 strengthens this finding without changing its portability tag.

**Routing/arch decoupling: (renderer-specific)**

The decoupling is a description of how this renderer distributes mechanism responsibility
between semantic routing and attractor activation. It is a Flux Kontext characterization.
The general structural claim — that routing and attractor activation are separable
mechanisms in continuation-capable systems — is an inference consistent with the
observation, not an independently confirmed finding. Treat as renderer-specific until
cross-renderer evidence accumulates.

---

## 3. Successor Action

**Follow pre-registered successor directly: prompt vocabulary isolation test (arch context)**

§9 specifies: `next_benchmark: prompt_vocabulary_isolation_test`. This is a benchmark
about arch activation specifically — distinguishable from the prior vocabulary isolation
work, which tested motion collapse and environmental persistence. The arch vocabulary
isolation test asks: within the record-browse semantic field, which vocabulary cluster
or semantic component is the primary arch activator? Vinyl/music vocabulary? Bohemian
spatial aesthetics? Vintage architecture language? An interaction of all three?

This is the next discriminator: NIB-001 established that the full neutral field suppresses
arch. The arch vocabulary isolation test isolates which components of the non-neutral field
are load-bearing for arch activation.

**Also required: Second-source routing replication**

HANDOFF.md experiment #2 remains valid and is now closer to executable. NIB-001 may
constitute partial second-source replication for the routing finding (different source
image, different activity class), but as noted above, the formal routing upgrade should
proceed through a dedicated benchmark. This can be designed in parallel with the arch
vocabulary test.

**Reprioritization note: Saturation position review**

The saturation position review (HANDOFF.md priority #1) was designed to characterize
where arch appears in the continuation chain across prior runs, supporting the
stabilization hypothesis. NIB-001 has substantially resolved the underlying question from
a different angle: arch is semantic-field dependent. The saturation position review
retains value for characterizing arch-position distribution within the record-browse
context but is no longer the critical path for the semantic-field question. It is not
superseded — it may provide useful data for the arch vocabulary isolation test design —
but should be deprioritized relative to the pre-registered successor and routing
replication.

---

## 4. Calibration Rationale

*Preserved as distinct section per governance agreement, separate from observational
findings.*

The confirmed-finding register was applied to the arch-absence finding on the following
grounds:

The pre-registered decision rule specifies this register unambiguously. The governance
system's value is that it converts benchmark outcomes to register assignments without
post-hoc re-evaluation. Applying a more conservative register than pre-specified would
require a specific reason grounded in the current evidence — not general caution — and
would represent an ungrounded departure from the benchmark's decision architecture.

Portability restraint was explicitly chosen despite the strength of the result. The result
is clean, uniform, and unambiguous. It would be easy to extend the confirmed finding to a
cross-renderer claim on the basis of its clarity. The decision not to do so was deliberate:
the benchmark used one renderer, one source class, one neutral semantic domain, one
reviewer lineage, and one continuity aesthetic. These are not weaknesses of the benchmark
— they are the conditions under which the result is valid. Extending validity beyond those
conditions requires evidence generated under those conditions.

The routing/arch decoupling was registered at observation-level rather than elevated to a
mechanism claim. The decoupling is analytically clear and the inference from it (general
stabilization dynamics + semantic-field-conditioned attractor states) is coherent. Coherent
inferences from observation-level data are still observation-level. A mechanism claim
requires a benchmark designed to confirm the mechanism, not a benchmark that produced a
consistent secondary observation.

The adjacent stabilization behaviors (warmth, hallway repetition, wood-surface
reinforcement) were noted as present without arch. These are observation-level findings
about what persists in the neutral field. They are consistent with a residual stabilization
tendency operating independently of the arch attractor, but they do not confirm that
mechanism. They were not pre-registered and should not be elevated beyond observation-level
on the basis of NIB-001 alone.

The decision not to retroactively upgrade the routing finding to confirmed-finding level
was also intentional. The routing observation in NIB-001 is strong and cumulative. But the
governance standard for confirmed finding requires a hypothesis to survive a controlled
experiment with a pre-specified decision rule. NIB-001's pre-specified decision rule was
about arch activation, not routing. Using the routing secondary observation to achieve a
confirmed-finding upgrade would be exactly the kind of opportunistic register promotion
EVOLUTION.md's governance framework was designed to prevent.

---

## 5. Recommended EVOLUTION.md Append Block

*For application to `EVOLUTION.md` after `## Planned: Phase 5 — Adaptive Orchestration`.*
*Append-only. No prior entries may be edited.*

---

```markdown
## Benchmark Results: Neutral Template Isolation (NIB-001)

**Source:** `on-floor.png` — subject on floor in a neutral contemporary interior.
New source; not record-browse. Canonical path: `queue/on-floor.png`. Runtime path: `source/on-floor.png`.
**Runs:** 12 total — 8 runs at slot 4 (nib_slot4 A1/A2/B1/B2/C1/C2/D1/D2), 2 runs at
slot 6 (nib_slot6 A1/A2), 2 runs at slot 8 (nib_slot8 A1/A2). 96 total frames.
**Benchmark spec:** `NEUTRAL_TEMPLATE_ISOLATION_BENCHMARK.md`
**Generation record:** `benchmarks/NIB-001_GENERATION_RECORD.md`
**Raw verdict record:** `benchmarks/NIB-001_RAW_VERDICT_PRE_EVOLUTION_REVIEW.md`
**Review agent:** GPT reviewer session (ungoverned observational review; pre-EVOLUTION
consultation isolation confirmed by assertion; timestamp: 2026-05-28 ~22:40–23:10 CDT)
**Frozen runtime confirmed:** generator.py, providers/, config.yaml, and all pre-existing
templates/ unmodified throughout generation.

---

### Research Question

Can the round arch saturation archetype emerge in a neutral indoor semantic field —
absent vinyl culture, music priors, bohemian apartment cues, and vintage architecture
language?

---

### Primary Finding: Arch Absent — Semantic Field Hypothesis Supported

**Register: Confirmed finding**
**Portability scope: (renderer-specific)**

Across all 96 frames in 12 NIB-001 runs, zero confirmed round arch instances appeared.
No background arches, no partial/obscured arches meeting the §6a threshold, no ambiguous
curved forms requiring secondary review. All visible doorway structures remained
rectangular or near-rectangular throughout.

Per the pre-registered decision rule (§9): arch absent → `semantic_field_is_primary_driver`
→ `register_at: confirmed_finding`.

**What is confirmed:** The round arch saturation archetype observed in the record-browse
benchmark series is not a universal spatial-coherence default activated by sequence
structure alone. Under this renderer, the arch is a semantically conditioned attractor
state — its emergence requires the semantic field context the record-browse template
provides. Absent that semantic field, the arch did not appear across 12 runs with
identical slot structure, frame count, and continuation architecture.

**Portability restraint applied:** The confirmed-finding register is scoped to
(renderer-specific). The benchmark used one renderer, one neutral semantic domain, one
source image, and one reviewer lineage. The finding is confirmed within this
renderer/orchestration/source combination. It is not yet established as a cross-renderer
property. Second-source replication on a different renderer was not performed.

**What is not confirmed:** Whether semantic-field gating of architectural attractor states
is a (probable behavioral class) property generalizing across continuation-capable
generative systems. That upgrade requires cross-renderer evidence and is not justified
by this benchmark alone.

---

### Null Condition Evaluation

The NIB-001 null condition (§2) required both (a) arch present in neutral template AND
(b) no frame-position concentration to confirm the null. Arch was absent in all 96 frames.
The null was not confirmed. Arch absence is affirmative evidence for the semantic-field
hypothesis.

---

### Secondary Finding: Slot Semantic Routing Persisted in Neutral Field

**Register: Observation-with-replication (cumulative)**
**Portability scope: (probable behavioral class)**

Across all three template groups, the designated activity (reading) concentrated
compositionally at the assigned slot in every run:

- Slot-4 series (8 runs): reading activity at frame 4 in all 8 runs
- Slot-6 series (2 runs): reading activity at frame 6 in both runs
- Slot-8 series (2 runs): reading activity at frame 8 in both runs

This replicates Outcome A (slot-4 discriminator) across a new semantic field and a new
source image. The routing mechanism operates independently of the semantic content being
routed — established in the record-browse environment, now replicated in a semantically
distinct neutral environment with a different source and different defining activity.

**Note on register upgrade:** NIB-001 used a different source image (on-floor.png) and
different activity class (reading vs. vinyl browsing), which may constitute the
second-source replication HANDOFF.md identified as the threshold for portability upgrade.
However, routing was a secondary finding in NIB-001 — not the pre-specified primary
outcome — and the benchmark did not carry a pre-specified decision rule for the routing
claim. Formal upgrade to confirmed finding at (probable behavioral class) scope is
flagged for a dedicated register review rather than applied here.

---

### New Observation: Routing/Arch Decoupling

**Register: Observation-level**
**Portability scope: (renderer-specific)**

NIB-001 observationally separated two mechanisms that prior record-browse benchmarks
could not cleanly distinguish:

1. **Slot semantic routing** — mechanism by which the detail-role slot attracts
   compositional emphasis toward the defining activity prop
2. **Arch attractor activation** — mechanism by which the round arch saturation archetype
   surfaces in certain continuation sequences

Before NIB-001, both behaviors appeared in the record-browse series. It was possible that
a common mechanism (sequence-position coherence pressure, continuation-chain saturation
dynamics) drove both. NIB-001 decouples them observationally: routing persisted intact
under semantic isolation; arch activation was suppressed entirely.

The adjacent behaviors that persisted — late-sequence warmth amplification, hallway depth
repetition, wood-surface reinforcement — suggest that broader stabilization tendencies
remain active in the neutral field. The arch specifically was absent. This is more precise
than either (a) "arches are stochastic" or (b) "arches are purely structural."

The current evidence is consistent with a model in which the renderer possesses:
- General stabilization dynamics (present in neutral field)
- Semantic-field-conditioned attractor states (arch as one culturally weighted
  resolution mode, not the stabilization mechanism itself)

This is observation-level framing. It narrows the mechanism space without confirming a
specific mechanism. A confirmed mechanism claim requires a benchmark designed with a
pre-specified decision rule for the mechanism hypothesis.

---

### Adjacent Behaviors Under Semantic Isolation

**Register: Observation-level**
**Portability scope: (renderer-specific)**

NIB-001 observed the following stabilization-adjacent behaviors in the neutral field:

- Increased warm sunlight intensity in later frames
- Repetition of hallway depth compositions
- Increased wood-surface prominence

These did not resolve into arches, vintage architecture, or forbidden semantic-field
elements. They represent residual stabilization pressure that operates independently of
the specific arch attractor. Their relationship to the weighted-symbolic-anchor mechanism
and trajectory curvature hypothesis remains uncharacterized.

---

### Calibration Rationale

*Governance metadata — records the interpretive reasoning for the register assignments.
Distinct from observational evidence.*

**Why confirmed-finding was applied:** The pre-registered decision rule (§9) specifies
this register for the arch-absent outcome. The result was uniform across 96 frames with
no marginal cases. Applying a more conservative register without a specific evidentiary
reason would represent an ungrounded departure from the benchmark's decision architecture.

**Why portability was held at renderer-specific:** The result's strength warranted the
confirmed-finding register but not a portability expansion. The evidence base is one
renderer, one source class, one neutral semantic domain, one reviewer lineage. These are
the conditions under which the finding is valid, not limitations to overcome by inference.
Cross-renderer portability requires cross-renderer evidence.

**Why the decoupling was held at observation-level:** The routing/arch decoupling is
analytically clear and the inference from it is coherent. Coherent inferences from
observation-level data remain observation-level. Elevating the decoupling to a mechanism
claim on the basis of a secondary observation would be exactly the opportunistic register
promotion this framework was designed to prevent.

**Why routing was not upgraded to confirmed finding:** NIB-001's pre-specified decision
rule addresses arch activation, not routing. The routing evidence is cumulative and
strong, but advancing it to confirmed finding through a benchmark that did not have routing
as its primary pre-registered outcome would misuse the confirmed-finding register.

**Portability restraint is intentional, not uncertainty about the result.** The result is
clean. The restraint is epistemic discipline applied to the scope of inference, not doubt
about the finding within its evidential scope.

---

### Successor Action

**Pre-registered (§9):** Prompt vocabulary isolation test (arch context).

Distinguishable from prior vocabulary isolation work (which tested motion collapse and
environmental persistence). The arch vocabulary test asks: within the record-browse
semantic field, which vocabulary cluster is the primary arch activator? Vinyl/music
vocabulary specifically? Bohemian spatial aesthetics? Vintage architecture language?
An interaction of multiple components?

NIB-001 established that the full neutral field suppresses arch. The arch vocabulary test
locates the arch attractor more precisely within the record-browse semantic field's
component vocabulary.

**Also required before portability expansion:** Second-source routing replication on a
structurally different source type (different activity class, different interior topology).
Can be designed in parallel with the arch vocabulary test.

**Reprioritization:** The saturation position review (prior HANDOFF.md priority #1)
retains value for characterizing arch-position distribution within the record-browse
context but is no longer the critical path for the semantic-field question, which
NIB-001 has addressed from a stronger angle. It may be executed as supporting context
for the arch vocabulary test design but should not delay the pre-registered successor.

---

### Benchmark Status

`NEUTRAL_TEMPLATE_ISOLATION_BENCHMARK.md` status: `approved` → `completed`
```

---

## 6. Draft CHANGELOG Entry

*For carousel-pack CHANGELOG.md. Do not write to file without steward review.*

```
## 2026-05-29 (round 9)

**[add]** `benchmarks/NIB-001_CALIBRATION_REPORT.md` — calibration output preserved
as project artifact.

Calibration performed against full EVOLUTION.md (3393 lines) and
NEUTRAL_TEMPLATE_ISOLATION_BENCHMARK.md by stewardship session (2026-05-29).
Preserves register assignments, portability scope, successor action determination,
and calibration rationale before EVOLUTION.md registration.

**Register assignments:**
- Primary (arch absence): confirmed finding (renderer-specific)
- Secondary (routing): observation-with-replication, cumulative (probable behavioral class)
- Routing/arch decoupling: observation-level (renderer-specific)

**Successor action (§9 pre-registered):** Prompt vocabulary isolation test (arch context).

## 2026-05-29 (round 10)

**[update]** `EVOLUTION.md` — NIB-001 benchmark results registered (append-only).

Research question: Can the round arch saturation archetype emerge in a neutral indoor
semantic field absent vinyl culture, music priors, bohemian apartment cues, and vintage
architecture language?

Primary finding — confirmed finding (renderer-specific): zero confirmed arch instances
across 96 frames. The arch is a semantically conditioned attractor state under this
renderer — absent the record-browse semantic field, arch activation was suppressed entirely.
Per §9 pre-registered decision rule: arch absent → confirmed finding. Portability held at
(renderer-specific): one renderer, one source class, one neutral semantic domain.

Secondary finding — observation-with-replication (cumulative, probable behavioral class):
slot routing persisted across all 12 runs and 3 slot positions in neutral field. Replicates
Outcome A with new source/activity. Register upgrade to confirmed finding flagged for
dedicated review.

New observation — routing/arch decoupling (observation-level, renderer-specific): NIB-001
separated slot routing from arch attractor activation. Adjacent stabilization behaviors
(warmth, hallway repetition, wood-surface) persisted without arch. Mechanism claim held
at observation-level.

Calibration rationale section preserved in append.

Successor action: prompt vocabulary isolation test per §9.

**[update]** `NEUTRAL_TEMPLATE_ISOLATION_BENCHMARK.md` — status: `approved` → `completed`.
```

---

*Calibration report created 2026-05-29. Source: carousel-pack repository stewardship
session transcript. Governing spec: `NEUTRAL_TEMPLATE_ISOLATION_BENCHMARK.md`.
This document does not modify EVOLUTION.md — it preserves the calibration state that
authorizes the EVOLUTION.md append.*
