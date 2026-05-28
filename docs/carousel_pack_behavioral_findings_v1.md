
# Carousel Pack / Kontakt Behavioral Findings v1

## Executive Summary

Recent Carousel Pack / Kontakt testing has revealed a consistent set of behavioral patterns across both single-subject and multi-subject image sequences. The system demonstrates strong environmental and aesthetic continuity while struggling with exact facial identity persistence, emotional specificity, and dynamic motion realism.

The findings suggest current diffusion-based image systems preserve:
- world-state
- lighting
- mood
- wardrobe continuity
- compositional grammar

more reliably than:
- human identity
- facial geometry
- emotional continuity
- relational dynamics
- spontaneous movement

The experiments also indicate that ordered contact-sheet structures may function as a pseudo-temporal continuity scaffold, even in systems without explicit temporal understanding.

---

# Confirmed Stable Behaviors

## Environmental Continuity

### Observed
- Strong room topology persistence
- Lighting continuity across frames
- Stable color palettes
- Object permanence
- Repeating environmental layouts
- Consistent spatial atmosphere

### Strong Examples
- Greenhouse / plant room set
- Bedroom lifestyle set
- Nightclub bathroom set

### Hypothesis
The model preserves world-state more reliably than subject-state.

---

## Aesthetic Genre Persistence

### Observed
The model strongly converges toward:
- editorial photography
- lifestyle influencer aesthetics
- Pinterest-style framing
- contemplative portraiture
- cinematic softness
- premium commercial imagery

### Hypothesis
The system appears heavily biased toward high-confidence aesthetic archetypes rather than scenario-specific realism.

---

## Wardrobe Continuity

### Observed
Wardrobe persistence is significantly more stable than:
- face persistence
- emotional continuity
- pose continuity

### Hypothesis
Distinctive clothing functions as identity scaffolding.

---

## Numbering Normalization

### Observed
The model increasingly accepts:
- frame numbering
- contact-sheet sequencing
- ordered layout structures

without recursively hallucinating full contact-sheet composites.

### Hypothesis
The model may be learning that numbers are structural metadata rather than compositional content.

---

# Confirmed Unstable Behaviors

## Identity Averaging

### Observed
Subjects gradually converge toward:
- generalized attractiveness
- softened jawlines
- homogenized expressions
- averaged facial proportions
- age drift

### Hypothesis
The model collapses toward statistically reinforced beauty priors rather than preserving exact subject geometry.

---

## Eye Degradation

### Observed
Frequent:
- gaze incoherence
- eyelid asymmetry
- emotional ambiguity
- iris instability

### Conditions That Increase Failure
- static poses
- frontal symmetry
- emotional neutrality

### Conditions That Reduce Failure
- movement
- dynamic action
- candid framing

---

## Motion Collapse

### Observed
Attempts at:
- dancing
- energetic movement
- spontaneous posing

often collapse into:
- static portraits
- posed editorial stills
- simplified body positioning

---

## Multi-Person Identity Failure

### Observed
- identity blending
- role confusion
- subject averaging
- compositional flattening

### Important Observation
The system often preserved:
- wardrobe
- lighting
- scene

better than:
- individual human identity

---

# Emergent Findings

## Ordered Frames as Temporal Scaffolding

### Hypothesis
Despite lacking explicit temporal understanding, the model may interpret ordered frame structures as pseudo-time continuity.

---

## Continuity Is Accessory-Assisted

### Observed
Identity stability improves when subjects include:
- hats
- strong silhouettes
- unusual hairstyles
- layered accessories

### Hypothesis
The model likely relies more heavily on silhouette memory than exact facial geometry.

---

## Environmental Persistence Outperforms Human Persistence

### Repeated Observation
Across nearly all tests:
- environments remained stable
- mood remained stable
- world-state remained stable

while:
- humans drifted
- faces softened
- relationships collapsed

---

# Prompt Pressure Findings

## Editorial Vocabulary Bias

### Observed
Words such as:
- cinematic
- serene
- introspective
- authentic
- editorial

push the system toward:
- stillness
- symmetry
- contemplative portraiture

### Consequence
Prompt language itself may contribute directly to:
- identity averaging
- motion collapse
- aesthetic over-normalization

---

# High-Priority Next Experiments

## 1. Identity Anchor Stress Test
Determine whether continuity relies primarily on:
- hair
- wardrobe
- silhouette
- accessories
- facial geometry

---

## 2. Motion vs Stillness Test
Compare:
- calm editorial scenes
vs
- energetic candid scenes

using:
- same subject
- same environment
- same lighting

---

## 3. Environmental Topology Stress Test
Stress-test:
- staircases
- bookstores
- diners
- cluttered bedrooms
- kitchens

with varied camera angles and movement.

---

## 4. Emotional Range Test
Evaluate:
- rage
- grief
- embarrassment
- exhaustion
- flirtation
- confusion

to test emotional specificity limits.

---

## 5. Relationship Continuity Test
Measure persistence of:
- emotional relationships
- social roles
- body language continuity

across multi-person packs.

---

## 6. Snapshot vs Editorial Bias Test
Compare:
- editorial vocabulary prompts
vs
- candid snapshot vocabulary prompts

using identical environments and subjects.

---

# Meta Observation

The experiments increasingly suggest that current diffusion systems are stronger at:
- preserving worlds
- preserving atmosphere
- preserving aesthetic continuity

than:
- preserving humans
- preserving emotional specificity
- preserving relational realism

---

# Current Research Status

The project has moved beyond:
- anecdotal experimentation
- isolated prompt testing

and into:
- repeatable behavioral mapping
- controlled continuity analysis
- hypothesis-driven experimentation
