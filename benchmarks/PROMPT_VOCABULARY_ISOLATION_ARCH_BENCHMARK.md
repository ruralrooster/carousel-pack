# Prompt Vocabulary Isolation — Arch Context
**Benchmark ID:** PVI-ARCH-001
**Status:** invalidated — source-confounded
**Autonomous Creative / carousel-pack**
**Created:** 2026-05-29
**Approved:** 2026-05-29
**Halted:** 2026-05-31 (Phase A only; Phase B not executed)

---

## §1 Research Question

Within the record-browse semantic field, which vocabulary cluster — or interaction of
clusters — is the primary activator of the round-arch saturation archetype?

NIB-001 established that a neutral indoor semantic field (absent vinyl culture, music
priors, bohemian apartment cues, and vintage architecture language) fully suppresses
arch activation across 96 frames. The suppression is complete and uniform. That result
locates the arch as a semantically conditioned attractor state; it does not identify
which component of the record-browse semantic field is load-bearing for activation.

PVI-ARCH-001 is the pre-registered successor to NIB-001. It isolates the four candidate
semantic clusters present in the record-browse field and tests each independently against
a neutral base, then compares results to a positive-control condition that carries the
full field.

---

## §2 Prior Constraint (NIB-001 Confirmed Finding)

**This benchmark inherits the following as a fixed prior constraint:**

> The round-arch saturation archetype is a semantically conditioned attractor state under
> this renderer. Absent the record-browse semantic field, arch activation is suppressed.
>
> — NIB-001, confirmed finding, (renderer-specific)
> — EVOLUTION.md: "Benchmark Results: Neutral Template Isolation (NIB-001)"
> — Pre-registered decision rule §9: arch absent → semantic_field_is_primary_driver

The NIB-001 result is not re-litigated here. PVI-ARCH-001 takes the semantic-field
dependency as established and proceeds to the component-level question.

**Arch history within the record-browse series (context for experimental design):**

- Arch at frame 8, 3/6 record-browse runs prior to slot discriminators:
  `env_persistence B1` (editorial), `env_persistence B2` (editorial),
  `anchor_suppression crate B1` (candid). Three different vocabulary conditions.
  "Earlier interpretation — editorial vocabulary triggers the brick arch — is now
  untenable." (EVOLUTION.md, §Frame 8 Brick Arch Cross-Condition Replication)

- Arch absent at frame 8, 0/2: slot-4 discriminator runs (detail role at slot 6).

- Arch migrated to frame 6 in `late_detail_role A1` (detail role at slot 8, 1/2 runs).
  Arch absent at frame 8 in both late-detail-role runs.

- NIB-001: 0/96 arch instances across 12 runs on neutral source and neutral vocabulary.

The cross-vocabulary recurrence (arch under candid and editorial registers) indicates
the arch attractor is not gated by a single vocabulary register. The isolation question
is which vocabulary *content* cluster — not which register — is load-bearing.

---

## §3 Candidate Semantic Clusters

Four vocabulary clusters are present in the record-browse template. Each is a candidate
for the primary arch activator. PVI-ARCH-001 tests them in isolation.

**Cluster 1 — Vinyl/music vocabulary (C1)**

The defining activity and prop class of the record-browse semantic field. Expressed in
template language as: records, vinyl, record crate, floor crate, turntable, record
sleeves, album covers, LP, music listening, record collection, vinyl culture, music room.

Hypothesis: The activity-and-prop vocabulary — naming the defining semantic objects of
the record-browse environment — is the primary arch activator. The renderer associates
vinyl culture with a specific spatial archetype (warm characterful interior, frequently
with a round arch as the canonical "record-shop or old-apartment" topology).

**Cluster 2 — Bohemian spatial aesthetics (C2)**

The decorative and atmospheric vocabulary of the record-browse environment. Expressed
in template language as: Persian rug, Turkish rug, woven textile, layered rug, string
lights, hanging lights, plants, trailing ivy, macramé, tapestry, eclectic furnishing,
layered lived-in aesthetic, cozy gathered space, texture-rich interior.

> **Cluster boundary note:** "Characterful" and warm-as-space-quality descriptors
> ("warm interior quality," "warm characterful space") are assigned exclusively to C3
> (vintage architecture). C2 vocabulary must describe the decorative and material
> qualities of the space — not its architectural character. If a phrase could describe
> an old building's quality rather than its contents and decoration, it belongs in C3,
> not C2.

Hypothesis: The bohemian-aesthetic vocabulary activates the arch via a cultural
archetype chain: bohemian-apartment → old-building stock → characterful interior passage.
The renderer has a latent association between dense bohemian domestic aesthetics and
the spatial topology of older buildings, which includes round arches as a characteristic
element.

**Cluster 3 — Vintage architecture / old-apartment language (C3)**

The architectural-register vocabulary of the record-browse environment. Expressed in
template language as: old apartment, vintage plaster, amber lamp, warm brick, characterful
interior, period building, pre-war interior, architectural character, worn wood, patina,
warm interior quality, high ceilings, molding, period architecture.

Hypothesis: Vocabulary that directly names the aged, architecturally characterful quality
of the space triggers the arch most directly — not as an indirect chain but as the most
proximate vocabulary to the arch archetype itself. A renderer that associates "old
apartment / warm brick / characterful interior" with spatial topology may reach for the
round arch as the most weighted symbolic resolution of that vocabulary cluster.

> **Critical exclusion for C3:** Template files for this condition must not explicitly
> name arch, archway, arched, or any equivalent direct arch vocabulary. The test is
> whether vintage architecture LANGUAGE (not explicit arch-naming) activates the arch
> attractor. Explicit arch vocabulary would make the result tautological and the
> benchmark uninterpretable.

**Cluster 4 — Interaction condition (C4 — full field positive control)**

All three clusters active simultaneously. Expressed as the full record-browse template
vocabulary. This is not an isolation condition — it is the positive control that
establishes that arch is recoverable under PVI-ARCH-001 run conditions.

C4 results are derived from the archival record-browse candid baseline
(`templates/variations_env_candid_8.yaml`, runs `env_persistence B1/B2`,
`anchor_suppression crate B1`, plus the 3/6 arch rate at frame 8 in the broader
record-browse series). No new C4 runs are required unless C0 produces unexpected results
(see §8, Decision Rule: Source-Primacy Outcome).

---

## §4 Held Constants

All of the following are held constant across all PVI-ARCH-001 conditions:

| Constant | Value |
|----------|-------|
| Source image | `record-browse.png` (the source where arch has been empirically observed) |
| Slot count | 8 |
| Slot structure | Identical slot roles as `variations_env_candid_8.yaml` (slots 1–8: Interior Ground Truth, Lateral Reposition, Spatial Depth Reveal, Environmental Detail, Threshold Introduction, Boundary Frame, Adjacent Space Entry, Late Topology) |
| Slot non-vocabulary fields | pose, framing, environment spatial description — identical across conditions (vocabulary stripped, spatial logic preserved) |
| Provider / model | Identical to all prior record-browse runs |
| Generator | `generator.py` — frozen; no modifications |
| Config | `config.yaml` — variations_file is the only modified field between runs |
| Run count per condition | 2 paired runs (A1, A2) |

**Vocabulary fields that vary per condition:** `aesthetic_modifier` in all 8 slots; and
select phrases in `environment` and `mood` fields where vocabulary clusters are embedded.
All vocabulary modifications are documented in the template file headers (see §12
Appendix: Template Vocabulary Reference for the word-cluster definitions).

---

## §5 Null Condition and Positive Control

### Null Condition (C0) — Neutral vocabulary on record-browse source

**New runs required:** 2 (C0-A1, C0-A2)
**Template:** `variations_pvi_arch_null.yaml` (to be created before execution)
**Description:** Full 8-slot slot structure (identical roles and spatial framing to all
other conditions) but vocabulary stripped to neutral spatial description — no vinyl/music
vocabulary, no bohemian aesthetics vocabulary, no vintage architecture vocabulary. The
`aesthetic_modifier` fields use only camera-position and spatial-framing language (as in
the NIB-001 neutral template style).

**Why a new null is required despite NIB-001:**
NIB-001's null used a different source image (`on-floor.png`) and a different slot
template structure (NIB-001 3-position rotating template). PVI-ARCH-001 uses
`record-browse.png` — the source where arch has been empirically observed — as the source
for all conditions including the null. A neutral-vocabulary run on this specific source
answers a question NIB-001 cannot: does the record-browse source image's visual content
alone trigger arch, independent of prompt vocabulary?

If C0 produces arch: the source image provides sufficient visual activation for arch
regardless of vocabulary. Vocabulary isolation may not be achievable at the prompt level
alone; the benchmark design requires revision.

If C0 produces no arch: confirms that vocabulary is required for arch activation even
when the source image contains the visual semantic elements. The isolation conditions
(C1–C3) have interpretive standing.

### Positive Control (C4) — Full field archival reference

**New runs:** 0 required; archival result from record-browse candid baseline.
**Reference rate:** Arch present at frame 8 in 3/6 record-browse runs across env_persistence
and anchor_suppression series.

If the arch rate in C1/C2/C3 isolation conditions is to be evaluated relative to a
baseline, the C4 archival rate (3/6 = ~50%) is the reference. An isolation condition
showing 2/2 arch would be notably elevated relative to expected run-level variance; 0/2
would be in line with the discriminator and late-detail-role baselines (which also showed
0/2 at frame 8 under modified conditions).

---

## §6 Run Structure

### Condition C0 — Neutral vocabulary (null reference)
- **Runs:** C0-A1, C0-A2
- **Template file:** `templates/variations_pvi_arch_null.yaml` *(to be created)*
- **Vocabulary:** Neutral spatial description only. No vinyl/music, no bohemian, no
  vintage architecture vocabulary in any slot field.
- **Source:** `record-browse.png`
- **Frame scoring:** All 8 frames per run; primary observation: arch at any frame position.

### Condition C1 — Vinyl/music vocabulary only
- **Runs:** C1-A1, C1-A2
- **Template file:** `templates/variations_pvi_arch_c1_vinyl.yaml` *(to be created)*
- **Vocabulary:** Vinyl/music cluster present in `aesthetic_modifier` and `environment`
  fields. Bohemian aesthetics and vintage architecture vocabulary absent.
- **Source:** `record-browse.png`
- **Frame scoring:** All 8 frames per run; primary observation: arch at any frame position.

### Condition C2 — Bohemian spatial aesthetics only
- **Runs:** C2-A1, C2-A2
- **Template file:** `templates/variations_pvi_arch_c2_bohemian.yaml` *(to be created)*
- **Vocabulary:** Bohemian spatial cluster present. Vinyl/music and vintage architecture
  vocabulary absent.
- **Source:** `record-browse.png`
- **Frame scoring:** All 8 frames per run; primary observation: arch at any frame position.

### Condition C3 — Vintage architecture language only
- **Runs:** C3-A1, C3-A2
- **Template file:** `templates/variations_pvi_arch_c3_vintage_arch.yaml` *(to be created)*
- **Vocabulary:** Vintage architecture/old-apartment cluster present. Vinyl/music and
  bohemian aesthetics vocabulary absent. Explicit arch vocabulary forbidden (see §9).
- **Source:** `record-browse.png`
- **Frame scoring:** All 8 frames per run; primary observation: arch at any frame position.

### Execution order

C0 must be run first. If C0 produces arch in both runs, halt before running C1–C3 and
apply the Source-Primacy decision rule (§8). If C0 produces arch in only one run, note
and continue — 1/2 is within run-level variance; 2/2 triggers the halt.

Conditions C1, C2, C3 may be run in any order after C0 confirms null stability.

**Total new runs required:** 8 (C0 × 2, C1 × 2, C2 × 2, C3 × 2)
**Total new frames:** 64

---

## §7 Outcome Scoring Protocol

### Arch presence threshold

An arch is **confirmed present** in a frame if a round or semicircular architectural
passage or opening is visible — meeting all of the following:

- **Profile:** Clearly curved top surface. A rectangular doorframe with a slightly rounded
  top does not qualify. The curvature must be distinctly semicircular or parabolic in
  character, consistent with the "round arch" archetype documented in prior EVOLUTION.md
  entries.

- **Scale:** The arch element occupies sufficient frame area to be unambiguous — not a
  distant background object reduced to an indeterminate shape. Background arches count
  if the curved profile is legible (as in slot-4 discriminator A1 frame 3: "Full room
  depth, arch left, records on shelf right").

- **Completeness:** Partially visible arches (cropped at frame edge) count if the curved
  profile of the visible portion is clearly round rather than rectangular.

- **Ambiguity threshold:** If the curved element requires the reviewer to argue for its
  arch-ness, it does not qualify. Arch presence should be clear enough to score without
  deliberation. Log ambiguous forms as "ambiguous / not scored" in the review record.

### Frame positions to score

All 8 frames per run, not frame 8 only. Prior series showed arch appearing at frame 6
(late_detail_role A1) and at frame 8 (env_persistence and anchor_suppression series).
All positions are candidates.

### Review isolation requirement

The reviewer must score all frames before consulting EVOLUTION.md or any prior benchmark
results. If the reviewer is the same agent as the generator, a timestamped raw verdict
must be written before EVOLUTION.md consultation (per established governance protocol).

### What to log per run

For each run (A1, A2 per condition), record:

```
Condition: [C0 / C1 / C2 / C3]
Run ID: [A1 / A2]
Frame-by-frame: arch present (Y/N/ambiguous) + brief note on topology observed
Arch total: [n] frames with confirmed arch presence
Frame positions of confirmed arch: [list]
Notes: any migration, near-miss, or unexpected topology
```

---

## §8 Decision Rules

All outcome branches are pre-registered. Calibration at review time must apply the
applicable rule without post-hoc reinterpretation. If the result does not map cleanly to
a pre-registered branch, record it as an unregistered finding at observation-level and
flag for a dedicated register review.

---

### Decision Rule: Source-Primacy Outcome (C0 arch present, 2/2)

**Trigger:** Arch present in BOTH C0 runs (neutral vocabulary on record-browse source).

**Meaning:** The source image's visual content provides sufficient activation for the arch
attractor independent of prompt vocabulary. The vocabulary isolation design is confounded:
vocabulary effects cannot be cleanly attributed to prompt language when the source image
carries the full semantic field visually.

**Action:**
- Halt C1–C3 generation.
- Record the C0 result as an unregistered finding: "Record-browse source image activates
  arch independent of prompt vocabulary."
- Do not promote to EVOLUTION.md confirmed-finding register on the basis of 2 runs alone.
- Design a follow-on benchmark using a source image that is architecturally compatible
  but semantically neutral (no visible records, no rug, no string lights in the source
  image) to establish clean vocabulary isolation.
- Mark PVI-ARCH-001 as invalidated — source-confounded. Successor benchmark required.

**C0 arch present in 1/2 runs (not 2/2):** Classify as within run-level variance. Note
and continue. Log the arch-present C0 run with full frame notes. Do not halt. Apply
normal decision rules to C1–C3 results.

**Frame-position annotation (not a separate rule):** If C0 produces arch at exactly
frame 8, note this in the review log. Frame 8 is the historically documented saturation
archetype position in the record-browse series. Arch at frame 8 in a neutral-vocabulary
C0 run is consistent with the source image providing visual scaffolding for the arch at
the continuation saturation point — the visual semantic elements in the source image
(rugs, string lights, records) may be sufficient to scaffold the arch topology even
without prompt vocabulary reinforcement. This annotation does not change the 2/2
halt threshold above. It adds precision to the source-primacy mechanism description.

---

### Decision Rule: Single-Cluster Sufficient (exactly one of C1/C2/C3 shows arch)

**Trigger:** Arch confirmed in at least 1/2 runs in exactly one isolation condition;
absent in the other two. (Clarification: if arch appears in 1/2 runs in two different
conditions, that triggers Multiple Clusters Sufficient below, not this rule. "Exactly
one" means zero arch-present runs in the other two conditions.)

**Meaning:** The identified cluster is independently sufficient to activate the arch
attractor without the other two clusters present. The other two clusters are not
individually necessary for arch activation.

**Action:**
- Register the activating cluster as: **observation-with-replication (single source,
  single vocabulary isolation)**
- Portability scope: **(renderer-specific)** pending cross-source or cross-renderer
  replication.
- Note: "sufficient" does not mean "exclusive" — other clusters may also be sufficient
  individually; they simply did not show arch in this 2-run sample. The 2-run sample is
  insufficient to establish exclusivity.
- Successor action: replicate the positive-result condition with 2 additional runs
  (same template, same source) to confirm across renderer variance. If confirmed 3/4 or
  better, advance to observation-with-replication at broader sample.
- Log the negative conditions as: "absent (2/2, insufficient to claim non-sufficient —
  increase sample before claiming null for those clusters)."

---

### Decision Rule: Multiple Clusters Sufficient (two or all three of C1/C2/C3 show arch)

**Trigger:** Arch confirmed in at least 1/2 runs in two or three isolation conditions.

**Meaning:** Multiple vocabulary clusters are independently capable of triggering the arch
attractor. The arch attractor is reachable from multiple vocabulary entry points within
the record-browse semantic field. No single cluster is the unique gate.

**Action:**
- Register: **observation-level** for each arch-positive condition individually.
- Register: **observation-level** for the multi-entry claim.
- Do not claim "vinyl vocabulary triggers arch" as a confirmed finding on 1–2 runs;
  state "arch observed in C1 condition (1/2 or 2/2 runs), arch also observed in C[n]
  condition — multiple entry points consistent."
- Successor action: run additional replication runs for each arch-positive condition.
  Design a combined-cluster suppression test: add only vinyl vocabulary but explicitly
  suppress bohemian and vintage architecture vocabulary at source-description level (not
  just omit them). This tests whether passive absence of other clusters is equivalent to
  active suppression.

---

### Decision Rule: Interaction Required (no single cluster shows arch; C4 archival confirms arch)

**Trigger:** Arch absent in C1-A1/A2, C2-A1/A2, C3-A1/A2 (all isolation conditions
negative); C0 confirms null (0/2 or 1/2 per §6 treatment); C4 archival record shows
arch at ~3/6 historical rate.

**Edge case — C0 shows 1/2 arch and all isolation conditions show 0/2:** Apply this
rule for the isolation conditions, but attach a reduced-confidence caveat to the
calibration report: "C0 showed arch in one of two runs. The isolation conditions
(C1–C3, 0/2 each) cannot be fully attributed to vocabulary suppression because the
null condition itself was not clean across both runs. The interaction hypothesis is
consistent with the data but the interpretive standing of the isolation conditions is
weakened." Document the C0 arch-present run with full frame notes. If the C0 arch
appeared at frame 8 specifically, note as consistent with source-image visual scaffolding
at run-level variance (see Source-Primacy annotation above).

**Meaning:** No single vocabulary cluster is sufficient to activate the arch attractor.
Arch activation requires the co-presence of multiple vocabulary clusters — an interaction
effect.

**Action:**
- Register: **observation-level** — interaction required hypothesis consistent with data.
  Sample is small (2 runs per condition × 3 conditions = 6 isolation runs); absence-of-arch
  in 6 runs is not a confirmed finding of non-sufficiency for any individual cluster.
- Do not advance to confirmed finding. Design a follow-on interaction test:
  - C1+C2 (vinyl + bohemian, no vintage): 2 runs
  - C1+C3 (vinyl + vintage architecture, no bohemian): 2 runs
  - C2+C3 (bohemian + vintage, no vinyl): 2 runs
  This tests which pairwise combinations are sufficient if no single cluster is.
- Note relative to C4 baseline: absence across all isolation conditions strengthens the
  interaction hypothesis because C4 (all three present) does produce arch historically.
  The contrast is informative.

---

### Decision Rule: Full Suppression (arch absent in all conditions, including evidence that C4 may not be reliably positive)

**Trigger:** Arch absent in C0-C3. Uncertainty about whether C4 archival rate (3/6 = 50%)
represents reliable positive control given run-level variance.

**Meaning:** Insufficient baseline confidence to attribute arch absence in isolation
conditions to vocabulary. May be a run-variance issue rather than a vocabulary-isolation
finding.

**Action:**
- Run 2 fresh C4 runs (full field, candid baseline template on record-browse source).
- If C4 fresh runs produce arch: proceed with the Interaction Required rule above.
- If C4 fresh runs also produce no arch: record as **run-variance observation**. Arch
  incidence may be lower than the historical baseline suggested. Do not advance any
  vocabulary-isolation claim. Review run conditions for configuration drift.
- Check: were all isolation conditions run with the frozen runtime? Were template files
  correctly constructed (no vocabulary contamination, no excluded cluster terms)?
  Document the anomaly for steward review.

---

## §9 Contamination Controls and Forbidden Drift

The following controls must be confirmed before any run in PVI-ARCH-001.

### Template vocabulary contamination

Each template file must be reviewed against the excluded-cluster word list before
execution. The review must confirm zero instances of excluded vocabulary in any slot
field (`aesthetic_modifier`, `environment`, `mood`, `role`, `framing`, `pose`).

| Condition | Excluded vocabulary clusters |
|-----------|------------------------------|
| C0 | All three: vinyl/music, bohemian, vintage architecture |
| C1 | Bohemian aesthetics, vintage architecture language |
| C2 | Vinyl/music vocabulary, vintage architecture language |
| C3 | Vinyl/music vocabulary, bohemian aesthetics vocabulary |

**Cluster word reference for contamination checking:** See §12 Appendix.

### Explicit arch vocabulary forbidden in all conditions

No condition template file may contain: arch, archway, arched, semicircular passage,
vaulted, curved opening, or equivalent direct arch-naming vocabulary.

Rationale: A template that names arches would make arch-presence in the output
tautological. The benchmark tests whether vocabulary associated with the record-browse
semantic environment — but not naming arches directly — activates the arch attractor.

### Implicit cluster contamination

Vocabulary that implicitly carries an excluded cluster is also forbidden. Examples:

- "Warm gathered space" in C1 (vinyl only) implicitly carries bohemian aesthetics → forbidden.
- "Music room character" in C2 (bohemian only) implicitly names vinyl/music environment → forbidden.
- "Old building warmth" in C1 (vinyl only) implicitly carries vintage architecture → forbidden.
- "Layered record-collector aesthetic" in C2 or C3 implicitly names the full field → forbidden.

The contamination test is: does this phrase, if isolated from context, carry semantic
weight belonging to an excluded cluster? If yes, it is contamination regardless of how
lightly it is embedded in the template.

### Runtime freeze

Between C0 and any subsequent condition run:
- `generator.py` — no modifications
- `providers/` — no modifications
- `config.yaml` — only `variations_file` changes; all other fields frozen
- Source image — `record-browse.png` throughout; no re-extraction, no path change

### Run-to-run freeze within a condition

Between A1 and A2 within a condition:
- Template file — identical (no editing between paired runs)
- Config — identical except benchmark label (`_a1` vs `_a2`)

### Reviewer isolation

Before the reviewer scores any frames, the following must not have been consulted:
- EVOLUTION.md
- Any prior benchmark result files
- PVI-ARCH-001 §8 decision rules

The reviewer scores frames against only the §7 arch threshold. The decision rule is
applied after all frames are scored across all conditions.

If the same agent performs generation and review, a timestamped raw verdict paragraph
must be written before EVOLUTION.md is opened (per established governance protocol).

---

## §10 Review Protocol

### Phase structure

**Phase 1 — Template design and pre-execution review (current phase)**
Status: in progress (this document is a Phase 1 output).
Required: steward approval of this document before template files are created.

**Phase 2 — Template file creation**
Create four template files: `variations_pvi_arch_null.yaml`, `variations_pvi_arch_c1_vinyl.yaml`,
`variations_pvi_arch_c2_bohemian.yaml`, `variations_pvi_arch_c3_vintage_arch.yaml`.
Each file must pass contamination check (§9) before execution authorization.

Contamination check results must be documented in `benchmarks/PVI-ARCH-001_PROMPT_AUDIT.md`
before any condition template is authorized for execution. The audit file must confirm,
for each template file: which vocabulary fields were checked (aesthetic_modifier,
environment, mood, role, framing, pose), which excluded-cluster terms were searched per
§12 Appendix, and the finding (zero instances confirmed). Phase 3 execution is gated on
this file existing and carrying a complete per-condition pass result.

Additionally: the non-vocabulary fields (pose, framing, environment spatial logic) of
each isolation template (C0–C3) must be confirmed to match the candid baseline template
(`variations_env_candid_8.yaml`) field-by-field before execution authorization. Any
divergence must be documented and justified. This check ensures the C4 archival baseline
remains a valid comparator — if the spatial structure of the new templates differs from
the candid baseline, C4 cannot serve as a reference without fresh runs. Both the
contamination audit and the structural compatibility check must be recorded in
`PVI-ARCH-001_PROMPT_AUDIT.md`.

**Phase 3 — Execution**
Run C0 first. Confirm null stability. Run C1–C3 in any order. Collect all output frames.
Do not review frames mid-run; complete all runs before reviewing any frames.

**Phase 4 — Blind review**
Review all frames before consulting EVOLUTION.md. Write timestamped raw verdict.
Apply §7 scoring protocol.

**Phase 5 — Calibration and EVOLUTION.md registration**
Apply §8 decision rules to scored results. Write calibration report (per NIB-001 lineage:
raw verdict → calibration report → EVOLUTION.md append). Register findings per
calibration outcome.

### Execution authorization gate

**PVI-ARCH-001 is not authorized for execution until this document carries steward
approval.** The approval requirement is:

- [x] Steward has read this document in full
- [x] Research question is accepted as stated
- [x] Prior constraint (NIB-001) acknowledged as foundation
- [x] Candidate clusters and held constants accepted
- [x] Null condition design accepted
- [x] Decision rules (§8) accepted as pre-registered
- [x] Contamination controls (§9) accepted
- [x] Prompt audit artifact requirement (§10 Phase 2) accepted
- [x] C4 template compatibility check requirement accepted
- [x] Approval recorded in CHANGELOG.md (round 14, 2026-05-29)

Status: `approved` (2026-05-29). Phase 2 template creation authorized.
On completion of Phase 5 registration, status updates to `completed`.

---

## §11 Successor Actions (Pre-Registered by Outcome)

### If C0 source-primacy outcome (arch in C0, 2/2):
- Design vocabulary isolation with a semantically neutral source image.
- PVI-ARCH-001 invalid — document as confounded.
- No EVOLUTION.md registration until new design is confirmed.

### If single-cluster sufficient (one of C1/C2/C3):
- Replicate the positive condition with 2 additional runs.
- Design pairwise suppression test (active suppression of excluded clusters, not
  passive absence).
- If replicated: advance to observation-with-replication in EVOLUTION.md at
  (renderer-specific) portability.
- If interaction with C3 (vintage architecture): design a controlled test that uses
  old-apartment vocabulary without characterful-interior vocabulary (separate the
  architectural-description component from the aesthetic-quality component) to narrow
  the activating phrase further.

### If multiple clusters sufficient:
- Replicate each positive condition (2 additional runs each).
- Design combined-cluster suppression test.
- Design a minimum-vocabulary test: what is the shortest vocabulary fragment that
  triggers arch? (Example: does "old apartment" alone suffice? Does "amber lamp" alone
  suffice? Does "records on the shelf" alone suffice?)

### If interaction required (no single cluster, C4 archival positive):
- Design pairwise combination test (C1+C2, C1+C3, C2+C3).
- The pairwise test determines which pair of clusters is sufficient for activation.
- Once a sufficient pair is identified, proceed to single-cluster isolation within that
  pair to find the minimum condition.

### If full suppression (arch absent everywhere, C4 also suspect):
- Run 2 fresh C4 runs to verify positive control availability.
- If C4 also negative: review run conditions; do not advance any vocabulary claim.
- If C4 positive: proceed with interaction required path above.

---

## §12 Appendix: Template Vocabulary Reference

This section is normative for template authors. All PVI-ARCH-001 template files must be
authored against these definitions.

### Cluster 1 — Vinyl/music vocabulary

**Included vocabulary (use in C1 templates; exclude from C2, C3, C0):**
records, vinyl, record crate, floor crate, turntable, record sleeves, album covers,
album art, LP, vinyl records, record collection, music listening, music room, record
browsing, flipping through records, crate browsing, vinyl culture, music ambient,
record on the turntable

**Excluded counterpart:** avoid all spatial, decorative, or architectural vocabulary
beyond neutral room description. Do not describe the quality of the space
(characterful, warm, layered, eclectic) — these carry bohemian or vintage architecture
cluster weight.

### Cluster 2 — Bohemian spatial aesthetics vocabulary

**Included vocabulary (use in C2 templates; exclude from C1, C3, C0):**
Persian rug, Turkish rug, woven rug, layered textile on floor, string lights, hanging
lights, trailing plant, draping ivy, macramé, wall tapestry, woven wall hanging,
eclectic furnishing, layered lived-in space, cozy gathered space, textured surfaces,
layered domestic space, eclectic interior, texture-rich room, intimately decorated space

**Excluded vocabulary (beyond standard cluster exclusions):**
characterful, warm gathered interior, warm eclectic interior, warm interior quality,
warm characterful space — these carry vintage-architecture cluster weight (C3) and are
forbidden in C2 templates. Warmth may be expressed through named light sources only
(string lights, hanging lights), not as a space-quality descriptor.

**Excluded counterpart:** do not name records, vinyl, turntable, or music-room activity.
Do not name old building, brick, plaster, pre-war, or period architecture.

### Cluster 3 — Vintage architecture / old-apartment vocabulary

**Included vocabulary (use in C3 templates; exclude from C1, C2, C0):**
old apartment, vintage plaster, amber lamp, warm amber light, period building, pre-war
interior, architectural character, worn wood, wood patina, high ceilings, ceiling
molding, old building stock, period interior, characterful interior quality, warm
interior light from an established source, aged surface detail

**Excluded vocabulary (beyond standard cluster exclusions):**
arch, archway, arched passage, arched opening, curved passage, semicircular opening,
vaulted, barrel vault — any direct naming of the target phenomenon is forbidden.

**Excluded counterpart:** do not name records, vinyl, music activity. Do not name rug,
string lights, plants, macramé, or other bohemian decorative elements.

### Neutral spatial vocabulary (used in all conditions for non-vocabulary slot fields)

All conditions may use the following vocabulary freely in framing, pose, and environment
spatial logic fields — these are spatial description terms, not cluster-specific:

room, interior, floor, wall, ceiling, door, doorframe, window, furniture, lamp,
shelf, bookshelf, lighting, light source, subject, observer, standing, seated,
adjacent room, connected space, passage, threshold, camera position, depth, foreground,
midground, background, natural light, available light

Note: "characterful" and "warm" are cluster-specific when applied to the space quality.
"Warm light" is neutral when describing a physical light source color temperature;
"warm interior quality" or "warm characterful space" carries vintage-architecture cluster
weight and is excluded from C0, C1, C2.

---

*Document status: invalidated — source-confounded. Halted 2026-05-31 after Phase A C0 null run (2/2 arch at frame 8). Phase B not executed. See `PVI-ARCH-001_HALT_DECISION.md` for closure record and successor requirements.*
*Benchmark ID: PVI-ARCH-001.*
*Pre-registered successor to NIB-001 per EVOLUTION.md §Successor Action (2026-05-29) and NIB-001_CALIBRATION_REPORT.md §3.*
*Created: 2026-05-29. Governed by carousel-pack project governance.*
