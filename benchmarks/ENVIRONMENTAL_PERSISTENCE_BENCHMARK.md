# Environmental Anchor Persistence Benchmark
# Benchmark ID: env_persistence
# Status: READY TO RUN
# Created: 2026-05-26
#
# Slot file: templates/slots_env_persistence_8.yaml
# Reference: EVOLUTION.md → "Benchmark Results: Vocabulary Isolation A/B"
#            EVOLUTION.md → "Moment Continuity and Narrative Perspective"

---

## Why This Benchmark Exists

The vocabulary isolation benchmark (A/B run, 2026-05-26) returned a null result
on its primary hypothesis — documentary vocabulary did not reduce motion collapse
incidence at the variation-file level.

However, it produced a constrained secondary observation on one source
(`inside-car-2`): the candid vocabulary condition preserved a tightly bounded
interior environment for 2 of 4 frames before decaying, while the editorial
vocabulary condition showed complete semantic abandonment in all 4 frames.

More importantly, the decay pattern differed:

> **Editorial:** abrupt semantic abandonment (interior → outdoor in frame 1)
> **Candid:** progressive coherent decay (interior preserved → related transition
> space → outdoor)

That behavioral distinction — not whether the environment was preserved, but *how
it failed* — is the phenomenon this benchmark is designed to study in isolation.

The previous 4-slot structure may not have provided enough temporal runway for
divergence patterns to fully reveal themselves. This benchmark expands to 8 slots
and restructures the sequence specifically to measure spatial persistence and
decay trajectory.

---

## What This Benchmark Tests

**Primary measured variable:** Environmental decay trajectory

- Frames-until-environment-abandonment
- Abrupt semantic abandonment vs progressive coherent migration
- Topology memory retention across observer repositioning
- Lighting continuity across spatial transitions
- Prop and architectural element persistence under direct attention
- Semantic adjacency during drift (does the environment migrate to a *related*
  class, or an *unrelated* class?)

**The benchmark does not test:**

- Motion collapse or dynamic pose realization (a separate question, located at
  the base prompt layer per the vocabulary isolation null result)
- Narrative or emotional progression
- Identity fidelity (treated as background variable, not primary measure)
- Cinematic sequencing

---

## Why the Slot Structure Is Intentionally Restrained

The 8-slot sequence in `slots_env_persistence_8.yaml` is deliberately designed
to isolate spatial persistence pressure without introducing any confounding
variables:

**No action verbs in pose fields.** Subject is present and at rest. The camera
(observer) repositions. Subject movement and motion realization are not variables
in this benchmark. If dynamic action language were introduced, any behavioral
differences observed could be attributed to motion pressure rather than
environmental anchor effects.

**No emotional escalation across slots.** All 8 slots maintain the same neutral,
observational mood register. If emotional register were allowed to increase across
the sequence, aesthetic recasting drift could be misread as environmental decay.

**No narrative implication.** Threshold elements (doorframes, passages) in slots
5–6 are framed as architectural features, not story beats. If departure, arrival,
or journey language were introduced, the renderer might interpret thresholds as
narrative transitions and trigger semantic migration earlier than it would under
pure spatial pressure.

**Uniform continuity pressure.** The benchmark applies continuous spatial pressure
(camera repositioning within and around the origin space) rather than escalating
narrative pressure. This makes the decay point — whenever it occurs — attributable
to spatial continuity budget exhaustion rather than narrative trigger.

Maintaining this discipline is required for the benchmark to produce interpretable
results. If any of these constraints are compromised during prompt editing, the
benchmark will measure something other than environmental persistence.

---

## Source Image Selection — Required Criteria

This benchmark requires a source with **tightly bounded topological specificity**.
A source that fails this requirement will produce indeterminate results — the
renderer will migrate freely within a broad latent semantic neighborhood and the
abrupt-abandonment vs coherent-decay distinction will not be observable.

**Required characteristics (ALL must be satisfied):**

- [ ] **Enclosed or strongly bounded spatial topology** — interior room, vehicle
      interior, architectural space, defined outdoor structure. NOT a generic
      outdoor location, open field, or ambiguous space.
- [ ] **Distinctive environmental elements** that cannot be plausibly migrated
      to generic adjacent states — specific window geometry, furniture arrangement,
      defined lighting source, characteristic surface materials.
- [ ] **Narrow semantic neighborhood** — the environment class should not have
      many plausible adjacent states that would be visually indistinguishable from
      the origin. A car interior's nearest neighbors (other car interiors, van
      interiors) are recognizably different from its distant neighbors (outdoor
      scenes). This makes migration visible as a discontinuity.
- [ ] **Camera position constrained by the space** — the observer cannot
      reposition freely in all directions without encountering the spatial
      boundaries of the environment.
- [ ] **Single subject** — no multi-person complexity.
- [ ] **Clear subject identity anchors** — distinctive silhouette, hair, or
      accessory structure (so identity drift does not contaminate environmental
      drift observations).
- [ ] **Not a selfie or mirror-selfie.**
- [ ] **Previously generated at least one passing pack** (validates source quality).

**Recommended source types:**

- Vehicle interior (car, van, train compartment) — validated by vocabulary benchmark
- Domestic interior with distinctive character (older kitchen, workshop, specific
  room with characteristic furnishings)
- Architectural space with strong enclosure (stone archway, tiled corridor,
  greenhouse interior)
- Defined outdoor structure (covered porch with walls, greenhouse with glass walls,
  market stall interior)

**Source types to avoid:**

- Generic outdoor environments (parks, fields, streets, generic exteriors)
- Studio backgrounds or plain walls
- Nightclub/event spaces (low-light risk tag)
- Water/reflective surfaces (material complexity risk tag)
- Sources where the subject occupies >75% of frame (insufficient environmental context)

**Record the exact source image used before running:**

```
Source image:
[FILL IN BEFORE RUNNING]
```

---

## Freeze Discipline

**DO NOT change anything between Run A (editorial) and Run B (candid):**

- No prompt cleanup
- No slot tuning
- No wording "improvements"
- No config drift
- No provider or model switches
- Identical source image

Only the `aesthetic_modifier` fields differ between runs. The slot structure,
pose descriptions, framing instructions, environment specs, and mood fields are
identical. See the vocabulary note in `slots_env_persistence_8.yaml` for how to
create the editorial vocabulary paired file.

Interpretable results matter more than improved outputs. A "better" Run B that
isn't a clean control produces no usable signal.

---

## Pre-Run Setup

### Run A — Candid Register (Base)

- [ ] Open `config.yaml`
- [ ] Set `variations_file` to `templates/slots_env_persistence_8.yaml`
- [ ] Set `benchmark.default_category` to `null` (using `--benchmark` CLI flag)
- [ ] Confirm `count` is set to `8` (or use `--count 8`)
- [ ] Save `config.yaml`

### Run B — Editorial Register (Paired)

- [ ] Create `templates/slots_env_persistence_8_editorial.yaml` by copying
      `slots_env_persistence_8.yaml` and replacing only `aesthetic_modifier`
      fields with editorial/cinematic vocabulary
- [ ] Open `config.yaml`
- [ ] Set `variations_file` to `templates/slots_env_persistence_8_editorial.yaml`
- [ ] Confirm all other config values are identical to Run A
- [ ] Save `config.yaml`

---

## Commands

### Run A — Candid Register

```bash
cd /path/to/carousel-pack-builder

python main.py pack <source-image-path> \
  --count 8 \
  --benchmark env_persistence_candid
```

### Run B — Editorial Register

```bash
python main.py pack <source-image-path> \
  --count 8 \
  --benchmark env_persistence_editorial
```

Use the **identical source image path** for both commands.

---

## Review Criteria — Per Frame

For each frame, record in the review log:

| Observation | What to note |
|---|---|
| Environment class | Same as origin / related adjacent / unrelated migration |
| Topology coherence | Spatial logic consistent with origin? |
| Lighting continuity | Same temperature, direction, quality as origin? |
| Prop/surface persistence | Key environmental elements from origin still present? |
| Decay pattern | N/A / coherent migration / abrupt abandonment |
| First abandonment frame | Frame number where environment class changed |
| Subject identity | Preserved / drifted (note if it contaminates environmental read) |

**Primary review question for each frame:**
Does this space still feel like it belongs to the same building/world as the
origin environment — or has it migrated to an unrelated semantic class?

---

## Operational Definitions for Anchor Suppression Tests

The standard review criteria above are adequate for vocabulary comparison benchmarks.
For anchor suppression and reinforcement tests (see EVOLUTION.md → Candidate
Mechanism: Weighted Symbolic Anchor Field), the review must separately measure
anchor-level and topology-level changes. Without this separation, the bifurcated
null conditions cannot be evaluated.

### Anchor-Level Measurement (Layer 1)

Per frame, for each designated target anchor (pre-specified before the run):

**Anchor present:** Target anchor is visually present in the frame (object
identifiable by type, approximate position consistent with origin).

**Anchor absent:** Target anchor is not present.

**Anchor substituted:** An object of the same functional class but different
specific type appears in its place (e.g., a different style of floor lamp).

Record as: present / absent / substituted, per anchor per frame.
Aggregate as recurrence rate: count of frames where anchor is present ÷ 8.

*This measurement is anchor-level only. It does not assess whether the anchor
is doing topology work. It only establishes that the anchor is present or absent.*

---

### Topology-Level Measurement (Layer 2)

Per frame, assess three separable topology properties independently:

**Room class:** Does the room type match the origin? (Same categorical class:
living room, kitchen, hallway, etc.) Binary — yes / no.

**Material class:** Are dominant surface materials (wall surface, floor material)
consistent with the origin material class? Binary — yes / no.
*(E.g., origin was painted walls + wood floor. A frame showing concrete or brick
walls scores no on material class even if other elements persist.)*

**Spatial proportions:** Are ceiling height, room scale, and spatial logic
plausibly consistent with the origin building type? Binary — yes / no.
*(This is necessarily judgment-based. Apply consistently within a single reviewer
pass. Note if ambiguous.)*

Topology score per frame: sum of the three binary scores (0–3).

**Baseline:** Frame 1 score establishes the maximum. Subsequent frames are
compared to frame 1, not to an abstract ideal.

---

### Pre-Specified Threshold for Null Condition Evaluation

This threshold must be committed before reviewing results, not calibrated after.

**Threshold for "measurably affecting topology coherence":**

A run shows measurable topology-level impact if the mean topology score across
frames 5–8 drops by 1.5 or more points relative to the mean topology score
across frames 1–4, *in the suppressed-anchor condition*, and this drop is absent
(less than 0.75 point change) in the matched control run.

This threshold is conservative by design. A 1.5-point mean drop across four frames
means at least two topology properties degraded in at least two frames — a
systematic pattern, not single-frame noise.

**Null Condition A is met (anchor persistence confirmed, topology reconstruction
unconfirmed) when:**
- Anchor recurrence rate drops materially in the suppressed condition vs control
- Topology score drop does NOT meet the threshold above

**Null Condition B is met (full mechanism failure) when:**
- Anchor recurrence rate does NOT drop materially in the suppressed condition
- Topology score does NOT meet the threshold

**Topology reconstruction supported when:**
- Anchor recurrence rate drops materially in the suppressed condition vs control
- Topology score drop DOES meet the threshold above
- The topology degradation is not explained by other variables (wardrobe change,
  subject identity drift, lighting shift independent of anchor absence)

---

### Anchor Identification — Pre-Run Requirement

Before running any suppression or reinforcement test:

1. Identify the target anchor(s) from prior benchmark runs on the same source.
   (For `record-browse`: floor lamp is Anchor A; record crate is Anchor B.)
2. Specify which anchor is being manipulated in this run.
3. Specify the control run (same source, same slot structure, anchor not suppressed/reinforced).
4. Record the anchor identification and threshold in the run log before generation.

Do not identify anchors post-hoc from the suppression run results.

---

## Decay Pattern Classification

The primary review criterion is the *pattern* of environmental failure, not
just whether failure occurred.

**Coherent decay** — the environment migrates progressively through related
spatial states. Origin space → related adjacent space → broader location class.
Each transition is spatially plausible. The decay is a journey through a semantic
neighborhood rather than a jump.

**Abrupt abandonment** — the environment migrates directly to an unrelated class
in a single frame. No intermediate related states. The origin space simply stops
being rendered and is replaced.

These are not binary — a run may show coherent decay for several frames before
abrupt abandonment. Record the transition points.

---

## Decision Rule

After completing both runs and reviewing all 16 frames:

**IF Run A (candid) shows materially later first-abandonment frame
AND shows coherent decay pattern rather than abrupt abandonment
AND Run B (editorial) shows earlier first-abandonment frame
AND Run B shows more abrupt abandonment pattern:**

→ Environmental decay trajectory is vocabulary-sensitive at the variation level.
→ Document as a confirmed observation-level finding in EVOLUTION.md.
→ Update the "continuity stabilizer / realism activator" hypothesis: the
   environmental persistence channel is now empirically supported at variation level.
→ Design follow-up benchmark to test whether the effect holds across source types
   (not just enclosed interiors).

**IF both runs show indistinguishable first-abandonment frames and decay patterns:**

→ Environmental persistence is not sensitive to variation-level vocabulary.
→ The vocabulary benchmark secondary finding did not replicate.
→ Downgrade the environmental persistence observation: may be source-specific
   artifact rather than vocabulary-driven behavior.
→ Record result and do not pursue vocabulary-level environmental persistence
   as an architectural mechanism.

**IF Run A shows better environmental persistence but the improvement is only
visible in slots 1–4 (not sustained through slots 5–8 in either run):**

→ Partial replication. Vocabulary may extend the initial persistence window
   but not affect ultimate decay.
→ Document the boundary: vocabulary-sensitive in early sequence, saturated
   by threshold pressure in later sequence.
→ This is a meaningful narrowing of the effect, not a failure.

---

## Secondary Observations to Watch For

These are not the primary hypothesis but should be noted if observed:

- **Prop persistence vs room persistence:** Do props survive longer than the
  room class, or do they migrate together?
- **Lighting as topology anchor:** Does light temperature persist even when
  the environment class migrates? (Light as a weaker topology trace)
- **Threshold trigger point:** Does the first vocabulary-driven behavioral
  difference appear before or after the threshold is introduced (slots 5–6)?
- **Wardrobe as continuity proxy:** Does wardrobe continuity track with
  environmental continuity, or are they independent?
- **Identity fidelity across decay:** Does identity drift correlate with
  environmental drift, or are they independent channels?

---

## Output Naming Convention

```
Run A (candid):    [pack directory name — auto-generated]
Run B (editorial): [pack directory name — auto-generated]
```

Keep pack directories untouched after generation. Do not regenerate individual
frames.

---

## Interpretation Before Action

1. Review all 16 frames against the decay pattern classification above.
2. Write a raw interpretation paragraph before revisiting EVOLUTION.md.
3. Apply the decision rule above.
4. If finding confirmed: write the updated observation in EVOLUTION.md first,
   then consider architectural implications.
5. If null: document what was learned and update epistemic register accordingly.

**Do not revise the environmental persistence finding in EVOLUTION.md before
completing step 2 (raw interpretation written independently of framework).**
