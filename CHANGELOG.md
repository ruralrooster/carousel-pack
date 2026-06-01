# Changelog
**Carousel Pack Builder — Project Repo**

All notable changes to this project are recorded here.  
Format: `[YYYY-MM-DD] <type>: <description>` — types are `init`, `add`, `update`, `fix`, `remove`, `approval`.

This log covers structural changes, governance actions, and benchmark lifecycle events.  
Research findings are recorded in `EVOLUTION.md`. This log records what changed and when.

---

## 2026-06-01 (round 19)

**[add]** `queue/` — governance work queue initialized (v0.1 structure).
**[add]** `queue/approved/PVI-ARCH-002.yaml` — first queue item, validated VALID.

**Queue structure:** `pending/ approved/ active/ blocked/ completed/ archived/`
Note: these are governance queue subdirectories coexisting with existing source image
files in `queue/` root. Image files and YAML queue items do not conflict.

**PVI-ARCH-002 item:**
- Successor to PVI-ARCH-001 (halted: source-primacy)
- Status: approved — ready for source image selection
- Same three-cluster isolation design (C0 null + C1/C2/C3)
- Blocked by: PVI-ARCH-001 (predecessor closed 2026-05-31)
- Prerequisite: neutral source image verified by C0 null run before Phase B

**Queue tooling deployed from Research Infrastructure:**
- `queue_create.sh`, `queue_list.sh`, `queue_validate.sh` — via deploy.sh --runners

---

## 2026-05-31 (round 18)

**[add]** `archives/pvi_arch_001/pvi_arch_001_C0_outputs_2026-05-31.zip` — C0 halt outputs archived.
**[add]** `benchmarks/PVI-ARCH-001_ARCHIVE_CONFIRMATION.md` — archive gate confirmation record.

**Archive:** Phase A C0 outputs preserved (4.7MB, 26 files, 16 frames across 2 runs).
Phase B not executed — halt gate fired after C0 2/2 arch result.

**Gate status:** `pvi_arch_001_archive_confirmed` gate now satisfied.
`relay_packet_generator.sh` will produce a VALID archive-agent → review-agent packet
for PVI-ARCH-001 with this confirmation on file.

---

## 2026-05-31 (round 17)

**[add]** `benchmarks/PVI-ARCH-001_C0_HALT_GATE_REVIEW.md` — Phase A C0 null frame review.
**[add]** `benchmarks/PVI-ARCH-001_HALT_DECISION.md` — formal halt closure document.
**[update]** `benchmarks/PROMPT_VOCABULARY_ISOLATION_ARCH_BENCHMARK.md` — status: `approved` → `invalidated — source-confounded`.

**Halt outcome:** PVI-ARCH-001 halted after Phase A (2 runs, 16 frames). Phase B not executed.

**C0 result:** Round-arch saturation archetype confirmed at frame 8 in both C0 runs
(neutral vocabulary, `record-browse.png` source). 2/2 → §8 Source-Primacy halt triggered.

**Why this halted:**
`record-browse.png` visually encodes all three vocabulary clusters simultaneously — records,
rug, string lights, plants, warm lamp. Stripping cluster vocabulary from the prompt did not
strip the semantic field from the model's input. The independent variable (prompt vocabulary)
was not the only arch activator. Vocabulary isolation requires a source image whose visual
content is itself semantically neutral.

**What is preserved:**
Research question, three-cluster taxonomy, template vocabulary definitions, decision rules,
scoring protocol, contamination controls, halt gate design — all carry to successor benchmark.

**Unregistered finding (observation-level, not yet in EVOLUTION.md):**
`record-browse.png` + neutral prompt vocabulary → arch 2/2 at frame 8. Consistent with
NIB-001 (neutral source + neutral vocab → 0/96 arch) but narrows mechanism: the semantic
field is encoded in the source image's visual content, not only in prompt vocabulary.

**Infrastructure note:** The halt gate performed its designed function — 6 runs prevented,
misleading isolation data avoided. Governance stack caught the invalidation condition at
the correct checkpoint.

**Successor benchmark (PVI-ARCH-002):** Same isolation design; neutral source image required.
Source must be verified via fresh C0 null run before Phase B execution authorized.

---

## 2026-05-29 (round 16)

**[add]** PVI-ARCH-001 Phase 2 complete — config overrides and run sheet.

**Config overrides** (project root):
- `config_pvi_arch_C0.yaml` — null reference; `variations_file` → C0 neutral template
- `config_pvi_arch_C1.yaml` — vinyl/music isolation; `variations_file` → C1 template
- `config_pvi_arch_C2.yaml` — bohemian aesthetics isolation; `variations_file` → C2 template
- `config_pvi_arch_C3.yaml` — vintage architecture isolation; `variations_file` → C3 template

Each config is a complete override of `config.yaml`. Only `variations_file` differs.
`config.yaml` remains frozen and unmodified.

**Run sheet** (`benchmarks/PVI-ARCH-001_RUN_SHEET.md`):
- 8 runs total (2 per condition) across two phases
- Phase A: C0 runs 1–2; C0 halt check required before Phase B
- Phase B: C1–C3 runs 3–8; no frame review mid-run
- Per-run commands with exact flags; post-run rename map; entry conditions for frame review
- Estimated cost: $3.84 complete / $0.96 if C0 halts

**PVI-ARCH-001 is now ready to execute.** All Phase 2 artifacts exist and pass audit.
Next action: run Phase A (C0-A1, C0-A2), apply halt check, proceed if stable.

---

## 2026-05-29 (round 15)

**[add]** PVI-ARCH-001 Phase 2 complete — four condition templates and prompt audit.

**Templates created** (`templates/`):
- `pvi_arch_001_C0_neutral_record_source.yaml` — null reference; neutral vocabulary on
  record-browse source; all three semantic clusters absent
- `pvi_arch_001_C1_vinyl_music.yaml` — vinyl/music cluster only; bohemian and vintage
  architecture vocabulary absent
- `pvi_arch_001_C2_bohemian_aesthetic.yaml` — bohemian spatial aesthetics cluster only;
  vinyl/music and vintage architecture vocabulary absent; warmth via named sources only
- `pvi_arch_001_C3_vintage_architecture.yaml` — vintage architecture/old-apartment
  cluster only; vinyl/music and bohemian absent; zero explicit arch vocabulary

**Audit document** (`benchmarks/PVI-ARCH-001_PROMPT_AUDIT.md`):
- Contamination audit: all four conditions PASS (automated regex search over non-comment
  content against §12 Appendix excluded-cluster word lists)
- Structural compatibility check: all four conditions PASS vs.
  `variations_env_candid_8.yaml` baseline (slot count, ids, labels, roles identical)
- One documented divergence: "prop cluster" → "spatial elements" in slot 1 framing
  field (intentional contamination-avoidance change; C4 comparator validity maintained)
- C3 arch-vocabulary-free confirmation: PASS (zero direct arch vocabulary in any slot)
- C2 warm-as-space-quality exclusion: PASS

**Filename amendment noted:** Templates use steward-specified `pvi_arch_001_*` naming
convention rather than `variations_pvi_arch_*` names in benchmark §10. Recorded in audit.

**Phase 3 execution authorized** per audit pass. Runtime freeze protocol (§9) applies.
C0 must run first. Halt condition: arch in C0 2/2 runs (Source-Primacy rule).

---

## 2026-05-29 (round 14)

**[approval]** `benchmarks/PROMPT_VOCABULARY_ISOLATION_ARCH_BENCHMARK.md` — PVI-ARCH-001
approved. Status: `draft` → `approved`. Phase 2 template creation authorized.

**Review cycle:** draft (round 12) → review feedback → revised (round 13) → final review
→ approved (round 14).

**Final approval finding:** All 4 required edits and 3 advisory items confirmed resolved.
One non-blocking correction applied in this commit: "(see Source-Primacy annotation below)"
corrected to "above." No blocking issues found in the revised document.

**Approval gate checklist:** All 10 items checked.

**Authorized next action:** Phase 2 — create four template files:
- `templates/variations_pvi_arch_null.yaml`
- `templates/variations_pvi_arch_c1_vinyl.yaml`
- `templates/variations_pvi_arch_c2_bohemian.yaml`
- `templates/variations_pvi_arch_c3_vintage_arch.yaml`

Each requires contamination audit per `PVI-ARCH-001_PROMPT_AUDIT.md` and structural
compatibility check against `variations_env_candid_8.yaml` before execution authorization.

---

## 2026-05-30 (round 13)

**[update]** `benchmarks/PROMPT_VOCABULARY_ISOLATION_ARCH_BENCHMARK.md` — revised per
approval review. 7 edits applied (4 required, 3 advisory). Document returning for final
steward approval.

**[add]** `benchmarks/PVI-ARCH-001_REVIEW_RESPONSE.md` — review response artifact.
Documents acceptance and resolution of all 7 review items.

**Edit summary:**
- Required 1: "characterful" assigned exclusively to C3. Removed from C2 §3 and §12.
  C2 vocabulary replaced with unambiguous bohemian-decorative terms (cozy gathered space,
  texture-rich interior, eclectic interior).
- Required 2: "warm gathered interior" / "warm eclectic interior" removed from C2 §12
  included vocabulary. Added to C2 excluded vocabulary block. Warmth in C2 templates
  must be expressed via named light sources only, not as space-quality descriptor.
- Required 3: §10 Phase 2 now requires `benchmarks/PVI-ARCH-001_PROMPT_AUDIT.md` as
  a gate artifact before any template is authorized for execution. Audit must confirm
  per-field, per-condition contamination check results. Phase 3 gated on audit existence.
- Required 4: Interaction Required rule updated — trigger no longer requires C0 to be
  fully absent; edge case clause added for C0 1/2 + all isolation negative scenario.
- Advisory A: "Unexpected C0 Arch" standalone heading removed from §8. Substance
  relocated as a frame-position annotation under Source-Primacy.
- Advisory B: C4 template compatibility check added to Phase 2. Non-vocabulary fields
  of C0–C3 templates must be confirmed to match `variations_env_candid_8.yaml`
  field-by-field. Incorporated into prompt audit artifact scope.
- Advisory C: Parenthetical added to Single-Cluster Sufficient trigger clarifying that
  1/2 arch in two different conditions fires Multiple Clusters, not Single-Cluster.

---

## 2026-05-29 (round 12)

**[add]** `benchmarks/PROMPT_VOCABULARY_ISOLATION_ARCH_BENCHMARK.md` — NIB-002 design document (draft).

**Benchmark ID:** PVI-ARCH-001
**Status:** draft (pending steward approval before execution)

**Pre-registered successor to NIB-001** per `EVOLUTION.md` §Successor Action (2026-05-29)
and `benchmarks/NIB-001_CALIBRATION_REPORT.md` §3.

**Research question:** Within the record-browse semantic field, which vocabulary cluster —
or interaction of clusters — is the primary activator of the round-arch saturation archetype?

**Design:**
- Prior constraint: NIB-001 confirmed finding (arch = semantically conditioned attractor;
  full neutral field suppresses activation across 96 frames) inherited as fixed constraint.
- 4 candidate semantic clusters: (1) vinyl/music vocabulary, (2) bohemian spatial
  aesthetics, (3) vintage architecture/old-apartment language, (4) interaction condition.
- Null condition (C0): neutral vocabulary on record-browse source — 2 new runs required
  to confirm vocabulary is required for arch activation even when source image carries
  visual semantic elements. Distinct from NIB-001 null (different source + template).
- Positive control (C4): archival record-browse candid baseline (~3/6 historical arch rate).
- Total new runs: 8 (C0–C3, 2 runs each). 64 new frames.
- All 8 frames scored per run (not frame 8 only); arch migration history motivates
  full-sequence scoring.

**Pre-registered decision rules:**
- Source-primacy outcome (C0 2/2 arch): halt, declare confounded, redesign.
- Single-cluster sufficient: register at observation-with-replication (renderer-specific);
  replicate and design suppression test.
- Multiple clusters sufficient: register each at observation-level; design minimum-vocabulary test.
- Interaction required (all isolation conditions negative): design pairwise combination test.
- Full suppression: run 2 fresh C4 runs to verify positive control availability.

**Contamination controls:**
- Explicit arch vocabulary forbidden in all condition templates.
- Per-condition cluster exclusion word lists defined in §9 and §12 Appendix.
- Runtime freeze required between all runs.
- Reviewer isolation required before EVOLUTION.md consultation.

---

## 2026-05-29 (round 11)

**[add]** `relay/` directory — relay packet fixture set for `relay_packet_validator.sh`.

```
relay/README.md
relay/fixtures/valid_archive_to_review_2026-05-29_01.yaml
relay/fixtures/invalid_example_2026-05-29_01.yaml
```

**Context:** These files were created alongside `relay_packet_validator.sh` as test
inputs and were present as untracked files. Moved to `relay/fixtures/` and formalized
as a deliberate fixture set rather than scratch files.

**Fixture coverage:**

- `valid_archive_to_review_2026-05-29_01.yaml` — VALID (exit 0); archive→review handoff
  representing actual NIB-001 state. Exercises all 10 validator check functions.
- `invalid_example_2026-05-29_01.yaml` — INVALID (exit 1); 5 deliberate violations
  across HANDOFF, CLASS5/AUTHORITY, V8/GOVERNANCE, HUMAN_GATE, and PROVENANCE classes.

Both fixtures confirmed against validator before commit:
`relay_packet_validator.sh v1.0.0` → VALID (0 violations) and INVALID (5 violations)
as expected.

**README:** `relay/README.md` documents structure, fixture inventory, violation table,
and usage commands.

---

## 2026-05-29 (round 10)

**[update]** `EVOLUTION.md` — NIB-001 benchmark results registered (append-only).
**[update]** `NEUTRAL_TEMPLATE_ISOLATION_BENCHMARK.md` — status: `approved` → `completed`.

```
benchmark_id:         NIB-001
event:                Phase 4 registration complete
date:                 2026-05-29
registration_source:  benchmarks/NIB-001_CALIBRATION_REPORT.md (round 9)
```

**Research question:** Can the round arch saturation archetype emerge in a neutral indoor
semantic field absent vinyl culture, music priors, bohemian apartment cues, and vintage
architecture language?

**Primary finding — confirmed finding (renderer-specific):**
Zero confirmed arch instances across 96 frames. The arch is a semantically conditioned
attractor state under this renderer — absent the record-browse semantic field, arch
activation was suppressed entirely across 12 runs with identical slot structure, frame
count, and continuation architecture. Per §9 pre-registered decision rule: arch absent →
`semantic_field_is_primary_driver` → `register_at: confirmed_finding`. Portability held
at (renderer-specific): one renderer, one source class, one neutral semantic domain,
one reviewer lineage.

**Secondary finding — observation-with-replication, cumulative (probable behavioral class):**
Slot semantic routing persisted across all 12 runs and 3 slot positions in the neutral
field. Replicates Outcome A with a new source image (on-floor.png) and new activity class
(reading). Register upgrade to confirmed finding flagged for dedicated review — routing
was a secondary, non-pre-specified outcome in NIB-001.

**New observation — routing/arch decoupling (observation-level, renderer-specific):**
NIB-001 observationally separated slot semantic routing from arch attractor activation.
Adjacent stabilization behaviors (warmth amplification, hallway depth repetition,
wood-surface reinforcement) persisted without arch. Consistent with general stabilization
dynamics operating alongside semantic-field-conditioned attractor states. Held at
observation-level — mechanism claim requires dedicated benchmark.

**Calibration rationale section** preserved in EVOLUTION.md append. Records why
confirmed-finding was applied per pre-specified rule, why portability was held at
renderer-specific, why decoupling was held at observation-level, and why routing was
not upgraded to confirmed finding. Portability restraint is intentional, not uncertainty.

**Successor action (§9 pre-registered):** Prompt vocabulary isolation test (arch context).
Second-source routing replication also required before routing portability expansion.
Saturation position review deprioritized relative to pre-registered successor.

---

## 2026-05-29 (round 9)

**[add]** `benchmarks/NIB-001_CALIBRATION_REPORT.md` — NIB-001 calibration output
preserved as permanent project artifact.

```
document:   benchmarks/NIB-001_CALIBRATION_REPORT.md
created:    2026-05-29
source:     carousel-pack repository stewardship session (2026-05-29)
basis:      EVOLUTION.md (3393 lines, full read) + NEUTRAL_TEMPLATE_ISOLATION_BENCHMARK.md
```

**Context:** The calibration was performed by the stewardship session after raw verdict
closure. Register assignments, portability scope, successor action, and calibration
rationale were produced as conversation output but had not been written to disk. This
document preserves that output so the lineage reads:

```
Raw Verdict → Calibration → EVOLUTION Registration
```

rather than:

```
Raw Verdict → (conversation) → EVOLUTION Registration
```

**Register assignments determined:**
- Primary (arch absence): **confirmed finding (renderer-specific)**
- Secondary (routing): **observation-with-replication, cumulative (probable behavioral class)**
- Routing/arch decoupling: **observation-level (renderer-specific)**

**Successor action (§9 pre-registered):** Prompt vocabulary isolation test (arch context).

---

## 2026-05-29 (round 8)

**[add]** `benchmarks/NIB-001_ARCHIVE_CONFIRMATION.md` — archive gate resolved.

```
document:     benchmarks/NIB-001_ARCHIVE_CONFIRMATION.md
created:      2026-05-29
archive_path: archives/nib_001/nib_001_outputs_2026-05-28.zip
archive_size: 26M
commit:       c7ffdd5
frame_count:  96
verified:     true
```

**Context:** `gate_pulse.sh` v1.0.0 correctly emitted `[ARCHIVE_REQUIRED]` on first run —
the ZIP existed and was committed (`c7ffdd5`) but no archive confirmation record existed.
This document is the confirmation record. Its presence resolves the `ARCHIVE_REQUIRED` gate.

**Gate state after this record:** `nib001_archive_confirmed` condition satisfied.
`ARCHIVE_REQUIRED` clears on next `gate_pulse.sh` run.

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

## 2026-05-28 (round 2)

**[add]** `NIB-001_PROMPT_DESIGN.md` created in `benchmarks/` — Phase 1 (Prompt Design) complete.

```
phase:            1 — Prompt Design
benchmark_id:     NIB-001
date:             2026-05-28
author:           Orchestration Agent
status:           phase_1_complete — awaiting steward review before Phase 2
```

**Phase 1 deliverables produced:**

- Source image audit: 11 queue images assessed; 9 disqualified for §5 violations; `queue/on-floor.png` selected
- Activity selected: reading (book) — §3c rationale documented
- Run structure defined: 12 runs total (8 at slot 4 / 4 pairs, 2 at slot 6 / 1 pair, 2 at slot 8 / 1 pair)
- Slot prompt language drafted for 3 template variants (Template A/B/C)
- Forbidden semantic leakage audit completed — slot spec code blocks confirmed CLEAN
- Section 5d clearance statements issued: CLEARED for Template A, B, and C

**No generation has occurred. No template YAML files have been created. No frozen files modified.**

**Required before Phase 2:**

- Steward review of `NIB-001_PROMPT_DESIGN.md`
- Pre-execution setup checklist (§8 of prompt design doc): create template YAMLs, configure source image, confirm frozen files unchanged

---

## 2026-05-28 (round 3)

**[add]** `docs/PROFILE_LINEAGE_RATIONALE.md` — governance rationale document, constitutional status.

```
document:   PROFILE_LINEAGE_RATIONALE.md
location:   docs/
created:    2026-05-28
status:     active — constitutional to the experimentation substrate
```

**Content captured:**

- Temporal stratification of containment layers (source-image / prompt-language / governance-process)
- Forbidden vocabulary as register-proxy — not the primary control mechanism
- Why NIB-001 requires a dedicated benchmark-scoped profile under `characters/_benchmarks/nib_001/`
- Bilateral reference requirement (benchmark spec ↔ profile, both directions)
- Canonical vs. runtime provenance split (`source_image_canonical` / `source_image_runtime`)
- Exclusivity rule — profile is scoped to NIB-001 only; inheritance prohibited without explicit re-authorization
- Atomic execution authorization structure — profile + bilateral refs + frozen-state confirmation + CHANGELOG entry must co-occur
- Why partial authorization states are invalid

**This document does not authorize Phase 2 execution.** Phase 2 authorization is round 4 and requires: dedicated profile YAML, bilateral references, frozen-state confirmation, and explicit authorization statement — all committed together.

---

## 2026-05-28 (round 4)

**[approval]** NIB-001 — Execution Authorization Boundary. Phase 2 generation authorized.

```
benchmark_id:              NIB-001
authorization_timestamp:   2026-05-28
authorization_round:       4
authorized_by:             Orchestration Agent — atomic Round 4 session
```

### Atomic Commit Contents

All of the following were created or updated in a single uninterrupted session per `docs/PROFILE_LINEAGE_RATIONALE.md` §7:

**1. Benchmark-scoped profile created:**

```
path:                    characters/_benchmarks/nib_001/profile.yaml
benchmark_scope:         NIB-001
benchmark_profile:       true
inheritance_prohibited:  true
reuse_prohibited_unless_explicitly_referenced: true
```

**2. Source image provenance:**

```
source_image_canonical:  queue/on-floor.png
source_image_runtime:    source/on-floor.png
```

Canonical path is immutable — records what was audit-reviewed and approved.
Runtime path records operational location for generation.

**3. Bilateral references confirmed:**

- Forward reference: `NEUTRAL_TEMPLATE_ISOLATION_BENCHMARK.md` §11 → `characters/_benchmarks/nib_001/profile.yaml`
- Backward reference: `characters/_benchmarks/nib_001/profile.yaml` → `NEUTRAL_TEMPLATE_ISOLATION_BENCHMARK.md`, `benchmarks/NIB-001_PROMPT_DESIGN.md`, `docs/PROFILE_LINEAGE_RATIONALE.md`

**4. Frozen-state confirmation** (file modification timestamps verified against approval date 2026-05-28):

```
generator.py:                    last modified 2026-05-22 — FROZEN ✓
providers/fal_flux_kontext.py:   last modified 2026-05-22 — FROZEN ✓
providers/base.py:               last modified 2026-05-22 — FROZEN ✓
providers/__init__.py:           last modified 2026-05-22 — FROZEN ✓
config.yaml:                     last modified 2026-05-27 — FROZEN ✓
templates/ (all files):          last modified on or before 2026-05-27 — FROZEN ✓
git log:                         only initial import commit touches frozen files ✓
```

**5. Benchmark spec updated:**

`NEUTRAL_TEMPLATE_ISOLATION_BENCHMARK.md` §11 added — execution authorization reference, updated lineage graph, forward reference to profile path.

### Authorization Conditions — All Met

- [x] Dedicated benchmark-scoped profile created at `characters/_benchmarks/nib_001/profile.yaml`
- [x] Bilateral references complete (forward + backward)
- [x] Canonical provenance field present: `queue/on-floor.png`
- [x] Runtime provenance field present: `source/on-floor.png`
- [x] Exclusivity declared: `inheritance_prohibited: true`
- [x] Frozen-state confirmed: all runtime files unmodified since approval
- [x] CHANGELOG round 4 entry written after all artifacts exist (constitutive, not descriptive)

### Phase 2 Authorization Statement

**Phase 2 generation for NIB-001 is hereby authorized.**

Execution may proceed once the following operational setup steps are completed (these are not governance steps and require no further steward authorization):

1. Copy `queue/on-floor.png` → `source/on-floor.png` (establishes runtime path)
2. Create template YAML files from `benchmarks/NIB-001_PROMPT_DESIGN.md` §5 (Templates A, B, C)
3. Configure generator to use `characters/_benchmarks/nib_001/profile.yaml` for NIB-001 runs
4. Execute runs sequentially per run labels in `benchmarks/NIB-001_PROMPT_DESIGN.md` §3b

**Constraints remaining active during Phase 2:**

- Frozen runtime: `generator.py`, `providers/`, `config.yaml`, `templates/` must not be modified
- No additional runs after frame review begins
- Raw verdict must be written before `EVOLUTION.md` is consulted (§6g)
- All 8 frames per run must be reviewed (not frame 8 only)
- Parallel run execution prohibited

**No generation has occurred as of this authorization. This entry is the execution boundary.**

---

## 2026-05-28 (round 5)

**[add]** NIB-001 Phase 2 operational setup complete. Generation may now proceed.

```
benchmark_id:   NIB-001
phase:          Phase 2 operational setup
date:           2026-05-28
author:         Orchestration Agent
```

**Setup actions completed:**

**1. Runtime source asset copied:**

```
source:      queue/on-floor.png   (canonical — audit-reviewed, immutable)
destination: source/on-floor.png  (runtime — generator consumption path)
file_size:   132422 bytes (byte-identical — confirmed)
```

**2. NIB-001 template YAMLs created (new files, no existing templates modified):**

```
templates/nib_001_slot4.yaml  — Template A, detail role at slot 4, 8 slots ✓
templates/nib_001_slot6.yaml  — Template B, detail role at slot 6, 8 slots ✓
templates/nib_001_slot8.yaml  — Template C, detail role at slot 8, 8 slots ✓
```

Prompt language sourced exclusively from `benchmarks/NIB-001_PROMPT_DESIGN.md` §5.
All required fields present per existing template schema (id, label, role, pose, framing, environment, mood, aesthetic_modifier).

**3. Forbidden semantic leakage audit — all templates CLEAN:**

Programmatic scan (Python/yaml parse) of all slot field content against §5a, §5b, §5c forbidden term list. No forbidden terms found in any template slot language.

**4. §5d Prompt audit clearance issued:**

- Template A (8 runs: nib_slot4_A1 through nib_slot4_D2): **CLEARED**
- Template B (2 runs: nib_slot6_A1, nib_slot6_A2): **CLEARED**
- Template C (2 runs: nib_slot8_A1, nib_slot8_A2): **CLEARED**

Full clearance record: `benchmarks/NIB-001_PROMPT_AUDIT.md`

**Frozen state — confirmed unchanged from Round 4:**

- `generator.py` — unmodified ✓
- `providers/` — unmodified ✓
- `config.yaml` — unmodified ✓
- Existing `templates/` files — unmodified ✓ (new NIB-001 files added only)

**No generation has occurred. This entry records setup only.**

**NIB-001 Phase 2 generation is ready to execute.** Run sequentially per `benchmarks/NIB-001_PROMPT_DESIGN.md` §3b.

---

## 2026-05-28 (round 6)

**[add]** `benchmarks/NIB-001_RUN_SHEET.md` — exact 12 generation commands in sequence order.

```
document:       NIB-001_RUN_SHEET.md
location:       benchmarks/
benchmark_id:   NIB-001
date:           2026-05-28
author:         Orchestration Agent
```

**Deliverables produced:**

**1. Per-template config override files created (new files, config.yaml unchanged):**

```
config_nib001_slot4.yaml  — Template A override (variations_file → nib_001_slot4.yaml)
config_nib001_slot6.yaml  — Template B override (variations_file → nib_001_slot6.yaml)
config_nib001_slot8.yaml  — Template C override (variations_file → nib_001_slot8.yaml)
```

All three are new files. `config.yaml` is frozen and was not modified.

**2. Run sheet created: `benchmarks/NIB-001_RUN_SHEET.md`**

Contents:
- 12 exact generation commands in sequence order (runs 1–12)
- Pre-execution checklist
- Operating instructions (4 rules: sequential only, no frame review during generation, halt on failure, no reruns after review begins)
- Post-run directory rename map: `on-floor_pack/` through `on-floor_pack_v12/` → NIB-001 run IDs
- Frame review entry condition checklist
- Full run summary table with flag notes, config, and expected output per run

**Run 1 flag note:** Does not use `--regenerate` (output directory does not yet exist). Runs 2–12 use `--regenerate`.

**All runs use `--no-move`** to prevent source image from being consumed between runs.

**Frozen state — confirmed unchanged from Round 5:**

- `generator.py` — unmodified ✓
- `providers/` — unmodified ✓
- `config.yaml` — unmodified ✓
- `templates/` (existing files) — unmodified ✓
- NIB-001 template YAMLs — unmodified since Round 5 creation ✓

**No generation has occurred. This entry records run sheet creation only.**

**NIB-001 Phase 2 generation is ready to execute per `benchmarks/NIB-001_RUN_SHEET.md`.**

---

## 2026-05-28 (round 7)

**[update]** NIB-001 Phase 2 generation complete. Review gate open.

```
benchmark_id:       NIB-001
event:              Phase 2 generation complete
date:               2026-05-28
author:             Orchestration Agent
total_runs:         12
total_frames:       96
frame_review:       NOT BEGUN
```

**Generation completed:**

- All 12 NIB-001 runs executed sequentially per `benchmarks/NIB-001_RUN_SHEET.md`
- 96 frames generated (12 runs × 8 frames per run)
- No run errors, no reruns
- Parallel execution: none (sequential only, per operating instructions)

**Source image status:**

- `source/on-floor.png` — present after generation (`--no-move` flag used on all runs)
- `queue/on-floor.png` — canonical copy unchanged

**Output directories:**

- Generator produced: `output/on-floor_pack/` through `output/on-floor_pack_v12/`
- Renamed per `benchmarks/NIB-001_RUN_SHEET.md` rename map
- Final directories: `output/nib_slot4_A1/` through `output/nib_slot8_A2/`

**Frozen runtime — confirmed unchanged during generation:**

- `generator.py` — unmodified ✓
- `providers/` — unmodified ✓
- `config.yaml` — unmodified ✓
- Pre-existing `templates/` files — unmodified ✓

**Frame review status:**

- No output directory opened for visual inspection
- No frame assessed for arch presence or any other feature
- `EVOLUTION.md` not consulted since generation began

**Generation record:** `benchmarks/NIB-001_GENERATION_RECORD.md` — complete run table, frame counts, operational notes, review gate checklist.

**Review gate: OPEN.**

All pre-review conditions are met. Frame review may begin per `NEUTRAL_TEMPLATE_ISOLATION_BENCHMARK.md` §6.

**Hard requirement active:** Raw verdict must be written from direct observation before `EVOLUTION.md` is consulted (§6g). This requirement is not waivable.

---

*This file was created 2026-05-28 to track project-level changes. Prior benchmark work is recorded in `EVOLUTION.md` and the individual benchmark documents under `benchmarks/`.*
