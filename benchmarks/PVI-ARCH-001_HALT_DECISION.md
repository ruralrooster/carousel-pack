# PVI-ARCH-001 Halt Decision
**Benchmark ID:** PVI-ARCH-001
**Status:** invalidated — source-confounded
**Halt date:** 2026-05-31
**Autonomous Creative / carousel-pack**

---

## Decision

**PVI-ARCH-001 is halted after Phase A. Phase B will not execute.**

Governing rule: `PROMPT_VOCABULARY_ISOLATION_ARCH_BENCHMARK.md` §8 Source-Primacy Outcome.

> Trigger: Arch present in BOTH C0 runs (neutral vocabulary on record-browse source).
> Action: Halt C1–C3 generation. Mark PVI-ARCH-001 as invalidated — source-confounded.
> Successor benchmark required.

The trigger fired. The decision is applied without post-hoc reinterpretation.

---

## Basis

**Source:** `benchmarks/PVI-ARCH-001_C0_HALT_GATE_REVIEW.md` (2026-05-31)

C0 frame-by-frame scoring produced the following result:

| Run | Arch present | Frame position | Character |
|-----|-------------|----------------|-----------|
| C0-A1 | Yes | Frame 8 | Round semicircular arch; two arches (foreground + background); warm plaster/brick apartment archetype |
| C0-A2 | Yes | Frame 8 | Round semicircular arch; two arches; full environment migration to stone vaulted corridor — extreme saturation instance |

**C0 result: 2/2. Halt triggered.**

The record-browse source image — with neutral prompt vocabulary containing zero semantic cluster terms — activated the round-arch saturation archetype at frame 8 in both runs. Both arch instances were unambiguous and required no argument to score.

---

## Why This Is Source Contamination, Not Experimental Failure

PVI-ARCH-001 was designed to test vocabulary isolation: hold the source image constant, vary only the prompt vocabulary cluster, and observe which vocabulary activates the arch attractor.

The design assumed that prompt vocabulary was the primary independent variable and that the source image was a neutral carrier — present in all conditions, contributing equally to all conditions, and therefore not itself a confound.

The C0 result invalidates that assumption.

`record-browse.png` visually encodes the same semantic clusters being tested as vocabulary:

| Vocabulary cluster (prompt) | Visual encoding (source image) |
|-----------------------------|-------------------------------|
| Vinyl/music | Records visible, turntable, album covers |
| Bohemian aesthetics | Persian rug, string lights, plants, layered textiles |
| Vintage architecture | Warm lamp, characterful interior, period-adjacent furnishing |

Even when all three clusters are stripped from the prompt, the model reads the source image and receives the full semantic field visually. The isolation never happened. The independent variable (prompt vocabulary cluster) was not, in fact, the only thing activating the dependent variable (arch attractor).

**This is not a failed benchmark. It is a halted one.** The halt gate performed its function: it caught the invalidation condition after 2 runs rather than allowing 6 more runs to generate uninterpretable data. The governance layer worked.

---

## What Is Preserved

The following elements of PVI-ARCH-001 are valid, correctly designed, and carry directly into the successor benchmark:

- **Research question:** Within the record-browse semantic field, which vocabulary cluster activates the arch attractor? This question remains open and well-posed.
- **Candidate semantic clusters:** The three-cluster taxonomy (vinyl/music, bohemian aesthetics, vintage architecture) is correctly specified and correctly separated.
- **Template vocabulary definitions:** §12 Appendix word lists are correct. Contamination controls are sound.
- **Decision rules:** §8 decision trees (single-cluster, multiple-cluster, interaction required, full suppression) carry over unchanged.
- **Scoring protocol:** §7 arch threshold is correctly specified.
- **Prompt audit methodology:** The contamination check plus structural compatibility check approach is correct.
- **Halt gate design:** The C0 null-condition run and 2/2 halt threshold worked exactly as designed.

**What needs to change:** the source image.

---

## Unregistered Finding

**Epistemic status: Observation-level. Not yet registered in EVOLUTION.md.**

> `record-browse.png` with neutral prompt vocabulary (all three semantic cluster terms absent from all slot fields) activates the round-arch saturation archetype at frame 8 in 2/2 runs.

This finding was not pre-registered. It is an emergent result of the C0 halt gate. It is not advanced to EVOLUTION.md on the basis of 2 runs and an unplanned observation. It requires calibration before registration.

**Interpretive note:** This result is consistent with the NIB-001 confirmed finding but adds precision to the mechanism. NIB-001 showed that a semantically neutral source image (`on-floor.png`) with neutral vocabulary produces zero arch across 12 runs. PVI-ARCH-001 C0 shows that a visually rich semantic source (`record-browse.png`) with neutral vocabulary produces arch 2/2 at frame 8. The contrast suggests the semantic field is encoded in the source image's visual content, not only in the prompt vocabulary.

Both the NIB-001 finding and this observation are consistent with a model in which:

```
arch activation = f(visual_semantic_content, prompt_vocabulary)
```

NIB-001 tested: visual_semantic_content=neutral, prompt_vocabulary=neutral → arch absent.
PVI-ARCH-001 C0 tested: visual_semantic_content=full_record_browse, prompt_vocabulary=neutral → arch present.

The remaining cell — visual_semantic_content=neutral, prompt_vocabulary=one_cluster_at_a_time — is what the successor benchmark needs to test. That cell is the vocabulary isolation experiment in its cleanest form.

This interpretive note is not a calibration. It is context for the successor design.

---

## Successor Benchmark Requirements

The successor benchmark (tentative designation: PVI-ARCH-002) requires:

**1. A semantically neutral source image**

Selection criteria:
- Indoor, tightly bounded interior space — same continuation architecture as record-browse series
- Subject clearly present with consistent identity anchors (distinctive features, layering)
- No visible records, turntable, or vinyl props in the source image
- No Persian or woven rug visible
- No string lights
- No trailing plants or macramé
- Architecturally generic interior — no period building details, no characterful plaster, no warm brick visible
- Verified to produce 0/2 arch under neutral vocabulary before isolation conditions run (same C0 null procedure as PVI-ARCH-001)

A source image meeting these criteria must be confirmed via a fresh C0 null run before PVI-ARCH-002 is authorized for Phase B execution.

**2. Identical isolation design**

Once a clean source is confirmed:
- Three isolation conditions (C1/vinyl, C2/bohemian, C3/vintage architecture) carry over from PVI-ARCH-001 templates with source image path updated.
- §7 scoring protocol unchanged.
- §8 decision rules unchanged.
- §9 contamination controls unchanged.

**3. Updated benchmark document**

A new benchmark document (PVI-ARCH-002) should be written from PVI-ARCH-001 with:
- Source image updated to the neutral candidate
- §2 Prior Constraint section updated to include the PVI-ARCH-001 C0 finding as an additional constraint: "record-browse.png provides sufficient visual semantic activation for arch attractor without prompt vocabulary reinforcement."
- §5 Null Condition rationale updated to reference both NIB-001 (neutral source, neutral vocab → 0/96 arch) and PVI-ARCH-001 C0 (record-browse source, neutral vocab → 2/2 arch at frame 8).
- Status: draft until approved.

---

## Benchmark Status Update

`PROMPT_VOCABULARY_ISOLATION_ARCH_BENCHMARK.md` status: `approved` → `invalidated — source-confounded`

Completion: Phase A only (2 runs, 16 frames).
Phase B: not executed.
Phase B findings: none — no isolation condition data.

The benchmark document's approval gate checklist reflected a correctly reviewed and approved design. The invalidation is not a design defect — it is an empirical finding that the design's source-image assumption did not hold. The approval process was sound; the assumption it could not test was the visual semantic content of the source image itself.

---

## Lineage

```
NIB-001 (confirmed finding: arch = semantically conditioned)
    ↓
PVI-ARCH-001 (design: isolate vocabulary clusters in record-browse source)
    ↓
PVI-ARCH-001 C0 Phase A (2026-05-31): source-primacy halt
    ↓
PVI-ARCH-001_C0_HALT_GATE_REVIEW.md
    ↓
This document (PVI-ARCH-001_HALT_DECISION.md)
    ↓
PVI-ARCH-002 (successor: neutral source, same isolation design)
```

---

*Halt decision recorded 2026-05-31.*
*Governing spec: `PROMPT_VOCABULARY_ISOLATION_ARCH_BENCHMARK.md` §8 Source-Primacy Outcome.*
*Benchmark ID: PVI-ARCH-001. Phase A complete. Phase B not executed.*
