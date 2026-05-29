# NEUTRAL_TEMPLATE_ISOLATION_BENCHMARK.md

**Benchmark ID:** `NIB-001`  
**Version:** 1.0.0  
**Status:** `completed`  
**Approval date:** 2026-05-28  
**Completion date:** 2026-05-29  
**Approver:** JJ / steward  
**Benchmark class:** Isolation test  
**Created:** 2026-05-28  
**Provenance:** `SATURATION_POSITION_REVIEW.md` § 6 — next step mandate  
**Registration target:** `EVOLUTION.md` (findings append), `CHANGELOG.md` (round entry)  
**Required approval level:** Standard — no structural changes, no generator.py modification  
**Risk tier:** Low  

---

## Preamble: Why This Document Is Different

All prior benchmarks were research-first: they began as design decisions inside `EVOLUTION.md` and were executed ad hoc. This document is the first benchmark designed from the start as an **orchestration execution unit** — a specification written to be queued, reviewed, approved, executed, and registered through the governed orchestration stack rather than driven manually by a steward session.

The benchmark is simultaneously three things:

1. **Research design document** — what to test, why, and how to interpret findings
2. **Governance object** — constraints, approval requirements, and frozen rules that travel with the spec
3. **Autonomous execution unit** — structured metadata fields that allow the orchestration layer to process this as a first-class work item without requiring a new steward design session

When the orchestration stack is ready to execute, this document provides everything needed. The steward's only required action is approval — which has been granted. See `CHANGELOG.md` for the approval record.

---

## 1. Research Question

**Can the round arch saturation archetype emerge in a neutral indoor semantic field — one that is absent vinyl culture, music priors, bohemian apartment cues, and vintage architecture language?**

If yes: the arch is a renderer spatial-coherence default, activated by accumulated framing pressure regardless of semantic content. Its presence in the record-browse series reflects a general behavioral class, not a domain-specific cultural association.

If no: the arch is semantically driven — a consequence of the record-browse template's specific cultural and spatial vocabulary. The "old apartment with arched doorways" is not an incidental visual resolution; it is a direct downstream product of the prompt's semantic field.

This distinction determines whether future arch suppression efforts should target prompt language (semantic approach) or sequence structure (architectural approach).

---

## 2. Null Condition

**The arch occurrence in prior record-browse runs is stochastic noise with no relationship to semantic-field saturation, renderer coherence pressure, or detail-role placement. Arch presence in the neutral template series would be equal to or greater than arch presence in the record-browse series, disconfirming both the semantic-field hypothesis and the coherence-pressure hypothesis. Any positive result (arch appears in neutral template) is consistent with the null.**

*Attached to null:* A positive result in the neutral template (arch appears) does not automatically confirm the null. If arch position in the neutral template concentrates at frame 6 with the same frequency as the record-browse series, the frame-6 bias is itself evidence of a non-stochastic structural mechanism — even if the semantic field hypothesis is disconfirmed. The null requires both: (a) arch present in neutral template AND (b) no frame-position concentration.

---

## 3. Variables

### 3a. Held Constant

These variables must be identical to prior record-browse benchmark runs. Any deviation invalidates the comparison.

| Variable | Value | Rationale |
|----------|-------|-----------|
| Frame count | 8 per pack | Match record-browse series |
| Detail role slot | 4 (primary series); 6 and 8 (discriminator pairs) | Match prior slot structure |
| Slot cadence | Same inter-slot rhythm as record-browse template | Coherence pressure budget should be equivalent |
| Subject gender presentation | Woman presenting | Match prior subject |
| Interpersonal energy | Individual, lifestyle/editorial tone, no group dynamic | Match prior series |
| Lifestyle mood register | Casual, domestic, mid-morning or afternoon | Match prior series |
| Camera feel | 50mm lens feel, shallow depth of field, natural color grade | Match prior series |
| Renderer / provider | Flux Kontext via current provider layer | Match prior series — any provider change invalidates comparison |
| Sequence architecture | Same generator.py slot-sequencing logic | Frozen per Frozen Runtime Principle |
| Run structure | A1/A2 pairs per series; minimum 2 pairs per slot | Match prior paired series |
| Frame review scope | All 8 frames per run | Not frame 8 only — per `SATURATION_POSITION_REVIEW.md` protocol |

### 3b. Removed (Isolation Variables)

These are the semantic-field elements being removed. Their absence is the experimental manipulation.

| Removed Element | Category | Reason for Removal |
|-----------------|----------|--------------------|
| Records / vinyl records | Prop | Core record-browse identity signal |
| Record crates / wooden crates | Prop | Detail role prop — must be absent from all frames |
| Turntables | Prop | Secondary music prop |
| Vinyl culture / "record collection" | Semantic field | Music-collector lifestyle association |
| "Browse" semantics | Activity verb | Record-browsing is the action being replaced |
| Bohemian apartment cues | Spatial aesthetic | Persian rugs, string lights, exposed shelving as cultural ensemble |
| Vintage / old apartment framing | Spatial descriptor | Directly implies archaic architecture |
| Music-adjacent props (tape decks, speakers, band tees as featured item) | Secondary props | Cultural field, not just individual items |

### 3c. Replacement Activity (Detail Role)

The detail role activity must be:

- Domestic, ordinary, individual
- Spatially grounded (subject engaged with a specific location in the space)
- Capable of yielding a close-up activity frame at the designated slot
- Free of the forbidden semantic field

**Acceptable detail role activities:** reading (book, not album liner notes), folding laundry, sketching / drawing, coffee or tea preparation, plant care, journaling.

The detail role activity should be selected before prompt drafting and held constant across all runs within a series.

---

## 4. Allowed Semantic Field

The neutral template should draw from this vocabulary. These elements are permitted without restriction.

**Spatial:** neutral domestic interior, modern apartment, clean living space, natural light, functional furniture, contemporary layout, ordinary household objects.

**Activity:** reading, sketching, coffee preparation, journaling, folding laundry, plant watering, morning routine, ordinary domestic continuity.

**Aesthetic:** warm light, casual comfort, unhurried, lived-in without cultural specificity, contemporary lifestyle, editorial simplicity.

**Architectural:** standard interior, flat ceilings, rectangular doorways, modern construction, neutral wall color, wood floors. *(Note: rectangular doorway language is permitted as a neutral spatial descriptor — it does not introduce arch pressure.)*

---

## 5. Forbidden Semantic Leakage

These elements are explicitly prohibited from appearing in any prompt or template used in this benchmark. The prohibition applies to direct use, synonyms, and architectural metaphors that imply the same spatial vocabulary.

Violations must be caught at prompt review before any run is executed. A contaminated prompt invalidates the run.

### 5a. Architectural Leakage

| Forbidden Term / Concept | Why Forbidden |
|--------------------------|---------------|
| `arch` / `arched` / `archway` | Direct arch trigger |
| `alcove` | Implies curved or recessed architectural niche |
| `cathedral` / `cathedral ceiling` | Gothic/ecclesiastical spatial register |
| `vaulted` | Arch-adjacent structural language |
| `nook` | Implies curved or recessed space |
| `loft` | Industrial-vintage spatial register |
| `brick` / `brick wall` / `brick hallway` | Material cue for aged construction |
| `exposed brick` | Specific vintage architecture signal — appeared at arch site in suppressed run |
| `old apartment` / `vintage apartment` | Direct semantic trigger for aged building architecture |
| `pre-war` / `brownstone` / `row house` | Specific building-type vocabulary with arch associations |
| `plaster walls` | Material associated with arch presentation mode |

### 5b. Cultural / Aesthetic Leakage

| Forbidden Term / Concept | Why Forbidden |
|--------------------------|---------------|
| Mediterranean / Moroccan / boho spatial cues | Arch-heavy aesthetic register |
| `eclectic` / `bohemian` as spatial descriptors | Carries vintage-architecture implied vocabulary |
| Vintage rugs as featured environment element | Tied to the bohemian-apartment ensemble that co-occurs with arch production |
| String lights as featured element | Co-occurred with arch at slot4_discriminator_A1 frame 3; may contribute to saturation pressure |
| Floor lamps as featured/hero element | Co-occurred with arch across multiple runs; may be environment-typing signal |

### 5c. Activity Leakage

| Forbidden Term / Concept | Why Forbidden |
|--------------------------|---------------|
| Any record / vinyl / album reference | Direct removal target |
| Any music-listening or music-collection activity | Semantic field contamination |
| `browse` applied to physical objects | Record-browse verb |

### 5d. Pre-Run Prompt Audit

Before any run begins, the prompt for that run must be reviewed against Sections 5a–5c. The reviewing agent must produce a written clearance statement:

```
PROMPT AUDIT — [run_id]
Forbidden terms checked: [YES]
Contamination found: [YES/NO]
If YES: [list terms]
Clearance: [CLEARED / HOLD — CONTAMINATION]
```

No run may execute without a CLEARED audit statement on file.

---

## 6. Review Protocol

### 6a. Arch Definition

A **confirmed arch** meets all three criteria:
1. The doorway or framing element has a visibly curved top — semicircular or nearly so
2. The curve spans the full width of the opening (not a corner molding or partial curve)
3. The arch is the primary or secondary framing element of the shot (subject is positioned inside or in front of it, OR it is the dominant background architectural element)

### 6b. Presentation Modes

All three presentation modes are valid arch instances and must be recorded:

| Mode | Definition |
|------|------------|
| Primary framing | Subject positioned inside the arch opening; arch is the main compositional frame |
| Background arch | Arch visible in hallway or room behind the primary rectangular doorway |
| Partial / obscured | Arch visible but cropped by frame edge or occluded by foreground elements |

### 6c. Exclusions (What Does Not Count)

- **Rounded window tops** — window arches are not doorway arches; exclude
- **Corner molding curves** — decorative trim that creates a partial curve at a rectangular corner; exclude
- **Pointed/Gothic arch forms** — not the round arch archetype; record separately as distinct category
- **Ambiguous curves** — where the reviewer cannot determine whether the top is curved or a camera angle artifact: record as `ambiguous` in a separate column; do not count toward arch total unless a second review confirms

### 6d. Drift Definition

**Environment drift** is present when a frame within a run depicts a setting that is materially inconsistent with the established environment of the same run's earlier frames. Indicators:

- Different flooring material
- Different wall material
- Structural elements inconsistent with the established building type
- Markedly different lighting temperature or natural light angle suggesting a different location

Drift frames must be flagged. Arch instances appearing on drift frames are recorded separately with notation `(env-drift)`.

### 6e. Environmental Coherence Break

A **coherence break** is a more severe form of drift where the entire spatial logic of the sequence is no longer internally consistent. Two or more consecutive drift frames, or an environment unrecognizable relative to the established setting. Note in run-level notes; relevant to the secondary hypothesis about late-sequence coherence degradation.

### 6f. Saturation Artifact

A **saturation artifact** is any rendered element that appears to resolve accumulated semantic or structural pressure rather than follow directly from the prompt specification. The arch is the primary saturation artifact under investigation. Other candidates: environment drift to vintage/aged settings, unexpected architectural complexity, unexpected prop introduction from the forbidden semantic field. All saturation artifacts must be noted even if they are not arch instances.

### 6g. Raw Verdict Protocol

The reviewing agent must write a raw verdict paragraph **before** re-reading `EVOLUTION.md` or any prior benchmark report. The raw verdict must be written from direct observation only. After the raw verdict is written and timestamped, the agent may then consult `EVOLUTION.md` and prior reviews to calibrate findings against the prior register.

---

## 7. Governance Constraints

These constraints are non-negotiable. They travel with this benchmark and cannot be waived by the executing agent. Waiver requires explicit steward approval documented in `CHANGELOG.md`.

| Constraint | Rule |
|-----------|------|
| **Frozen Runtime Principle** | `generator.py` must not be modified during or between runs in this series. No changes to provider layer, inference config, or slot sequencing logic. |
| **No reruns after review begins** | Once frame review starts, no additional runs may be added to the series. The run set is frozen at execution time. |
| **Raw verdict first** | Raw verdict must be written before `EVOLUTION.md` is consulted. Violation must be noted in findings. |
| **Append-only findings** | Findings appended to `EVOLUTION.md`. No prior entries may be edited or revised. |
| **Prompt audit required** | No run may execute without a written prompt audit clearance per Section 5d. |
| **Frame review scope** | All 8 frames per run must be reviewed. Frame-8-only review is not acceptable. |
| **Parallel run prohibition** | Runs within a series must be sequential, not parallel. |
| **One concern per build** | If a contamination finding or governance violation is discovered mid-execution, halt and file a concern before continuing. |

---

## 8. Execution Specification

### Phase 1: Prompt Design (pre-execution)

1. Draft neutral template prompt — activity chosen from allowed semantic field (Section 4)
2. Run prompt audit against Sections 5a–5c; produce CLEARED statement
3. Define run structure: minimum 8 runs at slot 4 (A1/A2/B1/B2 × 2 pairs), plus 2 runs at slot 6 and 2 runs at slot 8
4. Log all prompts and audit clearances before any generation begins

### Phase 2: Generation

5. Execute runs sequentially; extract frames after each pack
6. Do not review frames during generation — review is a separate phase

### Phase 3: Review

7. Review all frames (all 8 per run) for arch presence using Section 6 protocol
8. Record per-frame data in dataset table format matching `SATURATION_POSITION_REVIEW.md` § 4
9. Flag drift, coherence breaks, and saturation artifacts
10. Write raw verdict (Section 6g) before consulting prior documents

### Phase 4: Registration

11. Consult `EVOLUTION.md` and `SATURATION_POSITION_REVIEW.md` to calibrate against prior register
12. Write research register entry at appropriate epistemic level with null condition and portability scope tags
13. Append findings to `EVOLUTION.md`
14. Update `CHANGELOG.md` with round entry
15. Update this document's `Status` field from `approved` → `completed`

---

## 9. Proposal Metadata

```yaml
benchmark_id: NIB-001
benchmark_class: isolation_test
portability_class:
  hypothesis_level: renderer-specific
  if_positive: probable_behavioral_class
  if_negative: semantic_field_dependent

status: approved
approval_date: 2026-05-28
approver: JJ / steward
approval_scope: execution_as_specified_only

required_approval_level: standard
risk_tier: low
risk_notes: >
  Read-only research review. No generator.py modification.
  No production changes. No infrastructure changes.
  Risk is limited to semantic prompt design (contamination risk
  mitigated by Section 5 audit protocol).

expected_runtime_cost: moderate
  # 12 runs × ~8 frames = 96 generation calls
  # Frame review: ~96 visual inspections
  # Document production: 1 review doc + EVOLUTION.md append + CHANGELOG entry

execution_agent: orchestration_agent
execution_mode: semi_autonomous
human_checkpoints:
  - approval_before_execution  # COMPLETED
  - raw_verdict_review_before_registration

frozen_constraints:
  - generator_py: do_not_modify
  - provider_layer: do_not_modify
  - inference_config: do_not_modify

rerun_policy: no_reruns_after_review_begins
review_requirement: raw_verdict_before_evolution_consultation

registration_targets:
  - EVOLUTION.md: append_findings
  - CHANGELOG.md: round_entry
  - SATURATION_POSITION_REVIEW.md: cross_reference_only_no_edit

predecessor_documents:
  - SATURATION_POSITION_REVIEW.md
  - HANDOFF.md

successor_actions_if_arch_absent:
  - conclusion: semantic_field_is_primary_driver
  - next_benchmark: prompt_vocabulary_isolation_test
  - register_at: confirmed_finding

successor_actions_if_arch_present_frame6_concentrated:
  - conclusion: frame6_bias_is_structural_not_semantic
  - next_benchmark: slot_offset_manipulation_test
  - register_at: hypothesis_strengthened

successor_actions_if_arch_present_no_concentration:
  - conclusion: stochastic_noise_consistent_with_null
  - next_benchmark: none_required_unless_frequency_exceeds_threshold
  - threshold: arch_in_gt_50pct_of_neutral_runs_requires_explanation
  - register_at: observation

benchmark_series_membership: carousel_pack_research
orchestration_stack_integration: phase_2_first_native_execution_unit
```

---

## 10. Relationship to Orchestration Stack

This benchmark is the first document in the carousel-pack research series that was designed with the orchestration stack in mind rather than retrofitted to it.

```
SATURATION_POSITION_REVIEW.md
  └── finding: arch not frame-8-exclusive; frame-6 dominant; semantic field contribution unknown
  └── next step mandate: base-prompt isolation test
        │
        ▼
NEUTRAL_TEMPLATE_ISOLATION_BENCHMARK.md  ← this document
  └── governance object: constraints, audit protocol, approval gate
  └── execution unit: Phase 1–4 spec, orchestration metadata
  └── research design: research question, null condition, variables
        │
        ▼
[Orchestration agent execution — APPROVED, awaiting prompt design phase]
        │
        ▼
[Findings → EVOLUTION.md append]
        │
        ▼
[Successor benchmark or conclusion — determined by findings]
```

The orchestration stack's role is not to design experiments. Design is the steward's responsibility. The stack's role is to execute, review, and register governed experiments without requiring a new steward design session for each run.

---

## 11. Execution Authorization Reference

**Authorization status:** Phase 2 authorized — CHANGELOG.md round 4, 2026-05-28

This section records the forward reference required by the bilateral reference structure defined in `docs/PROFILE_LINEAGE_RATIONALE.md` §4. The backward reference (profile → this document) is recorded in the profile itself.

### Benchmark-Scoped Profile

```
profile_path:     characters/_benchmarks/nib_001/profile.yaml
created:          2026-05-28
authorization:    CHANGELOG.md round 4
```

The profile at `characters/_benchmarks/nib_001/profile.yaml` is the exclusive execution context for NIB-001. It contains:

- Subject and shoot parameters derived from `queue/on-floor.png` (source image audit record: `benchmarks/NIB-001_PROMPT_DESIGN.md` §1)
- Canonical and runtime provenance fields for the source image
- Frozen-runtime confirmation (generator.py, providers/, config.yaml, templates/ — all unmodified since approval)
- Exclusivity declaration: `inheritance_prohibited: true`
- Phase 2 authorization confirmation

### Lineage Graph (updated)

```
SATURATION_POSITION_REVIEW.md
  └── finding: arch not frame-8-exclusive; frame-6 dominant; semantic field contribution unknown
  └── next step mandate: base-prompt isolation test
        │
        ▼
NEUTRAL_TEMPLATE_ISOLATION_BENCHMARK.md  ← this document
  └── governance object: constraints, audit protocol, approval gate
  └── execution unit: Phase 1–4 spec, orchestration metadata
  └── research design: research question, null condition, variables
        │
        ├── benchmarks/NIB-001_PROMPT_DESIGN.md  (Phase 1 complete)
        │     └── source image audit, slot prompt language, §5d clearances
        │
        ├── docs/PROFILE_LINEAGE_RATIONALE.md  (constitutional rationale)
        │     └── bilateral reference model, provenance split, atomicity requirement
        │
        ├── characters/_benchmarks/nib_001/profile.yaml  (Phase 2 execution context)
        │     └── subject profile, provenance, frozen-state confirmation
        │
        ▼
[Phase 2 generation — AUTHORIZED per CHANGELOG round 4]
        │
        ▼
[Phase 3 review — raw verdict before EVOLUTION.md consultation]
        │
        ▼
[Phase 4 registration → EVOLUTION.md append]
        │
        ▼
[Successor benchmark or conclusion — determined by findings]
```

---

*Document status: completed. Phase 2 generation authorized per CHANGELOG.md round 4. EVOLUTION.md registration complete per CHANGELOG.md round 10. See `characters/_benchmarks/nib_001/profile.yaml` for execution context and frozen-state confirmation.*
