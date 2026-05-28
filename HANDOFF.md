# Carousel Pack Builder — Session Handoff
# Created: 2026-05-28

This document is for orienting a new Claude/Cowork session (or a human) picking up
this project on a new machine. Read this first, then read EVOLUTION.md.

---

## What This Project Is

A generative image carousel pack builder for Instagram content. Source images are
fed to a Flux Kontext continuation renderer via a slot-sequenced prompt system,
producing multi-frame carousel packs. The project has evolved into a research-driven
development system: behavioral benchmarks are run on the renderer, findings are
recorded in EVOLUTION.md, and architectural decisions are made only when grounded
in empirical results.

**The codebase lives in:** `carousel-pack-builder/`

**The research record lives in:** `carousel-pack-builder/EVOLUTION.md`

EVOLUTION.md is the contract layer. When the schema and the doc conflict, the doc
wins. Do not modify generator.py or any runtime configuration without a rationale
documented in EVOLUTION.md first.

---

## How to Orient a New Claude Session

Tell Claude:

> "This is the Carousel Pack Builder project. Please read EVOLUTION.md before we
> do anything. Pay particular attention to the Document Governance section at the
> top — it defines the epistemic registers, null condition requirements, portability
> scope tags, and the Frozen Runtime Principle that govern all research and
> implementation decisions in this project. Then read the bottom of the document
> for the most recent benchmark results and next experiments."

The most important sections for current context, in order:

1. **Document Governance** (top of EVOLUTION.md) — the rules that govern everything
2. **Benchmark Results: Slot-4 Discriminator** — the finding that slot semantic role
   is the behavioral attractor; confirmed Outcome A
3. **Benchmark Results: Late-Detail-Role Test** — most recent benchmark; Outcome Y
   confirmed; two key unregistered findings
4. **Architectural Finding: Orchestration-Renderer Mismatch** — most recent insertion;
   observation-level finding grounded in three benchmark observations
5. **Architectural Direction: Output-Observation Feedback Loop** — most recent
   insertion; hypothesis-level direction derived from the mismatch finding
6. **Planned: Phase 5** — what's coming next at the implementation level

---

## Where the Last Session Left Off

### Benchmarks completed (in order)

| Benchmark | File | Status | Key outcome |
|-----------|------|--------|-------------|
| Vocabulary Isolation A/B | benchmarks/VOCABULARY_ISOLATION_BENCHMARK.md | Complete | NULL — variation-file vocabulary is not the motion collapse driver |
| Environmental Persistence A/B | benchmarks/ENVIRONMENTAL_PERSISTENCE_BENCHMARK.md | Complete | Partial confirmation — vocabulary affects decay archetype at topology saturation |
| Anchor Suppression Test 1 | benchmarks/ANCHOR_SUPPRESSION_BENCHMARK.md | Complete | Lamp unsuppressible via vocabulary; crate suppressible but semantic field is not |
| Slot-4 Discriminator | benchmarks/SLOT4_DISCRIMINATOR_BENCHMARK.md | Complete | Outcome A confirmed — semantic role is the attractor, not position |
| Late-Detail-Role Test | benchmarks/LATE_DETAIL_ROLE_BENCHMARK.md | **Complete** | Outcome Y confirmed — role follows to slot 8; arch migrated to frame 6 in A1 |

### Most recent benchmark: Late-Detail-Role Test

**Runs:** A1 and A2, both against record-browse.png, using
`templates/variations_env_detail_slot8.yaml` (detail role at slot 8, neutral holds
at slots 4 and 6).

**Outcome Y confirmed:**
- Slot 8 featured prop: confirmed in both runs (wooden record crate, subject seated,
  compositionally dominant)
- Frame-8 saturation arch: absent in both runs (0/2)

**Unregistered finding — arch migration in A1:**
The round arch saturation archetype appeared at frame 6 (boundary continuity hold
slot) in A1 — two positions earlier than any prior archetype appearance. It did not
appear at frame 8 in either run. This points toward a revision of the stabilization
hypothesis: saturation pressure may be a fixed quantity that resolves somewhere in
the sequence regardless of detail-role position, rather than being suppressed by late
re-grounding.

**Secondary finding — neutral hold permeability (A2):**
A2 frame 4 (neutral hold slot) showed floor crate and turntable as prominent
foreground props despite the slot's explicit neutral specification. A2 frame 1 was
the richest activity-prop ground truth of any record-browse run (crate + turntable
simultaneously featured). The pattern: when the semantic field is established with
exceptional strength at the ground truth frame, subsequent neutral holds show reduced
suppression effectiveness. This is semantic inertia — directional momentum that
overrides local slot conditioning — not memory (recall of established content).
These have different corrective paths.

### Most recent EVOLUTION.md insertions (written end of last session)

Two new sections added immediately before "Planned: Phase 5":

1. **Architectural Finding: Orchestration-Renderer Mismatch** (observation-level)
   - Three-observation evidence trail: slot-timing sensitivity, routing/saturation
     dissociation (A1), neutral-slot permeability under field momentum (A2)
   - Core claim: the renderer tracks trajectory state richer than the orchestration
     layer represents; current system is stateless serialization
   - The routing/saturation dissociation in A1 is the most architecturally important
     finding: a single frame simultaneously showed routing success (featured prop at
     slot 8) and saturation resolution at a different slot (arch at slot 6). Two
     trajectory variables dissociated. The current slot schema conflates them.

2. **Architectural Direction: Output-Observation Feedback Loop** (hypothesis-level)
   - Resolves the "opaque renderer" problem: trajectory state doesn't require
     introspection; it can be inferred from generated outputs
   - Each frame observed → state estimate updated → next slot conditioned from
     updated estimate
   - Transforms orchestration from static template executor to adaptive
     observer-controller
   - Phase placement: Phase 6/7 prerequisite; Phase 5 should be designed so its
     data structures (metadata schema, per-frame annotation format) are compatible

---

## Next Experiments — Priority Order

### 1. Saturation position test (immediate priority)

**What:** Review all prior record-browse frames — not just frame 8 — for arch
presence at any position. The prior reviews were frame-8-only. A1 frame 6 arch
is the first anomaly that revealed this gap.

**Goal:** Build a saturation-position vs detail-role-position dataset:
- Slot 4 baseline (env_persistence + anchor_suppression, 8 runs): where did arch
  appear?
- Slot 6 baseline (slot4_discriminator, 2 runs): where did arch appear? (Both
  were frame-8-absent — but check all frames)
- Slot 8 baseline (late_detail, 2 runs): arch at frame 6 in A1, absent in A2

If arch position tracks inversely with detail-role position across the larger sample,
the revised stabilization framing gains empirical support.

**Note:** This is a review task, not a generation task. No new runs needed.
No generator.py changes. Just re-examine the existing frame outputs from prior runs.

### 2. Second-source replication of slot semantic routing

**What:** Run the slot semantic routing test (detail role moving between slot
positions) on a different tightly bounded interior source — not record-browse.

**Goal:** Slot semantic routing has been confirmed at slots 4, 6, and 8 on
record-browse (same source, same renderer). Before the finding enters the
architectural direction register at confirmed-finding level, it needs second-source
replication.

**Source requirements:** Tightly bounded interior, different room type from
record-browse warm apartment, distinctive defining prop that is not easily
semantically substituted.

### 3. Neutral hold permeability characterization

**What:** Characterize when and how much neutral hold suppression fails under
high semantic field pressure.

**Goal:** Two runs (discriminator A2, late_detail A2) showed reduced neutral hold
effectiveness following richly established ground truth frames. Is this specific to
record-browse's high-density activity cluster, or does it generalize?

**Design:** Run the slot6-discriminator structure against a source with a deliberately
lean ground truth frame vs the same structure against a source with a rich ground
truth frame. Compare neutral-slot suppression effectiveness.

### 4. Base-prompt isolation test (deferred)

**Why deferred:** This requires modifying generator.py — which is prohibited during
active benchmark series. It is staged after second-source environmental persistence
replication is complete.

**When to design:** After experiment 2 above returns an interpretable result.

---

## Frozen Runtime Status

**generator.py: DO NOT MODIFY** until the base-prompt isolation test is explicitly
designed and rationale is documented in EVOLUTION.md. The vocabulary benchmark
returned a null at variation-file vocabulary level; the base-prompt is the next
isolation layer, but it requires a formal benchmark design first.

No runtime changes between benchmark series runs. This is not caution — it is the
condition under which behavioral findings remain attributable to the variable under
study rather than to implementation drift.

---

## Key Files

```
carousel-pack-builder/
├── EVOLUTION.md                          # The research record and contract layer
├── HANDOFF.md                            # This file
├── generator.py                          # DO NOT MODIFY (see Frozen Runtime above)
├── main.py
├── config.yaml
├── benchmarks/
│   ├── LATE_DETAIL_ROLE_BENCHMARK.md     # Most recent — COMPLETE
│   ├── SLOT4_DISCRIMINATOR_BENCHMARK.md  # COMPLETE — Outcome A confirmed
│   ├── ANCHOR_SUPPRESSION_BENCHMARK.md   # COMPLETE
│   ├── ENVIRONMENTAL_PERSISTENCE_BENCHMARK.md  # COMPLETE
│   └── VOCABULARY_ISOLATION_BENCHMARK.md # COMPLETE — NULL primary result
└── templates/
    ├── variations_env_detail_slot8.yaml  # Most recent — Late-Detail-Role benchmark
    ├── variations_env_detail_slot6.yaml  # Slot-4 Discriminator baseline
    ├── variations_env_candid_8.yaml      # Original 8-slot candid baseline
    ├── variations_env_lamp_suppressed.yaml
    └── variations_env_recordcrate_suppressed.yaml
```

---

## Quick-Reference: Document Governance Rules

These govern everything in EVOLUTION.md. Don't violate them, even if an outcome
seems clear.

**Epistemic registers:** observation-level → hypothesis-level → architectural
direction → confirmed finding. Do not promote without the evidence standard for
the next level.

**Null condition requirement:** Every hypothesis-level concept must carry an
attached null condition. No null condition = the concept is not ready for
hypothesis-level inclusion.

**Portability scope tags:** (renderer-specific) / (probable behavioral class) /
(orchestration principle). Applied independently from epistemic register. A finding
can be highly confirmed and still renderer-specific.

**Frozen runtime:** No changes to generator.py, provider layer, or inference config
during active benchmark series. Document any changes between series in EVOLUTION.md.

**Raw verdict before consulting the doc:** When reviewing benchmark results, write
the raw verdict paragraph before re-reading EVOLUTION.md or prior benchmark sections.
This prevents the framework from contaminating the result interpretation.

**Do not rescue ambiguous outcomes:** If the result doesn't fit a pre-registered
outcome cleanly, document it precisely at the register the evidence supports. Do not
redefine the saturation measure, the threshold, or the outcome criteria after the
fact.

---

## Source Images

The primary benchmark source is `record-browse.png` — all five completed benchmark
series used this source. It shows a subject with teal-dipped hair seated on a Persian
rug, browsing vinyl records in a wooden floor crate, in a characterful apartment
interior (tall amber floor lamp, bookshelf, string lights, plants).

All record-browse runs used candid/documentary vocabulary register unless noted.

Second-source replication has not yet been run on any benchmark series.
