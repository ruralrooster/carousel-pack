# PROFILE_LINEAGE_RATIONALE.md

**Document type:** Governance rationale — infrastructure design record  
**Scope:** Benchmark-scoped profile architecture and execution authorization model  
**Created:** 2026-05-28  
**Status:** Active — constitutional to the governed experimentation substrate  
**Applies to:** NIB-001 and all subsequent benchmarks using the carousel-pack execution stack  

---

## Purpose

This document captures the governance rationale behind design decisions that emerged during NIB-001 Phase 1 preparation. These decisions are now part of the operating constitution of the carousel-pack experimentation substrate. They must not be reconstructed from conversation memory or re-derived informally in future sessions.

The decisions recorded here are not implementation preferences. They are load-bearing governance constraints whose rationale was established through direct encounter with failure modes — interpretive drift, contamination creep, provenance collapse, silent inheritance, and runtime mutation. Each decision closes a specific class of failure.

---

## 1. Temporal Stratification of Containment Layers

A governed benchmark in this stack operates across three containment layers, each addressing a distinct class of failure at a distinct moment in the experiment lifecycle.

**Layer 1 — Source Image Isolation (initialization)**

The source image is selected and audited before any prompt language is drafted. It is the strongest containment layer because it removes inherited environmental priors from the continuation model's visual context. No vocabulary intervention can compensate for a source image that already carries the cultural or spatial register under investigation. Source image selection is a one-time initialization decision; once the benchmark is approved for execution, it cannot be revisited without voiding the run set.

**Layer 2 — Prompt-Language Isolation (design time)**

Forbidden vocabulary lists prevent semantic-field reintroduction through the text prompt. This layer operates after source image selection and before generation. The key property of this layer: it cannot repair a contaminated source image, but it can prevent the text prompt from reconstituting the same latent attractor that the source image exclusion was designed to suppress.

**Layer 3 — Governance and Process Isolation (lifecycle-spanning)**

Frozen runtime, append-only findings register, predeclared interpretation branches, approval-gated transitions, and raw-verdict-before-consultation requirements. This layer spans the full benchmark lifecycle — before, during, and after generation. It prevents post-hoc narrative rescue and interpretive drift regardless of what the evidence shows.

**The critical property of temporal stratification:** each layer operates at a different phase, so a later-stage intervention cannot retroactively compromise an earlier-stage containment decision without leaving evidence. The layers do not compound in parallel; they sequence in depth.

---

## 2. Forbidden Terms as Proxies for Register Control

The forbidden vocabulary lists in `NEUTRAL_TEMPLATE_ISOLATION_BENCHMARK.md` §5 are not the primary control mechanism. They are proxies for register control.

The actual threat is semantic gravity: the renderer has learned latent spatial and cultural attractors that can be activated by vocabulary clusters, image environments, activity types, or aesthetic signals — not by any single term in isolation. A prompt can reconstitute the same cultural register through synonym, implication, or architectural metaphor even without any literal forbidden term.

This means:

- The audit process must evaluate register, not just lexical presence.
- A prompt that passes literal term checking may still fail if it assembles the same latent vocabulary cluster through permitted terms used in combination.
- Source image selection is a stronger control than vocabulary restriction because it operates at the visual-environment level rather than the linguistic level.
- The forbidden term list is a bounded sample of vocabulary that is known to activate specific attractors. It is not exhaustive.

**Practical implication:** During prompt audit, the reviewer must ask "does this prompt assemble the cultural grammar of a bohemian creative apartment?" — not only "does this prompt contain the word 'arch'?"

---

## 3. Why NIB-001 Requires a Dedicated Benchmark-Scoped Profile

**Location:** `characters/_benchmarks/nib_001/`

A benchmark-scoped profile is required — not an existing production profile with a source image path swapped — for the following reasons:

**Chain of custody.** The profile is part of the execution state of a specific governed benchmark. If it is shared with or inherited from a production profile, the execution state becomes partially undefined — the benchmark ran "mostly with this profile but also with prior state from that one." That ambiguity cannot be resolved from the record after the fact.

**Provenance isolation.** The NIB-001 source image (`queue/on-floor.png`) was selected through a structured audit against a specific forbidden semantic field. A profile that inherits from a prior record-browse profile implicitly carries the prior profile's semantic associations, wardrobe decisions, camera settings, and environment context — none of which passed through the NIB-001 audit. Even if the inherited values happen to be acceptable, the audit clearance does not apply to inherited state. Only explicitly declared and audited values are clean.

**Replayability.** A dedicated profile under `characters/_benchmarks/nib_001/` creates a self-contained execution artifact. A replay six months from now loads that profile and knows exactly what subject definition, source image, and execution context were in scope. No human memory is required to verify that the replay is equivalent to the original run.

**Audit-distinguishability at scale.** The `_benchmarks/` subdirectory prefix (underscore convention) separates benchmark-scoped profiles from production character profiles at the filesystem level. This is machine-distinguishable — an audit script can verify that no benchmark profile is being used in production without reading file contents.

**Inheritance prohibition.** A benchmark-scoped profile must declare `inheritance_prohibited: true`. This is not merely a naming convention. It is a governance rule: no other benchmark or production run may inherit from this profile unless a subsequent benchmark explicitly references it by path and includes that reference in its own approval record.

---

## 4. Bilateral Reference Requirement

Profile lineage is only reconstructable if references exist in both directions simultaneously.

**Forward reference** (benchmark spec → profile):  
The benchmark spec or prompt design document records the exact path to the benchmark-scoped profile.  
`characters/_benchmarks/nib_001/profile.yaml`

**Backward reference** (profile → benchmark spec):  
The profile records the benchmark ID and the canonical path to the benchmark spec.  
`benchmark_id: NIB-001`  
`benchmark_spec: NEUTRAL_TEMPLATE_ISOLATION_BENCHMARK.md`

**Why both directions are required:**

A forward-only reference allows traversal from benchmark to profile, but not from profile to benchmark. If a profile is later found in isolation — in an archive, a recovery, or a partial state — there is no way to determine which benchmark it belongs to without human memory. A backward-only reference (profile knows its benchmark, but benchmark doesn't record the profile path) fails in the opposite direction.

Bilateral references upgrade the profile from a configuration artifact into a governed node in the experiment graph. Every edge in the lineage chain becomes traversable in both directions:

```
Benchmark Spec ↔ Benchmark-Scoped Profile ↔ Canonical Source Asset
```

This is the minimum structure required for lineage to be machine-verifiable rather than human-memory-dependent.

---

## 5. Canonical vs. Runtime Provenance

The source image for a benchmark run has two distinct provenance identities that must be recorded separately.

```yaml
source_image_canonical: queue/on-floor.png
source_image_runtime: source/on-floor.png
```

**Canonical provenance** (`source_image_canonical`) answers: "What was the image that underwent audit review and was approved as the source for this benchmark?"

This field is immutable. It records the path at which the image existed when the audit was performed. It is what EVOLUTION.md entries and CHANGELOG entries cite when referring to the source image selection. It does not change if the image is copied, moved, or renamed for operational reasons.

**Runtime provenance** (`source_image_runtime`) answers: "What file path did the generator consume during execution?"

This field records the operational location of the image at the time generation occurred. It may differ from the canonical path if the image was copied from `queue/` to `source/` as a pre-execution setup step.

**Why the distinction matters:**

In small, stable systems, these fields often collapse to the same value. As execution environments move — SSD, local cache, replicated runtime, cloud runner, archived replay — collapsing them breaks replayability. A future replay cannot verify that the correct image was used if the only record is an operational path that no longer exists or that has been overwritten.

The canonical path is the epistemic record. The runtime path is the operational log. They answer different questions and must not be conflated.

---

## 6. Exclusivity Rule

A benchmark-scoped profile is exclusive to the benchmark that created it.

**Rule:** A profile created for NIB-001 under `characters/_benchmarks/nib_001/` may not be inherited by any other benchmark or production run unless:

1. A subsequent benchmark explicitly references the profile by its exact path in its own approved benchmark spec.
2. That reference is included in the subsequent benchmark's approval record in `CHANGELOG.md`.
3. The referencing benchmark's prompt design document explicitly audits the inherited profile values for compatibility with the new benchmark's forbidden semantic field.

Reuse without these conditions is prohibited because: the profile was audited in the context of NIB-001's specific research question and forbidden semantic field. Reuse in a different context extends the audit clearance beyond its original scope. That extension is only legitimate if it is explicitly re-evaluated under the new benchmark's governance.

**Practical implication:** If a future benchmark wants to use the same subject profile and source image as NIB-001, it must create its own profile file, re-run the source image audit against its own forbidden semantic field, and record that audit in its own prompt design document. It may not simply inherit from `characters/_benchmarks/nib_001/` and assume the prior audit applies.

---

## 7. Atomic Execution Authorization

The execution authorization for Phase 2 of a governed benchmark is a single indivisible governance transition. It consists of:

```
Execution Authorization Commit
├── benchmark-scoped profile YAML
│   ├── source_image_canonical
│   ├── source_image_runtime
│   ├── benchmark_id
│   ├── benchmark_spec path
│   ├── inheritance_prohibited: true
│   └── all subject/shoot/style fields
├── bilateral references
│   ├── forward: benchmark spec records profile path
│   └── backward: profile records benchmark spec path
├── frozen-state confirmation
│   ├── generator.py — unmodified since approval
│   ├── providers/ — unmodified since approval
│   ├── config.yaml — unmodified since approval
│   └── templates/ — unmodified since approval
└── CHANGELOG.md round 3 authorization entry
    ├── profile path
    ├── source image canonical path
    ├── frozen-state confirmation
    └── explicit Phase 2 authorization statement
```

These components must be committed together in a single session without interruption.

**Why atomicity is required:**

Any partial intermediate state creates ambiguity about what was authorized. Specific failure modes of partial authorization:

- **Profile exists without CHANGELOG entry:** The profile may have been created speculatively, before authorization was complete. It cannot be determined from the record whether it was part of a completed authorization or an abandoned attempt.
- **CHANGELOG entry exists before profile is complete:** The authorization record pre-dates the artifact it authorizes. The record is not constitutive — it describes a state that did not yet fully exist when it was written.
- **Bilateral references incomplete:** The profile exists and is referenced by the benchmark spec, but the profile does not reference the benchmark spec. A future agent traversing the lineage from the profile cannot locate the governing benchmark without external knowledge.
- **Provenance fields incomplete:** The profile exists with `source_image_canonical` but not `source_image_runtime` (or vice versa). A replay cannot verify execution equivalence.

**Session interruption risk:** A session boundary (compaction, context window exhaustion, manual interruption) can freeze a partial state permanently. The execution authorization session must complete the full commit before any interruption occurs. If the session is interrupted before the commit is complete, the partial artifacts must be explicitly discarded or completed before proceeding.

---

## 8. Why Partial Authorization States Are Invalid

Partial authorization states are invalid — not merely incomplete — because:

**The CHANGELOG entry is performative, not descriptive.** A round 3 authorization entry does not describe a decision that was made. It creates the authority for Phase 2 execution to proceed. If the artifacts it authorizes are not yet fully committed at the time the entry is written, the entry authorizes a state that does not yet exist. That is not a governance transition; it is a documentation error that will be indistinguishable from a legitimate authorization in the permanent record.

**Gaps are where drift enters.** The specific failure modes the governance model was designed to suppress — interpretive drift, silent inheritance, provenance collapse — all enter through ambiguous intermediate states. A partial authorization state is an ambiguous intermediate state by definition.

**Legitimacy must be machine-verifiable.** If an authorized execution state requires human memory to distinguish from a partially-authorized state, legitimacy is not machine-verifiable. The entire value of the governance machinery depends on legitimacy being inferrable from the record structure, not from recalling what happened in what order.

A partial state must be either completed atomically or explicitly invalidated in the record before any subsequent session proceeds.

---

## Document Authority

This document records governance rationale that has constitutional status in the carousel-pack experimentation substrate. It may not be superseded by informal session decisions. Changes require a CHANGELOG entry and steward acknowledgment.

Future benchmarks must conform to the patterns described here, or explicitly document a reasoned deviation in their own benchmark spec under a section titled "Deviation from PROFILE_LINEAGE_RATIONALE.md."

---

*Status: active. Rationale established 2026-05-28 through NIB-001 Phase 1 preparation and pre-authorization design review.*
