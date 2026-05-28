# Vocabulary Isolation Benchmark — Run Protocol
# Benchmark ID: vocab-isolation-a-b
# Status: READY TO RUN
# Created: 2026-05-24
#
# Reference: EVOLUTION.md → "Benchmark Hypothesis: Vocabulary Isolation Test"
# Variation files: templates/variations_vocab_editorial.yaml (Run A)
#                  templates/variations_vocab_candid.yaml    (Run B)

---

## What This Benchmark Tests

Whether aesthetic_modifier vocabulary alone — not slot structure, framing,
environment spec, or pose direction — is causing:

- motion collapse (dynamic slots resolving as static editorial stills)
- identity averaging (softened geometry, symmetry, age drift)
- eye degradation (gaze incoherence, asymmetry, emotional flatness)

Run A holds the current editorial/cinematic register explicit.
Run B replaces only the aesthetic_modifier fields with candid/documentary
vocabulary. Everything else is structurally identical.

---

## Freeze Discipline

**DO NOT change anything between Run A and Run B:**

- No prompt cleanup
- No slot tuning
- No wording "improvements"
- No config drift
- No provider or model switches

Interpretable results matter more than improved outputs.
A "better" Run B that isn't a clean control is worthless.

---

## Source Image Selection Criteria

Use a single source image that satisfies ALL of these:

- [ ] Single subject (no multi-person complexity)
- [ ] Clear silhouette anchors (distinctive hair, layered clothing, or accessories)
- [ ] Moderate environmental complexity (not a blank wall, not a nightclub)
- [ ] No high-risk source tags: no mirrors, no wet skin, no glass, no low-light
- [ ] Previously generated at least one passing pack (validates source quality)
- [ ] NOT a selfie or mirror-selfie
- [ ] Outdoor or daylight interior preferred

Record the exact source image filename/path below before running.

**Source image used:**
```
[FILL IN BEFORE RUNNING]
```

---

## Pre-Run Checklist

### For Run A (vocab_editorial)

- [ ] Open `config.yaml`
- [ ] Set `variations_file` to `templates/variations_vocab_editorial.yaml`
- [ ] Confirm `benchmark.default_category` is `null` (using CLI flag instead)
- [ ] Save `config.yaml`
- [ ] Confirm no other config changes from baseline

### For Run B (vocab_candid)

- [ ] Open `config.yaml`
- [ ] Set `variations_file` to `templates/variations_vocab_candid.yaml`
- [ ] Confirm all other config values are identical to Run A
- [ ] Save `config.yaml`

---

## Commands

### Run A — Editorial Register

```bash
cd /path/to/carousel-pack-builder

python main.py pack <source-image-path> \
  --count 4 \
  --benchmark vocab_editorial
```

### Run B — Candid Register

```bash
python main.py pack <source-image-path> \
  --count 4 \
  --benchmark vocab_candid
```

Use the **identical source image path** for both commands.

### Replication Runs (after initial A/B)

Re-run both commands once more with the same source image.
Do not change anything. Label outputs as A2 and B2.

Replication purpose: confirm the pattern holds across renderer variance,
not just a lucky or unlucky draw.

---

## What to Log Per Run

For each run, open `benchmarks/review_logs/pack-review-template.xlsx`
and fill in one sheet per run (duplicate the sheet, label A1 / B1 / A2 / B2).

**Critical observations per frame:**

| Observation | What to note |
|---|---|
| Motion collapse | Did the slot direction (walking, shifting, interacting) resolve as a static portrait? |
| Pose realization | Did the framing (full-body, wide) actually produce that framing? |
| Eye coherence | Gaze direction, symmetry, emotional specificity |
| Identity drift | Jawline softening, age drift, facial averaging |
| Environmental continuity | Same location class? Topology preserved? |
| Compositional coherence | Editorial structure maintained or degraded? |

**Also note:**

- Overall aesthetic register of the output (did it still look editorial even in Run B?)
- Whether Slot 3 (Full Body Environmental) and Slot 4 (Extreme Wide) produced
  the correct framing or collapsed to tight portraits

---

## Decision Rule (from EVOLUTION.md)

After reviewing all four runs (A1, B1, A2, B2):

**IF Run B (candid) shows materially lower motion_collapse incidence
AND dynamic slot instructions realized more faithfully
AND identity drift severity is equal or lower:**

→ Vocabulary pressure is confirmed as a primary driver.
→ Patch `generator.py` base prompt to remove trigger vocabulary.
→ Document the patch rationale in EVOLUTION.md before touching code.

**IF Run A and Run B outputs are indistinguishable
in motion_collapse incidence, identity drift, and pose realization:**

→ Vocabulary pressure in variation files is NOT the primary driver.
→ The base prompt template in `generator.py` is the likely source.
→ Design a separate base-prompt isolation test (do not patch yet).

**IF Run B improves motion realization but degrades
environmental continuity or compositional coherence:**

→ Editorial vocabulary may be acting as latent stabilizer.
→ Record this tradeoff explicitly.
→ Do NOT patch generator.py.
→ Next experiment: hybrid tension prompting (editorial structure +
  candid motion grammar). Document in EVOLUTION.md first.

---

## Secondary Observations to Watch For

These are not the primary hypothesis but should be noted if observed:

- **Silhouette memory**: Does identity persist better in frames where
  the distinctive clothing/hair silhouette is visible?
- **Eye coherence vs framing distance**: Does Slot 1 (ultra-tight) show
  worse eye coherence than Slot 2 (medium)? (Tests static/frontal hypothesis.)
- **Environmental drift direction**: If environment drifts, does it drift
  toward the same archetype in both runs, or does vocabulary affect drift direction?
- **Aesthetic register persistence**: Does Run B still look editorial
  despite using documentary vocabulary? (Tests depth of prior activation.)

---

## Output Naming Convention

Packs will be auto-named by the system. After generation, manually note:

```
Run A1: [pack directory name]
Run B1: [pack directory name]
Run A2: [pack directory name]
Run B2: [pack directory name]
```

Keep the pack directories untouched after generation.
Do not re-run or regenerate individual frames.

---

## Interpretation Before Action

After completing all four runs and review sheets:

1. Write a 1-paragraph interpretation summary in the review sheet
   "Patterns & Implications" tab.
2. Apply the decision rule above.
3. If patching is warranted: write the patch rationale in EVOLUTION.md first,
   then make the code change, then commit both together.
4. If not patching: document what was learned and design next experiment.

**Do not open generator.py before step 3.**
