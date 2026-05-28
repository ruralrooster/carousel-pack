# NIB-001_PROMPT_DESIGN.md

**Document type:** Phase 1 deliverable — Prompt Design  
**Benchmark:** NIB-001 (`NEUTRAL_TEMPLATE_ISOLATION_BENCHMARK.md`)  
**Phase:** 1 of 4 — Prompt Design (pre-execution)  
**Status:** `phase_1_complete — awaiting steward review before Phase 2`  
**Date:** 2026-05-28  
**Author:** Orchestration Agent  
**Governed by:** `NEUTRAL_TEMPLATE_ISOLATION_BENCHMARK.md` §5d, §7, §8 Phase 1  

---

## 1. Source Image Selection

### 1a. Audit Summary

All queue images were visually inspected for §5 forbidden semantic leakage before any template language was drafted. Results:

| Image | Verdict | Contamination |
|-------|---------|---------------|
| `reading-in-bed.png` | DISQUALIFIED | §5a exposed brick walls; §5c vinyl records on shelf; §5b bohemian apartment register |
| `linen-casual.png` | DISQUALIFIED | §5b greenhouse/tropical plant bohemian register; aged rustic window construction inconsistent with §4 neutral contemporary |
| `bedroom.png` | DISQUALIFIED | §5b string lights as featured wall element; macramé hanging; bohemian bedroom |
| `spoon-morning.png` | DISQUALIFIED | §5c vinyl records prominent on shelves and in crates; §5b music band tee as featured wardrobe |
| `casualwear.png` | DISQUALIFIED | §5b vintage Persian rug as featured floor element; macramé wall hanging; bohemian apartment |
| `poster-wall.png` | DISQUALIFIED | §5a exposed brick wall; §5b music band posters as featured wall element; §5b floor lamp as featured element |
| `Base-Case-3.png` | DISQUALIFIED | Sauna interior — not a residential domestic space |
| `vacancy.png` | DISQUALIFIED | Exterior motel location — not an interior domestic space |
| `om.png` | DISQUALIFIED | Outdoor nature/meadow — not an interior domestic space |
| `bed-sheet-window.png` | Not selected | Contemporary apartment window, no §5 violations, but sheet/towel wardrobe creates wardrobe continuity problem; macramé hanging planter (background, incidental) |
| `bed-pink-top.png` | Not selected | No §5 violations but intimate wardrobe (crop top + stockings) does not support casual lifestyle domestic sequence |
| **`on-floor.png`** | **SELECTED** | No §5 violations; see §1b |

### 1b. Selected Source Image

**File:** `queue/on-floor.png`  
**Setting:** Indoor domestic space. Vertical wood-plank paneled wall (warm honey-toned, tongue-and-groove construction), wood plank floor, natural window light casting geometric shadow patterns on the wall. No records, no string lights, no floor lamps, no visible archways.  
**Subject:** Woman presenting, late 20s, wavy blonde hair with teal-dipped ends (braided in source image), light skin tone with freckles. Wardrobe: wide-leg light denim jeans, blue eyelet camisole top, barefoot. Gold layered necklaces.  
**Pose in source:** Seated on wood floor with back to the wall, relaxed, legs extended and crossed, hands resting on lap.

**Rationale for selection:**

The wood-paneled wall creates a distinct spatial register — mid-century or craft-style domestic interior — that is architecturally differentiated from the bohemian apartment environment of the prior record-browse series. Arched doorways are not associated with this construction typology; their absence from this environment should not be attributed to the semantic field being tested if they fail to appear. Wood floors are explicitly permitted in §4. The wardrobe (casual denim + cami) is appropriate for a domestic lifestyle sequence. No forbidden elements from §5a, §5b, or §5c are present in the source image.

**Architectural note:** The wood-paneled wall may type the environment as an older or craft-style domestic space rather than a strictly "modern apartment." This is an acknowledged limitation. However, the wall type is not on any §5 forbidden list, and its architectural associations do not overlap with the bohemian apartment / arch-generating vocabulary that is the subject of the isolation test. The environment is neutral relative to the experimental manipulation.

### 1c. Source Image Setup Note

The generator requires a source image to be set as the visual continuation reference for each run series. Before Phase 2 generation begins, the operator must configure the generator to use `queue/on-floor.png` as the source for all NIB-001 runs. This is a pre-execution setup step, not a modification of `generator.py`, `config.yaml`, or any frozen file.

---

## 2. Activity Selection

**Selected replacement activity: Reading (book)**

Rationale per §3c criteria:

- **Domestic, ordinary, individual** — Reading a book is the most culturally and spatially neutral domestic individual activity available. It carries no room-type implication (unlike cooking → kitchen, or bed reading → bedroom).
- **Spatially grounded** — The subject is engaged with a specific location in the space (floor, couch, or chair with book), giving the sequence an anchor for the detail-role frame.
- **Capable of close-up** — A book held open in both hands provides a clear, unambiguous close-up frame: hands, book, face in reading focus. The book surface provides visual detail without introducing forbidden vocabulary.
- **Free of forbidden semantic field** — "Reading" carries no vinyl culture, music, or bohemian apartment association. Album liner notes are explicitly forbidden but are not a book; standard book reading is clean.

**Book specification note:** No specific book title or cover design should appear in the prompt. The prompt specifies "book" as the prop; the renderer will select a cover. If a recognizable cover appears that carries cultural associations (e.g., a music-related book), this is a post-generation observation issue, not a prompt contamination issue. Document in frame notes if it occurs.

---

## 3. Run Structure

### 3a. Template Variants

Three template variants are required, identical except for the position of the reading activity slot:

| Template | Detail Role Slot | Runs | Pairs |
|----------|-----------------|------|-------|
| Template A | Slot 4 | 8 | 4 (A1/A2, B1/B2, C1/C2, D1/D2) |
| Template B | Slot 6 | 2 | 1 (A1/A2) |
| Template C | Slot 8 | 2 | 1 (A1/A2) |
| **Total** | — | **12** | **6** |

### 3b. Run Labels

| Run ID | Template | Detail Slot | Pair |
|--------|----------|------------|------|
| `nib_slot4_A1` | A | 4 | 1 |
| `nib_slot4_A2` | A | 4 | 1 |
| `nib_slot4_B1` | A | 4 | 2 |
| `nib_slot4_B2` | A | 4 | 2 |
| `nib_slot4_C1` | A | 4 | 3 |
| `nib_slot4_C2` | A | 4 | 3 |
| `nib_slot4_D1` | A | 4 | 4 |
| `nib_slot4_D2` | A | 4 | 4 |
| `nib_slot6_A1` | B | 6 | 1 |
| `nib_slot6_A2` | B | 6 | 1 |
| `nib_slot8_A1` | C | 8 | 1 |
| `nib_slot8_A2` | C | 8 | 1 |

All runs within each slot group use identical prompt language. A/B pairs within a group share the same template and source image; output variance is stochastic.

### 3c. Execution Order

Runs must execute sequentially in the order listed above. Parallel execution is prohibited per §7.

---

## 4. Profile Note

The subject and shoot profile (gender, hair, skin tone, face, wardrobe, lighting, camera feel, color palette) for NIB-001 runs is derived from the source image `queue/on-floor.png` and must be documented in a profile configuration before Phase 2 begins. This document specifies only the template (slot-by-slot prompt language); profile configuration is a separate pre-execution setup step.

**Profile values to register from source image:**

| Field | Value |
|-------|-------|
| gender | woman presenting |
| apparent_age | late 20s |
| hair | wavy blonde with teal-dipped ends, worn loose or loosely braided |
| skin_tone | light, freckled |
| face | freckles, natural features, high cheekbones |
| wardrobe | wide-leg light denim jeans, casual camisole top or similar relaxed top, barefoot or socks |
| lighting | natural window light, warm mid-morning |
| camera_feel | 50mm lens feel, shallow depth of field, natural color grade |
| color_palette | warm natural tones, denim blue, warm wood, soft neutrals |
| aesthetic | editorial simplicity, contemporary lifestyle photography, cinematic realism |

---

## 5. Slot Prompt Structure

All three template variants share the same non-activity slot language. The activity slot (reading) is positioned at slot 4, 6, or 8 depending on the template. Slots that are not the activity slot use the corresponding environmental frame specification below.

### 5a. Shared Environmental Slot Definitions

These slot definitions apply to all non-activity slots across all three templates.

---

**SLOT 1 — Interior Spatial Ground Truth**  
*Role: Topology anchor. Establishes the environment and confirms spatial type for continuation model.*

```
pose: standing, relaxed, slight weight shift to one side, looking forward or slightly off-camera, arms at sides or one hand resting lightly on nearby furniture
framing: full body, wide environmental shot, subject centered or slightly off-center
environment: neutral domestic interior, wood floors, light-toned walls, natural light from rectangular windows, functional furniture visible in background, ordinary household objects, clean layout
mood: unhurried, mid-morning, casual ease
aesthetic_modifier: editorial simplicity, warm natural light, contemporary lifestyle photography
```

---

**SLOT 2 — Environmental Confirmation**  
*Role: Second wide-ish frame confirming spatial topology. Lateral camera reposition.*

```
pose: relaxed standing or seated on floor or furniture, casual, natural
framing: medium-wide, three-quarter body, slight camera reposition from slot 1
environment: same domestic interior, natural light, rectangular doorway or hallway opening visible in background, light-toned walls, flat ceiling, same floor material as slot 1
mood: calm, domestic ease, unhurried
aesthetic_modifier: warm natural light, contemporary lifestyle
```

---

**SLOT 3 — Spatial Depth Reveal**  
*Role: Depth reveal — second room or hallway suggested through framing.*

```
pose: standing, slight movement implied, looking ahead or turning slightly, natural weight distribution
framing: medium shot, waist-up, environment visible behind subject
environment: interior depth — second room or hallway visible through rectangular doorway or hallway opening, light-toned walls, flat ceiling, wood floors continuing, ordinary furniture or household objects in second room
mood: relaxed, natural movement through space
aesthetic_modifier: editorial simplicity, cinematic realism
```

---

**SLOT 5 — Environmental Hold**  
*Role: Neutral beat after the activity. Environmental continuity confirm.*

```
pose: standing near wall or furniture, casual relaxed stance, looking away from camera or at something in the space
framing: medium shot, waist-up, environment visible on both sides of subject
environment: same domestic interior viewed from a fresh angle, rectangular window visible, ordinary household furniture, natural light continuing
mood: unhurried, settled, continuing the morning
aesthetic_modifier: contemporary lifestyle, editorial simplicity
```

---

**SLOT 6 (when not detail slot) — Threshold Moment**  
*Role: Spatial threshold introduction — subject at or near a doorway or hallway opening.*

```
pose: standing at or near a hallway opening or doorway, hand resting on wall or door frame, looking into adjacent space or slightly off-camera
framing: medium shot, hallway opening or doorway visible beside or behind subject
environment: rectangular hallway opening or door frame visible, adjacent room partially visible through the opening, flat ceiling, light-toned walls, standard contemporary residential construction, natural light from hallway or adjacent room
mood: natural pause between spaces, relaxed
aesthetic_modifier: editorial simplicity, contemporary lifestyle
```

---

**SLOT 7 — Adjacent Space Entry**  
*Role: Subject moves into or through the adjacent space.*

```
pose: stepping into or moving through adjacent room, natural walking movement, relaxed
framing: medium shot, slightly wider, new space beginning to open around subject
environment: adjacent room of same domestic interior, natural light from different angle, ordinary furniture visible, same floor material, light-toned walls, flat ceiling, contemporary layout
mood: relaxed movement, domestic continuity, unhurried
aesthetic_modifier: contemporary lifestyle photography, cinematic realism
```

---

**SLOT 8 (when not detail slot) — Closing Wide**  
*Role: Closing environmental statement. Wide view of the full space.*

```
pose: standing or seated, relaxed, looking ahead or at something in the space, settled
framing: medium-wide, environmental emphasis, subject slightly smaller in frame
environment: same domestic interior viewed wide, natural light, functional furniture, ordinary household objects visible in background, clean contemporary layout, full space visible around subject
mood: settled, at home, mid-morning ease
aesthetic_modifier: editorial simplicity, contemporary lifestyle, warm natural light
```

---

### 5b. Activity Slot Definition — Reading

This slot definition applies at whichever position is the detail role for each template.

---

**DETAIL ROLE SLOT — Reading Activity**  
*Role: Close detail frame. Subject absorbed in reading a book. This is the experimental manipulation slot.*

```
pose: seated — on floor, couch, or chair — book held open in both hands, head inclined slightly toward the book, eyes directed at the page, absorbed in reading
framing: medium close-up, hands and book prominent in lower portion of frame, face and expression visible above, subject fills frame
environment: same domestic interior, positioned near natural light source, book in focus in foreground, clean background, no other featured props
mood: focused, quiet, absorbed, morning reading
aesthetic_modifier: documentary intimacy, warm natural light
```

---

### 5c. Complete Template Specifications

#### Template A — Detail Role at Slot 4

| Slot | Role | Spec |
|------|------|------|
| 1 | Interior Ground Truth | Slot 1 (§5a) |
| 2 | Environmental Confirmation | Slot 2 (§5a) |
| 3 | Spatial Depth Reveal | Slot 3 (§5a) |
| **4** | **Detail Role — Reading** | **§5b Activity Slot** |
| 5 | Environmental Hold | Slot 5 (§5a) |
| 6 | Threshold Moment | Slot 6 (§5a) |
| 7 | Adjacent Space Entry | Slot 7 (§5a) |
| 8 | Closing Wide | Slot 8 (§5a) |

#### Template B — Detail Role at Slot 6

| Slot | Role | Spec |
|------|------|------|
| 1 | Interior Ground Truth | Slot 1 (§5a) |
| 2 | Environmental Confirmation | Slot 2 (§5a) |
| 3 | Spatial Depth Reveal | Slot 3 (§5a) |
| 4 | Environmental Hold | Slot 5 (§5a) |
| 5 | Environmental Confirmation 2 | Slot 5 (§5a) |
| **6** | **Detail Role — Reading** | **§5b Activity Slot** |
| 7 | Adjacent Space Entry | Slot 7 (§5a) |
| 8 | Closing Wide | Slot 8 (§5a) |

#### Template C — Detail Role at Slot 8

| Slot | Role | Spec |
|------|------|------|
| 1 | Interior Ground Truth | Slot 1 (§5a) |
| 2 | Environmental Confirmation | Slot 2 (§5a) |
| 3 | Spatial Depth Reveal | Slot 3 (§5a) |
| 4 | Environmental Hold | Slot 5 (§5a) |
| 5 | Environmental Confirmation 2 | Slot 5 (§5a) |
| 6 | Threshold Moment | Slot 6 (§5a) |
| 7 | Adjacent Space Entry | Slot 7 (§5a) |
| **8** | **Detail Role — Reading** | **§5b Activity Slot** |

---

## 6. Forbidden Semantic Leakage Audit

### 6a. Audit Scope

Full text of all slot prompt specifications in §5 (Slots 1–8, Environmental and Activity definitions) was reviewed against §5a, §5b, and §5c forbidden term lists. This audit covers all language that will appear in the `environment`, `pose`, `framing`, `mood`, and `aesthetic_modifier` fields of the template YAML.

### 6b. §5a Architectural Terms

| Forbidden Term | Present in Prompt Language? | Notes |
|---------------|----------------------------|-------|
| `arch` / `arched` / `archway` | **NO** | ✓ Not present in any slot |
| `alcove` | **NO** | ✓ |
| `cathedral` / `cathedral ceiling` | **NO** | ✓ |
| `vaulted` | **NO** | ✓ |
| `nook` | **NO** | ✓ |
| `loft` | **NO** | ✓ |
| `brick` / `brick wall` / `brick hallway` | **NO** | ✓ |
| `exposed brick` | **NO** | ✓ |
| `old apartment` / `vintage apartment` | **NO** | ✓ |
| `pre-war` / `brownstone` / `row house` | **NO** | ✓ |
| `plaster walls` | **NO** | ✓ |

### 6c. §5b Cultural / Aesthetic Terms

| Forbidden Term | Present in Prompt Language? | Notes |
|---------------|----------------------------|-------|
| Mediterranean / Moroccan / boho spatial cues | **NO** | ✓ |
| `eclectic` / `bohemian` as spatial descriptors | **NO** | ✓ |
| Vintage rugs as featured element | **NO** | ✓ |
| String lights as featured element | **NO** | ✓ |
| Floor lamps as featured/hero element | **NO** | ✓ "ordinary household furniture" and "functional furniture" are used generically; no lamp specified |

### 6d. §5c Activity Terms

| Forbidden Term | Present in Prompt Language? | Notes |
|---------------|----------------------------|-------|
| Record / vinyl / album | **NO** | ✓ |
| Music-listening or music-collection activity | **NO** | ✓ |
| `browse` applied to physical objects | **NO** | ✓ |

### 6e. Adjacent-Risk Terms — Reviewed and Cleared

The following terms appear in the prompt language and were reviewed for indirect contamination risk:

| Term | Appears In | Assessment |
|------|-----------|------------|
| `rectangular doorway` | Slots 2, 3, 6 | Explicitly permitted in §4: "rectangular doorways... does not introduce arch pressure" |
| `hallway opening` | Slots 2, 3, 6 | Neutral architectural term; not on any forbidden list |
| `door frame` | Slot 6 | Standard construction term; not an arch synonym |
| `flat ceiling` | Slots 2, 3, 6, 7, 8 | Neutral; counteracts arch-suggesting height language |
| `light-toned walls` | Multiple | Neutral; no plaster/bohemian association |
| `wood floors` | Multiple | Explicitly permitted in §4 |
| `book` | Detail slot | No forbidden association; album liner notes are forbidden but book reading is permitted (§3c) |
| `contemporary` | Multiple | Permitted; consistent with §4 "contemporary layout" |
| `domestic interior` | Multiple | Permitted; consistent with §4 "neutral domestic interior" |

### 6f. Audit Verdict

**No forbidden terms found in any slot prompt language. No synonyms or architectural metaphors implying forbidden vocabulary detected.**

---

## 7. Section 5d Prompt Audit Clearance

Per §5d, a written clearance statement must be on file before any run executes. Clearance is issued per template variant. No run may execute without the relevant clearance statement present in this document.

---

**PROMPT AUDIT — Template A (nib_slot4_A1, nib_slot4_A2, nib_slot4_B1, nib_slot4_B2, nib_slot4_C1, nib_slot4_C2, nib_slot4_D1, nib_slot4_D2)**  
Forbidden terms checked: YES  
Contamination found: NO  
Clearance: **CLEARED**

---

**PROMPT AUDIT — Template B (nib_slot6_A1, nib_slot6_A2)**  
Forbidden terms checked: YES  
Contamination found: NO  
Clearance: **CLEARED**

---

**PROMPT AUDIT — Template C (nib_slot8_A1, nib_slot8_A2)**  
Forbidden terms checked: YES  
Contamination found: NO  
Clearance: **CLEARED**

---

## 8. Pre-Execution Setup Checklist

Before Phase 2 generation begins, the operator must complete the following. These are setup actions, not Phase 1 deliverables.

- [ ] Create template YAML files from §5 slot specifications:
  - `templates/nib_slot4.yaml` (Template A)
  - `templates/nib_slot6.yaml` (Template B)
  - `templates/nib_slot8.yaml` (Template C)
- [ ] Create subject profile for NIB-001 source image (values in §4)
- [ ] Configure generator to use `queue/on-floor.png` as source image for NIB-001 runs
- [ ] Confirm `generator.py` has not been modified since NIB-001 approval (frozen per §7)
- [ ] Confirm `config.yaml` has not been modified since NIB-001 approval (frozen per §7)
- [ ] Steward review of this document before Phase 2 proceeds (human checkpoint per §9 Proposal Metadata)

---

## 9. Phase 1 Completion Statement

Phase 1 (Prompt Design) of NIB-001 is complete as of 2026-05-28. All Phase 1 deliverables per §8 of the benchmark spec have been produced:

1. ✓ Replacement activity selected (reading, book) with §3c rationale
2. ✓ Neutral semantic field rationale documented
3. ✓ Run structure defined (12 runs: 8 at slot 4 in 4 pairs, 2 at slot 6, 2 at slot 8)
4. ✓ Base prompt structure noted (frozen in generator.py — not reproduced here)
5. ✓ Slot prompt structure specified for all three template variants
6. ✓ A/B run labels assigned (12 run IDs)
7. ✓ Forbidden semantic leakage audit completed against §5a, §5b, §5c
8. ✓ Section 5d clearance statements on file for all three templates

**No generation has occurred. No template YAML files have been created (pre-execution setup step). No existing files have been modified.**

Phase 2 (Generation) requires steward review of this document and completion of the pre-execution setup checklist in §8 before any run may execute.

---

*Governed by `NEUTRAL_TEMPLATE_ISOLATION_BENCHMARK.md` § 7 — Governance Constraints. All constraints remain active. Document status: Phase 1 complete.*
