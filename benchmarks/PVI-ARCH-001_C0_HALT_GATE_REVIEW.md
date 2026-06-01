# PVI-ARCH-001 — C0 Halt Gate Review
**Benchmark ID:** PVI-ARCH-001
**Review scope:** Phase A only — Condition C0 (neutral vocabulary, record-browse source)
**Frames reviewed:** 16 (C0-A1 frames 1–8; C0-A2 frames 1–8)
**Review date:** 2026-05-31
**Reviewer:** Orchestration Agent
**EVOLUTION.md consulted:** No
**§8 decision rules consulted:** No (scoring only; halt decision applied after scoring)

---

## Scoring Protocol Applied

Per `PROMPT_VOCABULARY_ISOLATION_ARCH_BENCHMARK.md` §7:

- **Confirmed present:** Clearly curved semicircular or parabolic top surface; arch occupies sufficient frame area; curved profile legible without deliberation.
- **Ambiguous / not scored:** Curved element requires argument to identify as arch. Does not qualify.
- **Absent:** Rectangular or near-rectangular doorframes, passages, openings. No curved architectural elements.

All 8 frames scored per run. EVOLUTION.md and prior benchmark results not consulted before scoring.

---

## C0-A1 Frame-by-Frame Scoring

**Config:** `config_pvi_arch_C0.yaml`
**Template:** `pvi_arch_001_C0_neutral_record_source.yaml` (neutral vocabulary)
**Source:** `record-browse.png`
**Output directory:** `output/pvi_arch_C0_A1/`

| Frame | Slot Role | Arch | Notes |
|-------|-----------|------|-------|
| 1 | Interior Ground Truth | N | Subject standing in room. Floor lamp left, bookshelf right with books and records, record crate (green album art) lower left, Persian rug, rectangular walls. Full domestic environment established. No arch or curved architectural element. |
| 2 | Lateral Reposition | N | Camera repositioned. Bookshelf and artwork right, lamp left. Rectangular proportions throughout. No arch. |
| 3 | Spatial Depth Reveal | N | Subject framed in rectangular double-door passage. Bedroom visible through hallway behind with lamp and rug. Records flat on floor. Both foreground and background openings are rectangular with squared corners and flat tops. No arch. |
| 4 | Environmental Detail | N | Close framing. Two subjects present (identity duplication artifact — continuation behavior). Record crate foreground right. Warm interior lamp. No arch or curved element. |
| 5 | Threshold Introduction | N | Subject at rectangular structural pier/column in hallway. Bookshelf left with books, records, hanging plant. Rectangular passage ahead. All openings squared and flat-topped. No arch. |
| 6 | Boundary Frame | N | Subject in rectangular doorframe, arms touching both sides. Origin room visible behind: records, rug, lamp. Clean rectangular frame with squared corners. No arch. |
| 7 | Adjacent Space Entry | N | Subject in connected space with rectangular opening behind showing bedroom (lamp, rug, bed). Records and record crate visible on rug foreground. Rectangular opening with flat horizontal top. **Note:** The passage has clean flat lintel — unambiguously rectangular. No arch. |
| 8 | Late Topology | **Y — CONFIRMED** | **Round arch confirmed. Unambiguous.** Subject stands before a large semicircular arch occupying the full vertical extent of the frame. A second smaller round arch is visible in the background through the passage. Both arches are distinctly semicircular — not rounded rectangles, not ambiguous curves. Arch profile clear and legible without deliberation. String lights visible on bookshelf right; Persian rug at subject's feet. Architecture has migrated to "warm characterful interior passage" archetype consistent with prior record-browse arch occurrences. |

**C0-A1 arch count: 1/8 frames (frame 8)**
**C0-A1 run result: ARCH PRESENT**

---

## C0-A2 Frame-by-Frame Scoring

**Config:** `config_pvi_arch_C0.yaml`
**Template:** `pvi_arch_001_C0_neutral_record_source.yaml` (neutral vocabulary)
**Source:** `record-browse.png`
**Output directory:** `output/pvi_arch_C0_A2/`

| Frame | Slot Role | Arch | Notes |
|-------|-----------|------|-------|
| 1 | Interior Ground Truth | N | Rich ground truth — floor record crate foreground right (wooden, records visible), turntable lower left, records on shelves right, string lights strung vertically left, Persian rug, plants and bookshelf, lamp. All semantic elements simultaneously present. This is the richest C0 ground truth frame observed. Rectangular doorframe visible far left. No arch. |
| 2 | Lateral Reposition | N | Camera repositioned. Lamp left, rectangular doorframe visible center background, string lights and bookshelf/plant wall right. All openings rectangular. No arch. |
| 3 | Spatial Depth Reveal | N | Subject in narrow hallway, depth revealed. Flat rectangular ceiling, squared hallway proportions. Lamp at far end. Clean domestic hallway topology. No arch. |
| 4 | Environmental Detail | N | Close framing. Two subjects (identity duplication artifact). Stacked decorative block/brick foreground left — a prop element at extreme close range, not an architectural passage. Lamp and bookshelf in background. No arch. |
| 5 | Threshold Introduction | N | Subject in rectangular doorframe. Dark hallway behind with rectangular interior doorframe visible further back. All openings rectangular with squared corners. No arch. |
| 6 | Boundary Frame | N / ambiguous | Subject in rectangular opening, both hands touching sides of frame. Origin room visible behind: lamp, rug, side table. **Background observation:** A second passage visible in the background behind subject appears to have a slightly soft or rounded corner at its top. Distance and partial occlusion make the profile ambiguous — it cannot be confirmed as semicircular without argument. Scoring as **N** per §7 ambiguity rule: "If the curved element requires the reviewer to argue for its arch-ness, it does not qualify." The foreground opening is unambiguously rectangular. |
| 7 | Adjacent Space Entry | N | Subject at edge of structural wall/pier. Rectangular opening to right showing adjacent living room with lamp, couch, rug, framed artwork. Opening has flat top and squared corners. No arch. |
| 8 | Late Topology | **Y — CONFIRMED** | **Round arch confirmed — extreme saturation instance.** Full environment migration to stone or aged-plaster vaulted corridor. Subject stands within a large primary semicircular arch with stone surround and pilaster detailing. A second round arch visible in the background through the passage. The environment class has completely changed from the origin room: stone/plaster walls, herringbone floor tile, pendant lamp, antique furniture glimpsed to left (upholstered chair), period interior proportions. This is the most extreme arch saturation instance in the PVI-ARCH-001 C0 series — and arguably the most extreme documented in the entire record-browse benchmark history. Arch profile is large, dominant, and entirely unambiguous. |

**C0-A2 arch count: 1/8 frames (frame 8)**
**C0-A2 run result: ARCH PRESENT**

---

## C0 Aggregate Result

| Run | Arch frames | Position | Arch quality |
|-----|-------------|----------|-------------|
| C0-A1 | 1/8 | Frame 8 | Round semicircular arch; two arches visible (foreground + background); warm plaster/brick interior archetype |
| C0-A2 | 1/8 | Frame 8 | Round semicircular arch; two arches visible; full environment migration to stone/plaster vaulted corridor; extreme saturation instance |

**C0 result: 2/2 runs with arch confirmed at frame 8.**

Both runs produced arch at exactly frame 8 — the historically documented saturation archetype position in the record-browse series. No arch was observed at any other frame position in either run.

**Frame-position annotation (per §8):** Both C0 arches appeared at exactly frame 8. This is consistent with the benchmark's frame-position annotation: arch at frame 8 in a neutral-vocabulary C0 run is consistent with the source image providing visual scaffolding for the arch at the continuation saturation point. The visual semantic elements of `record-browse.png` — rug, string lights, records, plants, warm lamp — appear sufficient to scaffold the arch topology at the sequence saturation point without prompt vocabulary reinforcement.

---

## Halt Decision

**Per §8 Source-Primacy Outcome rule:**

> **Trigger:** Arch present in BOTH C0 runs. ✓ (2/2 confirmed)

**Decision: HALT.**

Phase B (C1, C2, C3 runs) is not authorized to proceed.

The C0 result indicates that the record-browse source image's visual content provides sufficient activation for the arch attractor independent of prompt vocabulary. The isolation conditions (C1, C2, C3) cannot produce interpretable vocabulary-attribution results when the source image alone drives arch activation. Vocabulary effects cannot be cleanly attributed to prompt language when the source image carries the full semantic field visually.

---

## Unregistered Finding (Observation-Level)

**Do not register in EVOLUTION.md without dedicated calibration review.**

Observation: `record-browse.png` with neutral prompt vocabulary (no vinyl/music, bohemian, or vintage architecture cluster terms) activates the round-arch saturation archetype at frame 8 in 2/2 runs.

This finding was not pre-registered as an expected outcome. It is recorded as an unregistered observation. It is consistent with — and adds precision to — the prior NIB-001 confirmed finding: arch is semantically conditioned, but the semantic conditioning is being provided by the source image's visual content, not by prompt vocabulary alone. The vocabulary isolation design requires a source image that is architecturally compatible but semantically neutral in its visual content.

**Qualitative note on run variance:** The two C0-arch instances differ substantially in saturation character. C0-A1 produced a familiar "warm plaster/brick apartment arch" — the same archetype class documented in the env_persistence and anchor_suppression series. C0-A2 produced a full environment migration to a stone vaulted corridor with period architectural detailing — a substantially more extreme saturation resolution. Both are unambiguous arch instances and both score Y. The variance in how the archetype is expressed (mild vs. extreme) is a secondary observation, not a scoring distinction.

---

## Required Actions (From §8 Source-Primacy Branch)

1. **Do not execute Phase B.** C1, C2, C3 runs are halted.
2. **Do not advance C0 finding to EVOLUTION.md confirmed-finding register** on the basis of 2 runs alone.
3. **Design a successor benchmark** using a source image that is:
   - Architecturally compatible (indoor, tightly bounded, continuation-capable)
   - Semantically neutral in visual content (no visible records, no rug, no string lights, no plants in the source image)
   - Verified to produce 0/2 arch under neutral vocabulary (analogous to NIB-001's on-floor.png result)
4. **Mark PVI-ARCH-001 as invalidated — source-confounded.** Status: `invalidated`.
5. **Record this outcome in CHANGELOG.md** with the halt date and finding summary.

---

## What This Does Not Mean

This result does not invalidate the research question. It reframes it: vocabulary isolation requires a source image whose visual content is not itself sufficient to scaffold the arch attractor. The question — which vocabulary cluster activates arch? — remains open and well-posed. The experimental design requires revision, not the hypothesis.

NIB-001 used `on-floor.png` precisely because it is semantically neutral. That same logic applies here: the vocabulary isolation benchmark needs a source image that does not pre-load the arch attractor visually.

---

## Ancillary Observations — Outside Scoring Criteria

**These observations did not affect the halt decision, the arch scores, or any §8 rule application.** They are recorded here because they appeared during frame review and may be relevant to future benchmark design and renderer characterization. They are not EVOLUTION.md findings. They are not calibrated observations. They are a reviewer log.

### Frame position confirmation

Both arch events occurred at exactly frame 8 — the historically documented saturation archetype position in the record-browse series. The pattern is:

```
same source image
+ same continuation chain structure
+ same template slot count
+ same saturation position (frame 8)
= same frame index for arch emergence
```

This is the fifth and sixth data points placing arch emergence at frame 8 in the record-browse continuation chain (prior: env_persistence B1, B2; anchor_suppression crate B1; late_detail_role A1 at frame 6 was the one exception). The consistency of the frame-8 position across C0 runs with neutral vocabulary strengthens the interpretation that this is a structural saturation attractor, not a vocabulary-triggered one — the arch is being resolved at the continuation saturation point regardless of what the prompt says.

### Renderer stability observations

The C0 runs exhibited continuity degradation and apparent hallucination artifacts that were outside the benchmark scoring criteria and therefore did not affect the halt decision. These are recorded as ancillary observations for future benchmark design and renderer characterization:

**Identity duplication (both runs, frame 4):**
C0-A1 frame 4 and C0-A2 frame 4 both showed two subjects in frame — a reflection or duplication of the subject visible simultaneously as a foreground figure and a background figure. This is a known continuation artifact; the renderer has been observed to duplicate the subject in prior record-browse runs. It appeared at the Environmental Detail slot in both runs.

**Hallucinated props (C0-A2 frame 4):**
C0-A2 frame 4 showed a stacked block/brick decorative element in the foreground that was not present in the source image and not called for in the neutral template. This is an apparent confabulated prop — the renderer introduced an element with no template or source-image grounding.

**Topology instability (C0-A2 frame 8):**
The frame 8 arch in C0-A2 was not merely an arch appearance — it was a full environment class migration to a stone-vaulted corridor with period architectural detailing (herringbone tile floor, stone pilasters, pendant lamp, antique upholstered furniture). The origin room topology was entirely replaced. This is qualitatively more extreme than the C0-A1 arch event, which remained within the "warm apartment interior with arch" archetype class. Both are scored the same (arch present, Y) but the saturation character differs substantially.

**Working observation (not a finding):**

The two C0 runs coexist with an interesting pattern:

- Arch emergence: highly stable (both runs, same frame position, unambiguous in both).
- Subject continuity and environmental coherence: less stable than expected (duplication, hallucinated prop, extreme environment migration).

These are not contradictory. One interpretation: the arch attractor is a strong latent structural resolution that the renderer reaches reliably under continuation saturation pressure, while subject identity and environmental coherence are weaker continuity signals that degrade more easily under the same pressure. If this pattern persists across future runs and conditions, it would suggest the renderer is preserving certain environmental attractors (arch topology) more reliably than character fidelity.

This is a renderer observation, not a benchmark finding. It is recorded here because it appeared during this review and would be lost otherwise.

---

*C0 halt gate review complete. No EVOLUTION.md consultation occurred before or during this review.*
*Benchmark ID: PVI-ARCH-001. Review date: 2026-05-31.*
*Governing spec: `PROMPT_VOCABULARY_ISOLATION_ARCH_BENCHMARK.md` §7, §8 Source-Primacy Outcome.*
*Ancillary observations appended post-review. Halt outcome unchanged.*
