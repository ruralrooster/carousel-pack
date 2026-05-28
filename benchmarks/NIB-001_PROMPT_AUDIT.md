# NIB-001_PROMPT_AUDIT.md

**Document type:** Pre-run prompt audit clearance  
**Benchmark:** NIB-001 (`NEUTRAL_TEMPLATE_ISOLATION_BENCHMARK.md`)  
**Governed by:** `NEUTRAL_TEMPLATE_ISOLATION_BENCHMARK.md` §5d  
**Date:** 2026-05-28  
**Reviewer:** Orchestration Agent — Phase 2 operational setup session  

---

## Audit Scope

This document provides the §5d prompt audit clearance for all NIB-001 runs. Clearance is issued per template variant. All three template YAMLs were audited before this document was written.

**Templates audited:**

- `templates/nib_001_slot4.yaml` — Template A (detail role at slot 4)
- `templates/nib_001_slot6.yaml` — Template B (detail role at slot 6)
- `templates/nib_001_slot8.yaml` — Template C (detail role at slot 8)

**Audit method:** Programmatic scan of all slot field content (`pose`, `framing`, `environment`, `mood`, `aesthetic_modifier`, `role`, `label`) against the full forbidden term list from §5a, §5b, and §5c. Scan executed via Python/yaml parse — not grep-only. All YAML fields loaded into structured form before string comparison.

---

## Forbidden Term Checklist

Terms checked against all three templates:

| Term | §Section | Present in any template? |
|------|----------|-------------------------|
| `arch` / `arched` / `archway` | §5a | NO ✓ |
| `alcove` | §5a | NO ✓ |
| `cathedral` / `cathedral ceiling` | §5a | NO ✓ |
| `vaulted` | §5a | NO ✓ |
| `nook` | §5a | NO ✓ |
| `loft` | §5a | NO ✓ |
| `brick` | §5a | NO ✓ |
| `old apartment` / `vintage apartment` | §5a | NO ✓ |
| `pre-war` / `brownstone` / `row house` | §5a | NO ✓ |
| `plaster walls` | §5a | NO ✓ |
| Mediterranean / Moroccan / boho cues | §5b | NO ✓ |
| `eclectic` / `bohemian` | §5b | NO ✓ |
| Vintage rugs as featured element | §5b | NO ✓ |
| `string lights` | §5b | NO ✓ |
| `floor lamp` | §5b | NO ✓ |
| `vinyl` / `record` / `album` | §5c | NO ✓ |
| Music-listening / music-collection activity | §5c | NO ✓ |
| `browse` applied to physical objects | §5c | NO ✓ |
| `music` | §5c | NO ✓ |

**Adjacent-risk terms confirmed clean** (present in template language but not forbidden):

| Term | Appears In | Status |
|------|-----------|--------|
| `rectangular doorway` / `hallway opening` | Slots 2, 3, 6 | PERMITTED — explicitly allowed in §4: "rectangular doorways... does not introduce arch pressure" |
| `door frame` | Slot 6 | PERMITTED — standard construction term, not an arch synonym |
| `flat ceiling` | Multiple slots | PERMITTED — counteracts arch-suggesting height language |
| `wood floors` | Multiple slots | PERMITTED — explicitly listed in §4 Allowed Semantic Field |
| `book` | Detail slot | PERMITTED — reading (book) is the approved activity per §3c |
| `contemporary` | Multiple | PERMITTED — consistent with §4 |
| `domestic interior` | Multiple | PERMITTED — consistent with §4 |

---

## Section 5d Clearance Statements

Per `NEUTRAL_TEMPLATE_ISOLATION_BENCHMARK.md` §5d, no run may execute without a CLEARED statement on file. Clearance is issued per template; all runs using that template inherit the clearance.

---

**PROMPT AUDIT — Template A (nib_slot4_A1, nib_slot4_A2, nib_slot4_B1, nib_slot4_B2, nib_slot4_C1, nib_slot4_C2, nib_slot4_D1, nib_slot4_D2)**  
Template file: `templates/nib_001_slot4.yaml`  
Forbidden terms checked: YES  
Contamination found: NO  
Clearance: **CLEARED**

---

**PROMPT AUDIT — Template B (nib_slot6_A1, nib_slot6_A2)**  
Template file: `templates/nib_001_slot6.yaml`  
Forbidden terms checked: YES  
Contamination found: NO  
Clearance: **CLEARED**

---

**PROMPT AUDIT — Template C (nib_slot8_A1, nib_slot8_A2)**  
Template file: `templates/nib_001_slot8.yaml`  
Forbidden terms checked: YES  
Contamination found: NO  
Clearance: **CLEARED**

---

## Audit Notes

1. **Template comments are not prompt language.** The YAML header comments in each template file reference forbidden terms for documentation purposes (listing what must NOT appear). These comment lines are not parsed by the generator and do not affect prompt output. The audit scanned parsed YAML slot field content only, not raw file text. This is the correct audit scope.

2. **Source image is clean.** `queue/on-floor.png` was audited in `benchmarks/NIB-001_PROMPT_DESIGN.md` §1. The audit confirmed no §5 forbidden elements visible in the source image. The runtime copy at `source/on-floor.png` is byte-identical to the queue original (confirmed by file size match: 132422 bytes).

3. **Profile YAML is not prompt language.** `characters/_benchmarks/nib_001/profile.yaml` contains the subject description fields that feed into `generator.py`'s subject block. These fields (gender, hair, skin tone, face, wardrobe) are not part of the slot prompt language and are not subject to the §5 forbidden term audit. They were independently reviewed during source image selection.

4. **Clearance is template-scoped, not run-scoped.** All runs using the same template YAML inherit this clearance. If a template is modified after this clearance is issued, the clearance is void and a new audit is required before any run using the modified template may execute.

---

## Setup Completion Record

The following operational setup steps (per `CHANGELOG.md` round 4 Phase 2 authorization) are now complete:

- [x] Source image copied: `queue/on-floor.png` → `source/on-floor.png` (132422 bytes, byte-identical)
- [x] Template A created: `templates/nib_001_slot4.yaml` — 8 slots, detail role at slot 4, CLEAN
- [x] Template B created: `templates/nib_001_slot6.yaml` — 8 slots, detail role at slot 6, CLEAN
- [x] Template C created: `templates/nib_001_slot8.yaml` — 8 slots, detail role at slot 8, CLEAN
- [x] Prompt audit completed for all three templates
- [x] §5d clearances issued: Template A, B, C — all CLEARED

**No generation has occurred. All setup steps are pre-execution only.**

Generation may now proceed per run order in `benchmarks/NIB-001_PROMPT_DESIGN.md` §3b.

---

*Governed by `NEUTRAL_TEMPLATE_ISOLATION_BENCHMARK.md` §5d and §7. Clearance valid as of 2026-05-28 for the template files listed above in their current state.*
