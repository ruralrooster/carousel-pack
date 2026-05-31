# PVI-ARCH-001 Review Response
**Benchmark ID:** PVI-ARCH-001
**Document:** `benchmarks/PROMPT_VOCABULARY_ISOLATION_ARCH_BENCHMARK.md`
**Autonomous Creative / carousel-pack**
**Review date:** 2026-05-30

---

## Review Outcome

Review verdict received: **Hold — approve with required edits**

All 4 required edits and all 3 advisory items accepted and applied.
Document revised. Returning for final approval.

---

## Required Edits — Disposition

### Required Edit 1: Resolve "characterful" overlap between C2 and C3 vocabularies

**Finding:** "characterful apartment" appeared in C2's cluster definition (§3) and
"characterful interior" appeared in C3's definition and §12 vocabulary. The word
"characterful" applied to a domestic space was cluster-ambiguous — a template author
could place it in either condition without knowing they were contaminating the other.

**Accepted.** Resolved by:
- Removing "characterful apartment" from C2's §3 definition. Replaced with "cozy
  gathered space" and "texture-rich interior."
- Adding a cluster boundary note to §3 C2: "characterful" and warm-as-space-quality
  descriptors are assigned exclusively to C3. If a phrase could describe an old
  building's quality rather than its decoration, it belongs in C3.
- Adding an explicit excluded vocabulary block to §12 C2: "characterful, warm gathered
  interior, warm eclectic interior, warm interior quality, warm characterful space" are
  listed as forbidden in C2 templates.

"Characterful" now appears only in C3's vocabulary definitions.

---

### Required Edit 2: Contradiction — "warm gathered interior" in C2 vocabulary vs. neutral vocabulary note

**Finding:** C2's §12 vocabulary list included "warm gathered interior" and "warm
eclectic interior." The §12 neutral vocabulary note stated these carry vintage-architecture
cluster weight and are excluded from C0, C1, and C2. Direct contradiction.

**Accepted.** Resolved by:
- Removing "warm gathered interior" and "warm eclectic interior" from the C2 §12
  included vocabulary list.
- Removing "hanging warm lights" from C2 vocabulary (replaced with "hanging lights" —
  warmth expressed through the named light source, not a space-quality descriptor).
- Adding "cozy gathered space," "eclectic interior," "texture-rich room," and "intimately
  decorated space" as C2 replacements that describe decorative quality without
  carrying vintage-architecture semantic weight.
- Documenting the warmth rule explicitly in C2's excluded vocabulary block: "warmth may
  be expressed through named light sources only (string lights, hanging lights), not as
  a space-quality descriptor."

---

### Required Edit 3: Phase 2 has no prompt audit artifact requirement

**Finding:** §10 Phase 2 required a contamination check but produced no file artifact.
Without a `PVI-ARCH-001_PROMPT_AUDIT.md`, the contamination review was uncheckable
at Phase 5 calibration time. No record of what was checked, by whom, with what result.

**Accepted.** Resolved by:
- Adding an explicit requirement in §10 Phase 2: contamination check results must be
  documented in `benchmarks/PVI-ARCH-001_PROMPT_AUDIT.md` before any template is
  authorized for execution.
- Specifying the audit file's required content: which vocabulary fields were checked
  per template, which excluded-cluster terms were searched, finding (zero instances).
- Making Phase 3 execution explicitly gated on the audit file existing with a complete
  per-condition pass result.
- Adding the prompt audit artifact requirement and C4 compatibility check to the §10
  approval gate checklist (2 new checklist items).

---

### Required Edit 4: Decision rule gap — C0 shows 1/2 arch AND all isolation conditions negative

**Finding:** If C0 produces 1/2 arch (treated as within-variance; continue) and then all
isolation conditions show 0/2, no pre-registered rule covered the combination cleanly.
The Interaction Required rule specified "arch absent in C0-A1/A2" as part of its trigger
— but C0 showing 1/2 doesn't satisfy that literal trigger. The edge case was unaddressed.

**Accepted.** Resolved by:
- Updating the Interaction Required trigger to: "C1, C2, C3 all isolation conditions
  negative; C0 confirms null (0/2 or 1/2 per §6 treatment); C4 archival confirms arch."
- Adding an edge case paragraph under the Interaction Required rule: "if C0 shows 1/2
  and all isolation conditions show 0/2, apply this rule but attach a reduced-confidence
  caveat to the calibration report" — with specific language for the caveat and
  documentation requirements.

---

## Advisory Items — Disposition

### Advisory A: "Unexpected C0 Arch" was a standalone §8 heading, not a true decision rule

**Finding:** The section had a heading in §8 alongside the decision rules but had no
action — it was an observational annotation to Source-Primacy. Its placement made it
look like a sixth decision branch.

**Accepted.** Resolved by:
- Removing the standalone "Decision Rule: Unexpected C0 Arch" heading and its full text.
- Relocating the substance as a "Frame-position annotation (not a separate rule)" block
  placed directly under the Source-Primacy C0 1/2 treatment, where it now correctly
  reads as an annotation rather than a decision branch.

---

### Advisory B: Phase 2 gate missing explicit C4 template compatibility check

**Finding:** §4 stated that non-vocabulary fields are held constant across conditions,
but no Phase 2 requirement confirmed this. If the isolation template authors inadvertently
modified spatial logic fields while stripping vocabulary, the C4 archival baseline would
no longer be a valid comparator — and no check would catch this before execution.

**Accepted.** Resolved by:
- Adding to §10 Phase 2: "the non-vocabulary fields (pose, framing, environment spatial
  logic) of each isolation template (C0–C3) must be confirmed to match the candid
  baseline template (`variations_env_candid_8.yaml`) field-by-field before execution
  authorization. Any divergence must be documented and justified."
- Noting the consequence: if divergence is found and not resolved, C4 cannot serve as
  a reference without fresh runs.
- Incorporating this check into `PVI-ARCH-001_PROMPT_AUDIT.md` as a required section
  alongside the contamination audit.

---

### Advisory C: Single-cluster vs. multiple-cluster edge case was implicit

**Finding:** If C1 shows 1/2 arch and C2 shows 1/2 arch, Multiple Clusters Sufficient
fires — but this was not stated explicitly. A reviewer could read Single-Cluster's
"exactly one" trigger and believe it applied when only one condition reached 1/2, even
if two different conditions each had 1/2.

**Accepted.** Resolved by:
- Adding a parenthetical clarification to the Single-Cluster Sufficient trigger:
  "Clarification: if arch appears in 1/2 runs in two different conditions, that triggers
  Multiple Clusters Sufficient below, not this rule. 'Exactly one' means zero arch-present
  runs in the other two conditions."

---

## Revised Document Summary

Seven edits applied. In all seven cases:
- Interpretation space narrows
- The underlying experiment is unchanged

C2 vocabulary is now unambiguously distinct from C3. The Phase 2 gate is now backed
by a required artifact. All decision rules cover their edge cases explicitly. The §8
structure is cleaner — five decision rules, no annotation masquerading as a rule.

**Document status:** draft — returning for steward final approval.

---

*Review response created 2026-05-30.*
*Governing benchmark: `benchmarks/PROMPT_VOCABULARY_ISOLATION_ARCH_BENCHMARK.md`.*
*Benchmark ID: PVI-ARCH-001.*
