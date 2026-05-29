# Carousel Pack Builder — Evolution

This document is the conceptual record of the system's development. It is the
*contract layer*: the place where observational knowledge, architectural decisions,
and taxonomy definitions are recorded before they are encoded into metadata schemas
or orchestration logic.

It also functions as a methodology framework — a system for governing how
observations are allowed to become findings, how findings are allowed to become
hypotheses, and how hypotheses are allowed to become architectural decisions. The
governance rules in the Document Governance section define these criteria
explicitly. Reading this document means reading both what the project currently
believes and how the project decides what it is permitted to believe.

When the schema and the doc conflict, the doc wins. Update the doc first.

---

## Document Governance

### Epistemic Register

All claims in this document carry one of the following registers:

- **Observation-level** — A behavioral pattern observed across multiple sessions,
  stable enough to annotate and track. Not yet isolated in a controlled experiment.
  May inform benchmark design but does not drive implementation decisions.

- **Hypothesis-level** — A proposed causal or structural explanation of observed
  behavior. Generates specific predictions. Must carry a null condition (see below).
  Does not drive implementation decisions until empirically confirmed.

- **Architectural direction** — A design target derived from empirical findings and
  confirmed hypotheses. May drive implementation planning but not code changes until
  the relevant phase begins.

- **Confirmed finding** — A hypothesis that has survived a controlled experiment with
  a pre-specified decision rule. May drive implementation decisions directly.

Claims that do not carry an explicit register should be treated as observation-level
by default. Concepts that feel confirmed but lack a supporting experiment are
observation-level, not confirmed findings, regardless of how frequently they appear.

---

### Null Condition Requirement

Hypothesis-level concepts introduced into this document must carry an attached null
condition specifying what evidence would weaken, reground, or remove the concept at
its current level of abstraction.

A concept lacking a meaningful null condition is considered insufficiently
operationalized for inclusion at hypothesis level. It may be recorded at
observation-level instead, pending operationalization.

**Why this rule exists:**

Exploratory research frameworks naturally generate concepts that feel internally
credible before they are empirically grounded. Evocative terminology, once named and
used, begins to carry explanatory weight independently of its evidential basis.
After a partial empirical success, second-generation concepts inherit legitimacy from
the surrounding framework context rather than earning it directly.

The null condition requirement keeps the explanatory layer paying rent. If a
hypothesis-level concept cannot answer "what evidence would weaken or reground this
claim at this level of abstraction?", one of two things is true: the concept is
premature, or the abstraction level is too vague to operationalize. Both are useful
signals.

If the null condition is easy to write, the framework gains explicit falsifiability
at low cost. The asymmetry is intentional: the rule does useful work in both cases.

**Application:** This requirement applies to all hypothesis-level concepts,
including those introduced after a benchmark confirms related predictions. Partial
confirmation of prior hypotheses does not extend automatic credibility to new
concepts introduced in the same research phase. Each hypothesis-level claim must
stand on its own null condition.

---

### Portability Scope

All claims in this document carry a portability scope tag in addition to their
epistemic register. Epistemic register describes confidence level. Portability
scope describes how far the claim transfers if the underlying renderer or
orchestration architecture changes.

These are independent axes. A finding can be highly confirmed and still be
renderer-specific. A finding can be tentative and still reflect an orchestration
principle that is renderer-agnostic. Collapsing the two axes into a single
confidence label is the primary mechanism by which renderer-specific observations
get silently promoted into general claims about generative systems.

**Portability scope tags:**

- **(renderer-specific)** — The finding is tied to this renderer's training
  distribution, continuation behavior, or provider-side inference configuration.
  Examples: specific topology saturation archetypes, exact artifact signatures,
  how strongly this model's semantic fields resist vocabulary-level suppression.
  Do not assume these transfer to Midjourney, SDXL, Ideogram, Imagen, or any
  other backend without re-deriving from direct observation on that system.

- **(probable behavioral class)** — The finding describes a behavioral category
  that is likely to appear in other continuation-capable generative systems,
  possibly expressed differently. Examples: semantic continuity outlasting topology
  continuity, thin objects in active-handling states as instability zones, activity
  fields substituting props to preserve semantic neighborhood. These are predictions
  about a class of systems, not confirmed cross-renderer observations. Treat as
  transferable hypotheses requiring re-grounding, not portable facts.

- **(orchestration principle)** — The finding is about how to study, design, or
  steer generative systems rather than about the behavior of any specific renderer.
  Examples: frozen runtime as observational instrument, slot semantic intent as
  behavioral routing layer, benchmark-before-implementation discipline, pre-specified
  null conditions preventing concept inflation. These survive renderer changes
  because they are claims about methodology and control architecture, not about
  renderer priors.

**Application:** Every finding introduced into this document should carry one of
the three tags, applied at the time of entry. The tag describes the finding as
currently understood — it may be revised upward (renderer-specific → probable
behavioral class) if cross-renderer evidence accumulates, or downward if a
cross-renderer test fails to replicate. Tag revision requires the same evidence
discipline as epistemic register revision: an observation or benchmark result,
not just a conceptual argument.

Claims introduced without an explicit portability tag should be treated as
renderer-specific by default. The conservative direction is correct: an
untagged observation is more likely to be a Flux artifact than a general
principle, and the cost of false universalization exceeds the cost of false
specificity.

**Why this rule exists:**

Opaque generative system research runs a specific inflation risk that does not
appear in research on systems you can inspect. When you cannot read weights,
sample the training distribution, or audit inference behavior, the only ground
truth is observation. An internally coherent observation set — multiple runs,
consistent patterns, replicated findings — can feel like evidence of a general
mechanism while remaining entirely specific to one model family's particular
learned representations.

The portability scope requirement creates friction at the point where renderer
findings would otherwise be silently abstracted. "The renderer preserves semantic
fields under anchor suppression" is either a Flux Kontext behavioral characteristic
or a property of continuation-capable diffusion systems broadly — and that
distinction matters enormously if the project eventually runs on multiple backends
or if the findings are applied to architectural decisions that should survive
renderer substitution.

The two-axis register structure — epistemic status × portability scope — is
designed so that a finding's confidence level and its generalizability are always
stated independently. Future sessions should be able to read any claim in this
document and know both how well it was established and how far it is expected to
travel.

---

### Frozen Runtime Principle

The runtime architecture — generator.py, the provider layer, prompt assembly
logic, and inference configuration — should not be modified during an active
benchmark series. When the measurement apparatus changes between observations,
behavioral differences cannot be attributed to the variable under study.

This constraint is not caution. It is the condition under which findings about
renderer behavior remain distinguishable from findings about this implementation's
current behavior. A system that is simultaneously being modified and observed
produces observations about the interaction of changes, not about the renderer's
response surface.

**Corollary:** When generator.py is eventually modified, the modification should
be motivated by a confirmed finding or architectural direction that was established
under a frozen runtime. Implementation changes driven by benchmark results from a
stable runtime are grounded. Implementation changes made during observation are
confounds.

The frozen runtime principle applies per benchmark series. Between series, runtime
changes are permitted and expected as the architecture responds to accumulated
findings. The constraint is: do not modify and observe simultaneously.

---

## Phase History

### Phase 1 — Single-Image Generation

Initial implementation. Source image dropped into `source/`, GPT-4o extracts a shoot
profile, Flux Kontext generates one continuation image. Output saved to `output/`.
SQLite database tracks processed images to avoid re-generation.

### Phase 2 — Carousel Pack Generation

Extended generation to produce a four-image carousel pack per source. Variation slots
introduced (pose, framing, mood) driven by `templates/variations.yaml`. Caption pack
generation added via `captioner.py`. Output structure: `output/<name>_pack/`.

### Phase 3 — Diagnostic Variations and Benchmark Infrastructure

`variations_diagnostic.yaml` introduced for controlled benchmark runs. Continue mode
added (`python main.py continue <pack>`) to append images to an existing pack without
re-running from source. Pack versioning added (`_v2`, `_v3`, etc.) for caption packs.
Initial benchmark categories identified empirically: base case, water/material stress,
wardrobe, environment complexity.

### Phase 4 — Provider Abstraction

All fal.ai-specific code extracted behind an `ImageProvider` ABC
(`providers/base.py`). Provider factory added (`providers/__init__.py`).
`generator.py` rewritten to be provider-agnostic: it owns prompt construction and
delegation only. `main.py` instantiates the provider once per command via
`get_provider(config)`.

`metadata.json` schema updated to `schema_version: "4.0"`. New fields added:
`provider`, `character`, and `schema_version`. Directory scaffolding created for
`characters/` and `environments/` — groundwork only; no orchestration reads from
these in Phase 4.

Continue mode UX improved: no-argument listing, partial/fuzzy name resolution,
error suggestions on no-match.

---

## Phase 4.5 — Diagnostic Infrastructure

**Status:** In progress.

**Scope boundary:** This phase is observational infrastructure only. No adaptive
orchestration behavior is added. No drift is auto-scored unless trivially derivable.
The goal is to make the metadata *capable of holding* human observations, benchmark
tags, and risk signals — so that Phase 5 orchestration has a well-formed signal layer
to act on.

---

### 4.5.1 Conceptual Distinction: Drift Observations vs. Source Risk Tags

These are two different kinds of information with different timing and different roles.

**Source risk tags** are *pre-generation* signals. They describe characteristics of
the source image that are known to elevate the probability of specific drift types.
They are extracted during profile analysis, before any generation occurs. They do not
record what happened — they record what was likely to happen.

**Drift observations** are *post-generation* outcomes. They record what actually
happened to a specific generated frame. They are written after generation, either
by a human annotator reviewing the output or (in future phases) by automated scoring.
They are attached to individual frames, not to the pack or source.

`material_interaction_stress` appears in both places because it plays two roles:

- As a **source risk tag**: water, glass, reflections, translucent fabric, and wet
  skin/fabric in the source image are pre-generation signals that the renderer will
  be under material complexity stress. These are recorded at profile time.
- As a **drift observation type**: when material complexity is the proximate cause of
  a failed or degraded frame, it is recorded as a drift observation on that frame.
  This distinguishes "the source had water in it" (risk tag) from "this frame failed
  *because* of water/material interaction" (observation).

---

### 4.5.2 Drift Observation Taxonomy

Each entry below defines a drift type, the failure mode it describes, and the
corrective path it implies for Phase 5 orchestration. The corrective path is the
reason categories are kept distinct: conflating categories would produce ambiguous
signal that maps to the wrong corrective strategy.

#### `identity_drift`

The rendered subject's face, likeness, or recognizable identity has changed relative
to the source. Includes: face structure, eye shape, apparent age, expression register,
and any feature that makes the subject recognizable.

**Corrective path:** Stronger identity anchor in prompt; tighter crop to reduce
background noise competing with identity; identity reference images; provider routing
to models with stronger identity preservation.

**Eye degradation — a specific subset of identity drift:** Gaze incoherence, eyelid
asymmetry, emotional ambiguity, and iris instability are frequently observed within
identity_drift but have distinct conditions governing their occurrence.

Conditions that *increase* eye failure: static poses, frontal symmetry, emotional
neutrality. These are the conditions the "identity lock portrait" slot type currently
produces by design — which makes tight portrait slots the highest-failure configuration
for eye coherence despite being the most obvious choice for identity anchoring.

Conditions that *reduce* eye failure: movement cues, dynamic action, candid framing,
off-axis composition. The renderer appears to lean on motion context as a resolution
for the structural ambiguity in eye rendering. This has direct implications for slot
sequencing: if identity lock is the priority, a dynamic or candid slot may outperform
a static frontal portrait slot on the metric that matters most.

---

#### `body_drift`

Body geometry has changed relative to the source. Includes: limb proportions, torso
and hip shape, shoulder width, pose anatomy. Distinct from `identity_drift`, which
is face/likeness only.

**Corrective path:** Reduce full-body camera framing aggression; body reference
images; explicit pose constraint language in prompt.

---

#### `semantic_environment_drift`

The *location class* has changed. The renderer has migrated the scene to a different
type of environment than the source. Example: natural swim-hole → luxury resort pool;
lakefront → urban doorway; outdoor greenery → studio interior.

This is not about geometric inconsistency within a location — it is about the
renderer choosing the wrong location type entirely.

**Corrective path:** Environment class counter-anchoring in prompt (explicitly name
and reinforce the correct location type); suppression prompts (explicitly exclude the
migrated class); environment reference images when available.

---

#### `geometric_topology_drift`

The location class is correct but the *spatial logic* of the environment has become
inconsistent or impossible. Examples: impossible railing geometry, inconsistent
balcony depth, altered room layout, staircase that leads nowhere. The renderer knows
it is on a balcony — but the balcony's geometry has drifted.

This is distinct from `semantic_environment_drift`. The corrective paths differ:
prompt-based environment anchoring can address class migration; it has limited leverage
on spatial coherence failures.

**Corrective path:** Environment reference images (multi-angle); multi-view provider
if available; accept limited prompt-side leverage; flag for human review when severe.

---

#### `material_interaction_stress`

Material complexity is the proximate cause of frame degradation or failure. Includes:
water physics (ripples, reflections, underwater distortion), glass/mirror reflections,
translucent fabric behavior, wet skin or fabric microdetail overload, submerged
anatomy, caustic light patterns.

Note: This type is also a *source risk tag* (see §4.5.3). As a drift observation, it
records that material complexity *caused* this specific frame to fail or degrade —
not merely that material complexity was present.

**Corrective path:** Reduce immersive material framing; increase subject-to-environment
ratio; material-specific prompt anchors; accept higher failure rate for multi-physics
source images and route to retry or human review.

---

#### `realism_amplification`

The subject and scene remain aesthetically recognizable but the *strength* of realism
has been dialed up. The renderer has intensified physical detail: freckles, pores,
redness, skin texture, wet-skin microdetail, documentary imperfection. The aesthetic
*philosophy* has not changed — the philosophical register (editorial, commercial, etc.)
is the same — but the detail density has increased.

This is distinct from `aesthetic_recasting`, which is a change in aesthetic philosophy,
not a change in detail strength within a consistent philosophy.

**Corrective path:** Realism strength control parameters; explicit skin texture
preservation language; aesthetic register locking (name the desired realism level
explicitly in the prompt).

---

#### `aesthetic_recasting`

The aesthetic *philosophy* of the image has shifted. The subject and environment may
be geometrically correct, but the cinematic grammar has changed: indie documentary →
luxury commercial; editorial beauty → glamour; clean lifestyle → gritty realism;
influencer polish → raw naturalism. The renderer has adopted a different visual
language for interpreting the scene.

This is distinct from `realism_amplification`, which is a detail-strength shift within
a consistent philosophy.

**Corrective path:** Style anchor in prompt (name the target aesthetic philosophy
explicitly); aesthetic treatment profile in character/environment metadata; provider
routing or style-model selection when philosophies diverge significantly.

---

#### `prop_recurrence_or_mutation`

Props from the source image have persisted incorrectly or mutated across frames.
Includes: unwanted prop recurrence (a phone, cup, or towel from the source reappears
when it should not), prop mutation (the same object changes shape, color, or type),
object persistence errors where props are carried over when they should be absent.

**Corrective path:** Explicit prop suppression in prompt; prop allowlist/denylist
(suppress specific objects by name); note that generator.py already includes a
"Props and objects may change between frames" instruction — this handles mild cases;
severe recurrence may require stronger suppression language.

---

#### `wardrobe_drift`

Garment details have changed relative to the source. Includes: color shift, fit
change, fabric behavior inconsistency, print or design detail loss, material texture
change. Particularly significant for product/fashion shoots where wardrobe is the
subject of the content.

**Corrective path:** Wardrobe anchor in prompt (explicit garment description); product
reference images; mockup anchor technique for specific garment pieces.

---

#### `render_artifact`

Hard rendering failure. The frame contains obvious generation defects that make it
unusable regardless of semantic content. Includes: black or near-black frames, severely
malformed hands or anatomy, duplicated limbs, broken or asymmetric eyes, extreme
image defects, impossible geometry at the anatomical level.

Note: black frames are currently caught at the image validity check layer
(`blocked_brightness_threshold`) and moved to `failed/`. Subtler render artifacts
(malformed hands, broken eyes) require human review.

**Corrective path:** Automatic retry; provider fallback; frame rejection and slot
re-generation; human review flag.

---

#### `motion_collapse` *(candidate — under active evaluation)*

The renderer receives a dynamic or energetic prompt instruction but produces a static
editorial still regardless. Dancing collapses to a posed portrait. Running collapses
to a standing figure. Spontaneous candid action collapses to a symmetrical,
contemplative composition. The output is technically clean — no rendering artifact —
but the dynamic state the slot requested was not rendered.

This is distinct from `body_drift` (which involves geometric changes to body
proportions) and from `render_artifact` (which involves hard defects). Motion
collapse is a *prompt non-compliance failure*: the renderer interprets a dynamic
instruction through the lens of a dominant static-editorial prior and produces
the prior's preferred output instead of the requested state.

The failure correlates with prompt vocabulary: editorial trigger words ("cinematic,"
"editorial," "authentic lifestyle photography") appear to activate the static-portrait
prior strongly enough to override dynamic pose instructions. This connection is a
benchmark hypothesis under active investigation (see: Vocabulary Isolation Test).

**Why it is a candidate rather than confirmed:** The causal mechanism (vocabulary
→ prior activation → motion collapse) has not yet been isolated in a controlled
experiment. The category is recorded here as stable enough to observe and annotate
but not yet stable enough to drive corrective action design.

**Corrective path (provisional):** Shift prompt vocabulary away from editorial
registers toward candid/documentary registers; use action-specific language that
cannot be resolved by a static pose ("mid-stride," "caught turning," "hand still
in motion"); avoid symmetric and frontal composition requests when dynamic output
is the goal.

---

### 4.5.2a Severity — Semantic and Future Numeric Equivalents

Severity values are intentionally semantic for Phase 4.5 human annotation. Future Phase
5 orchestration will need to weight and compare severity values mathematically. The
numeric equivalents below are defined now to prevent ambiguity when that mapping is
needed — they are not stored yet.

| Semantic value | Future numeric equivalent | Meaning |
|---|---|---|
| `none` | 0 | No meaningful drift — frame is clean |
| `low` | 1 | Drift is present but does not meaningfully degrade the frame |
| `medium` | 2 | Drift is visible and may reduce frame usability |
| `high` | 3 | Drift significantly degrades the frame; human review warranted |
| `fatal` | 4 | Frame is unusable; reject and retry |

When Phase 5 adds weighted corrective action selection, `severity` numeric values will
be read from this mapping. Do not invent a different scale — this is the canonical one.

---

### 4.5.3 Source Risk Tags

Source risk tags are pre-generation signals extracted from the source image during
profile analysis. They describe visual characteristics that are known to elevate the
probability of specific drift types. They are stored on the pack, not per frame.

Risk tags do not predict specific outcomes — they record elevated risk. A source image
with `water` and `full_body` tags will not necessarily produce `body_drift` or
`material_interaction_stress` observations, but the probability is higher.

**Defined tags:**

| Tag | Elevated risk for |
|---|---|
| `water` | `material_interaction_stress`, `semantic_environment_drift` |
| `glass` | `material_interaction_stress`, `geometric_topology_drift` |
| `mirrors` | `material_interaction_stress`, `geometric_topology_drift` |
| `translucent_fabric` | `material_interaction_stress`, `wardrobe_drift` |
| `wet_skin` | `material_interaction_stress`, `realism_amplification` |
| `full_body` | `body_drift` |
| `low_light` | `render_artifact`, `identity_drift` |
| `crowded_scene` | `semantic_environment_drift`, `geometric_topology_drift` |
| `text_or_logo` | `render_artifact`, `prop_recurrence_or_mutation` |

---

### 4.5.4 Material Complexity Estimate

A single scalar estimate of the total material rendering load in the source image.
Derived from source risk tags and shoot profile. Used as a pack-level signal for
expected render difficulty.

| Value | Meaning |
|---|---|
| `none` | No significant material rendering complexity |
| `surface` | Simple surface reflections or texture (e.g. denim, matte skin) |
| `immersive` | Single complex material dominating the scene (e.g. water surface, sheer fabric) |
| `multi_physics` | Multiple interacting complex materials (e.g. underwater scene with wet skin, caustics, and translucent fabric simultaneously) |

---

### 4.5.5 Compound Stress (Pack-Level)

Some packs fail not because a single drift axis overwhelms the continuity budget, but
because multiple risk axes activate simultaneously and compound. A source with water +
full-body framing + wide outdoor environment activates material_interaction_stress +
body_drift risk + semantic/topology drift risk concurrently. No single axis would
necessarily cause failure, but together they do.

`compound_stress` is a pack-level flag that records when multiple high-risk axes were
simultaneously active. It does not trigger any automated behavior in Phase 4.5 — it
records the signal for Phase 5 to act on.

`active_risk_axes` is a list of the distinct drift types that had elevated risk signals
for this pack (derived from source risk tags and material complexity).

Phase 5 orchestration will use these fields to apply compounding-aware corrective
strategies — for example, reducing framing aggression and simplifying the environment
prompt simultaneously when compound stress is detected, rather than applying single-axis
corrections one at a time.

---

### 4.5.6 Benchmark Category

An optional label associating a pack with a controlled benchmark category. Used to
group packs for comparative analysis rather than isolated review. Examples:

- `base_case` — standard indoor/outdoor lifestyle, low material complexity, medium crop
- `water_surface` — water present but not immersive
- `water_immersive` — underwater or heavily immersive water
- `wet_skin` — wet skin/fabric as primary material stress
- `full_body_outdoor` — full-body framing in outdoor environment
- `wardrobe_product` — garment or product is the primary subject
- `low_light` — interior or night source with challenging illumination
- `multi_physics` — multiple complex material interactions

Categories are user-defined and not an exhaustive enum. New categories may be added
as benchmark runs reveal new stress axes.

---

### 4.5.7 Scope Boundary

Phase 4.5 adds the observational *capacity* to record the information described above.
It does not add:

- Automated drift detection or scoring
- Adaptive orchestration behavior based on drift observations
- Provider routing triggered by risk tags
- Retry logic tied to drift type

All of these are Phase 5 primitives. The Phase 4.5 schema exists so that Phase 5 has
a well-formed signal layer to consume. Build the instrument before building the
adaptation.

Human observation and annotation is the expected workflow for Phase 4.5. The schema
is designed to be readable and writable by a person reviewing generated images, not
only by automated tooling.

---

## Empirical Finding: Semantic Role Hierarchy

**Status:** Observed and stable. This section records discovered renderer behavior,
not a designed feature. It was not built in — it emerged from testing across source
image types and is now stable enough to treat as a foundational characteristic of
how the renderer semantically parses input.

---

### The Core Observation

The renderer does not treat all image content as equivalent. It appears to organize
the elements of a scene into a hierarchy of semantic importance and applies different
levels of continuity commitment to each layer. Higher-tier elements are held more
stable across frames; lower-tier elements are treated as semantically expendable.

This is what explains the otherwise puzzling asymmetry in drift behavior: why props
mutate freely while terrain class persists; why illustration can function as either
a world or a label depending on context; why environment topology survives extreme
composition changes while object details do not.

The hierarchy is an inferred model of observed behavior, not a documented internal
architecture. It should be updated as new evidence accumulates.

---

### The Eight-Layer Model

| Tier | Semantic role | Continuity commitment | Drift sensitivity |
|---|---|---|---|
| 1 | World type | Very high | Lowest — world rarely changes class |
| 2 | Identity anchor | High | Low for strong anchors; collapses quickly when weak |
| 3 | Environment topology | High | Spatial logic preserved within class |
| 4 | Cinematic framing | Medium | Responds to slot grammar |
| 5 | Emotional register | Medium | Mood persists but softens across frames |
| 6 | Surface graphics | Low-medium | Stays confined to surface when context is clear |
| 7 | Props and objects | Low | Freely mutated; suppression prompts required to hold |
| 8 | Small object continuity | Very low | Essentially free — treat as random |

The practical implication: drift observations in the taxonomy are best understood
by which tier was violated. A `semantic_environment_drift` is a tier-1 failure. A
`prop_recurrence_or_mutation` is a tier-7 failure. They require different corrective
strategies and have different severity expectations.

---

### Anchor Classes

Beyond the tier hierarchy, the renderer appears to distinguish between different
*types* of semantic anchors — the elements that function as the organizing principle
around which the rest of the scene is completed.

The anchor class of the source image governs which inference mode the renderer
enters. Getting the anchor class wrong produces systematic, predictable drift.

**Defined anchor classes:**

`world_anchor` — The source image is interpreted as a definition of the world
itself. The renderer treats all visual elements as world-constitutive, not
decorative. Illustration and symbolic imagery often activates this class. The
renderer expands, transforms, and inhabits the world rather than copying it.
Example: a mushroom skull illustration, a symbolic poster character.

`identity_anchor` — The source image is organized around a specific human subject.
The renderer treats facial identity, body geometry, and wardrobe as high-continuity
commitments. Environmental elements are secondary. Portrait photography and close
editorial crops typically activate this class.

`environment_anchor` — The source image is organized around a place rather than a
person. The renderer prioritizes terrain class, spatial topology, and environmental
mood. Subjects may emerge or shift; the environment stays. Landscape and
architecture photography often activates this class.

`product_anchor` — The source image is organized around a physical object whose
identity must be preserved. The renderer treats the product as the continuity
commitment and generates lifestyle context around it. Product photography and
flat-lay compositions typically activate this class.

`surface_anchor` — The source image contains graphic design or illustration that
is attached to a real object rather than defining a world. The renderer preserves
the photographic reality of the scene and confines the graphic to its surface role.
Example: a whiskey bottle label — the illustration stays on the label; the scene
is interpreted as real-world product lifestyle photography.

`graphic_anchor` — The source image is primarily illustration or graphic design
that does not carry strong photographic world-definition. The renderer may interpret
it as both world-defining and surface-applied depending on layout density and
context cues. The most ambiguous class; most prone to unexpected prior activation.

`embedded_illustration_anchor` — Illustration that is structurally embedded in a
photographic context (a poster on a wall, a tattoo, printed fabric). The renderer
correctly identifies the illustration as content-within-content rather than as the
world itself.

---

### The Illustration/World/Surface Distinction

The most architecturally important observation from testing. The renderer makes a
sophisticated distinction between:

**Illustration as World** — When illustration occupies the full frame and is not
contextualized by photographic elements, the renderer interprets it as a definition
of reality. It expands into the implied world, treats characters as world inhabitants,
generates environmental continuity from symbolic cues. The outputs feel like
inhabiting a fictional universe.

**Illustration as Surface Graphic** — When illustration is contextualized as
attached to a real object (a label, a print, a poster), the renderer preserves the
photographic reality of the scene and treats the illustration as content applied to
a surface. The photographic world is the world; the illustration is a detail within
it.

The mechanism that governs which interpretation wins is not fully understood, but
appears to involve: frame coverage (full-frame vs cropped element), photographic
context presence, object recognition (bottle, packaging, wall), and layout density.

This distinction is likely an emergent property of training data organization —
the model has seen vastly more product photography and lifestyle editorial than
world-defining illustration, and applies different prior regimes accordingly.

**Phase 5 implication:** Anchor class should be estimated during profile extraction
and used to constrain prompt strategy. A `world_anchor` source requires different
environment handling than a `product_anchor` source, even if the surface-level
generation prompt looks similar.

---

### Identity Averaging Under Weak Anchors

When the identity anchor is weak — abstract illustration conversions, multi-person
images, non-human sources, or heavily cropped sources where facial identity is
ambiguous — the renderer collapses toward statistical editorial archetypes. Faces
become attractive but generic. Identity specificity is replaced by what appears to
be a weighted average of the model's training distribution of editorial human subjects.

This is not a bug — it is the model's best-effort completion behavior under
insufficient identity constraint. The corrective path is stronger identity anchoring
(tighter crop to face, identity reference images, explicit facial description in
prompt) not retry.

The identity averaging behavior is also what makes non-human sources generate
protagonists: the renderer applies the `identity_anchor` expectations of the
variation slot grammar to a source that has no identity to anchor to, and
synthesizes one from its editorial priors.

**Silhouette memory — a refinement of the identity anchor mechanism:**

Identity continuity is not primarily maintained through facial geometry. The renderer
appears to rely more heavily on *silhouette memory* — the overall shape, profile, and
accessory structure of the subject — than on precise facial feature matching.

Observed: subjects with hats, strong or unusual hairstyles, layered accessories, or
distinctive silhouettes maintain identity continuity significantly better across frames
than subjects whose only identity differentiator is facial geometry. Wardrobe with
strong visual signature (unusual color, distinct cut, prominent print) functions as
a secondary identity scaffold.

Practical implication: the current prompt strategy of anchoring identity through
detailed facial description (hair, skin tone, face structure) may be less effective
than anchoring through silhouette and accessory description. A subject with a
distinctive hat is more trackable across frames than a subject with precisely
described cheekbones.

**Phase 5 implication:** The shoot profile extraction should consider extracting
silhouette-defining characteristics (hat, distinctive hairstyle profile, layered
accessories, strong garment shape) as a dedicated identity scaffolding field, given
that these may be more effective identity anchors than fine facial geometry
descriptions.

---

## Empirical Finding: Prompt Pressure and Vocabulary Bias

**Status:** Observed across multiple sessions. Causal mechanism is a hypothesis
under active benchmark investigation. The vocabulary correlation is stable; whether
vocabulary is the *cause* of the observed failure modes (versus a correlate) is
the question the Vocabulary Isolation benchmark is designed to answer.

Do not modify `generator.py` prompt language on the basis of this section alone.
The benchmark result determines whether a patch is warranted.

---

### The Observation

Specific vocabulary in the generation prompt consistently correlates with a cluster
of failure modes: static outputs despite dynamic instructions, identity averaging,
aesthetic over-normalization, contemplative stasis, and compositional symmetry
regardless of what the slot requested.

The vocabulary that correlates with these failures includes words the current
prompt template uses in every generation:

> "cinematic," "serene," "introspective," "authentic," "editorial,"
> "lifestyle photography," "Instagram editorial quality," "cinematic realism"

These words appear to activate a strong static-editorial prior in the renderer —
a prior that reflects the dominant aesthetic character of the model's training data
for high-quality human photography. The prior is powerful enough to override slot
instructions for dynamic poses, candid framing, and spontaneous movement.

---

### The Mechanism (Hypothesis)

The renderer's training distribution for "cinematic lifestyle photography" is
heavily weighted toward: still subjects, symmetrical composition, contemplative
expression, soft-focus backgrounds, neutral-to-positive emotional register,
frontal or near-frontal framing.

When the prompt activates this aesthetic register, the renderer interprets every
subsequent instruction through that prior's lens. A "full body dynamic pose" becomes
"full body elegant stance." "Candid movement" becomes "natural relaxed posture."
The slot's intent is not overridden by a wrong reading of the instruction —
it is overridden by the aesthetic prior being strong enough to *resolve* ambiguous
instructions toward its preferred output.

The editorial vocabulary bias is not a hallucination — it is the renderer performing
exactly as trained, resolving the generation toward the most statistically confident
version of the requested aesthetic register.

---

### The Vocabulary Mapping

| Trigger vocabulary | Observed behavioral pull |
|---|---|
| "cinematic" | Stillness, dramatic pose, backlit symmetry |
| "serene" | Static subject, neutral expression, minimal motion |
| "introspective" | Gaze-away, contemplative, frontal symmetry |
| "authentic" | Posed-as-candid, controlled warmth, editorial stillness |
| "editorial" | Symmetry, fashion-still conventions, reduced spontaneity |
| "lifestyle photography" | Pinterest-adjacent composition, aspirational stasis |
| "Instagram editorial quality" | High-polish static, influencer-pose conventions |
| "cinematic realism" | Film-still grammar, single-moment capture, no motion blur |

Stripped/documentary vocabulary that does *not* appear to activate the same prior:

> "candid," "snapshot," "caught mid-motion," "documentary," "unposed,"
> "spontaneous," "real moment," "reportage," "photojournalism register"

Whether switching from trigger vocabulary to stripped vocabulary produces
systematically different outputs is the benchmark hypothesis.

---

### Why This Is Architecturally Important

If confirmed, the vocabulary bias means the current generation prompt is
simultaneously describing what we want and activating a prior that overrides
part of what we want. The prompt is working against itself: it specifies dynamic
framing slots and then uses vocabulary that resolves those slots toward static
editorial stills.

This also implies the vocabulary bias may be a significant contributor to:
- `motion_collapse` — dynamic instructions resolved to static editorial
- `identity_drift` (identity averaging subtype) — editorial aesthetic
  converging subjects toward archetypes
- `aesthetic_recasting` — vocabulary pulling style away from source-appropriate
  register toward editorial-beauty norms

If the benchmark confirms the causal connection, the patch to `generator.py` is
straightforward: replace the trigger vocabulary with a register that does not
activate the static-editorial prior. But the benchmark must come first.

---

### Hypothesis: Continuity Stabilizer vs Realism Activator

**Status:** Hypothesis-level. Derived from vocabulary bias observations. Not yet
empirically confirmed. Explicitly conditional on vocabulary isolation benchmark
results.

Editorial vocabulary and documentary vocabulary are not opposite ends of a single
aesthetic dimension — they appear to exert different functional pressures on the
renderer simultaneously:

- **Editorial vocabulary** may function as a *continuity stabilizer*: activating
  priors that hold compositional coherence, identity registration, and aesthetic
  consistency across frames — at the cost of motion realization and entropy
  preservation.

- **Documentary vocabulary** may function as a *realism activator*: activating
  priors that increase transitional-state rendering, observer plausibility, and
  environmental entropy — potentially at some cost to compositional coherence
  and aesthetic consistency.

If this distinction holds, the two vocabulary registers are competing optimization
pressures rather than a correctable vocabulary error. Switching from editorial to
documentary vocabulary would not simply improve outputs — it would trade certain
qualities for others, and the correct vocabulary mix would depend on which
continuity properties matter most for a given source and narrative mode.

This is the architectural hypothesis that makes the vocabulary benchmark more
interesting than a simple "which words are better" test. The benchmark may reveal
a genuine tradeoff, not a dominant strategy.

**Null condition — framework-limitation commitment:**

If the vocabulary isolation benchmark returns null or indistinguishable results,
the continuity stabilizer / realism activator distinction may remain descriptively
useful but cannot continue to be treated as evidence of a vocabulary-level renderer
seam. The distinction would require regrounding at another system layer (base prompt
template, conditioning format, prior activation structure) before further
architectural weight is assigned.

This constraint is intentional. Without it, a null result at the variation-vocabulary
level could be indefinitely absorbed by relocating the mechanism to successively
deeper layers while the framework remains formally intact. The benchmark must be
capable of inflicting real conceptual cost — not only redirecting experimentation —
or it functions as operational null handling only, not conceptual null handling.

---

### Benchmark Hypothesis: Vocabulary Isolation Test

**Hypothesis:** Replacing editorial trigger vocabulary in the generation prompt
with candid/documentary vocabulary, while holding all other variables constant,
will produce outputs with measurably higher motion realization, lower identity
averaging, and greater compositional diversity.

**Isolation protocol:** Hold constant across both runs:
- Source image (identical)
- Shoot profile (identical, no re-extraction)
- Slot sequence (identical variation file, identical slot order)
- Provider, model, generation settings (identical)
- Count (identical)

Variable across runs:
- Aesthetic vocabulary in the variation slot `aesthetic_modifier` field
  - Run A: current editorial vocabulary (`--benchmark vocab_editorial`)
  - Run B: stripped candid vocabulary (`--benchmark vocab_candid`)

*Note: the base prompt template in `generator.py` cannot be varied without
modifying the file. This benchmark tests variation-level vocabulary effects.
A positive result in Run B warrants a second experiment isolating the base
prompt vocabulary separately.*

**Observations to record (using the review template):**
- Overall result per frame (Excellent / Good / Mixed / Failed)
- `motion_collapse` incidence rate across both runs
- Identity averaging severity (identity_drift)
- Eye coherence quality
- Compositional symmetry (qualitative)
- Whether dynamic slot instructions were realized or collapsed
- Aesthetic register of outputs (editorial-still vs candid-dynamic)

**Decision rule:**
- If Run B produces materially lower `motion_collapse` incidence and higher
  dynamic realization: patch `generator.py` base prompt vocabulary
- If runs are indistinguishable: the base prompt vocabulary is not the primary
  driver; investigate slot prompt language and render parameter effects instead
- If Run B produces worse identity continuity alongside better motion: the
  tradeoff must be evaluated before patching

**Benchmark category tags:** `vocab_editorial` (Run A), `vocab_candid` (Run B)

---

## Benchmark Results: Vocabulary Isolation A/B

**Sources run:** `cardoor-1` (subject leaning on car door exterior, graphic tee,
denim shorts, teal-tipped hair), `inside-car-2` (same subject seated in vintage
vehicle interior, floral two-piece set, golden hour window light).

**Run structure note:** Two distinct source images were each run once under both
vocabulary conditions (editorial and candid), yielding four packs total. The
full protocol specified a single source run twice in each condition (A1, B1, A2,
B2) to confirm patterns across renderer variance. The abbreviated structure provides
cross-source signal but not within-source replication. All findings below are
therefore more tentative than a full protocol run would support.

---

### Primary Hypothesis Result: NULL

**Hypothesis tested:** Candid/documentary vocabulary in the `aesthetic_modifier`
fields would produce materially lower motion collapse incidence, higher dynamic
pose realization, and greater compositional diversity than editorial vocabulary.

**Result:** Not confirmed.

Both vocabulary conditions produced equivalent motion collapse across both sources.
No frame in either run realized dynamic slot instructions. Slot 3 (Full Body
Environmental) and Slot 4 (Extreme Wide Environmental) collapsed to medium-body
standing portraits in both conditions. The renderer resolved all outputs as static
poses — compositionally settled, subject-facing, editorially conventional — with
no observable difference attributable to vocabulary register.

Identity drift was also equivalent across conditions. Teal hair silhouette functioned
as a strong identity anchor in both vocabulary conditions. No vocabulary-driven
difference in identity averaging or eye coherence was observed.

**Conceptual cost (applied per null condition commitment):**

The continuity stabilizer / realism activator distinction loses its standing as a
vocabulary-level motion mechanism. "Documentary vocabulary increases motion
realization" is downgraded from tentative mechanism to unconfirmed. The distinction
may survive at another system layer but cannot be reasserted at vocabulary level
without new evidence at that level.

The motion collapse mechanism is not located in the variation-file vocabulary.
It is located deeper — most likely in the base prompt template, the slot structure,
or the renderer's latent composition priors. This is the Branch 2 implication from
the pre-specified decision rule: design a base-prompt isolation test. Do not patch
`generator.py` based on this result.

---

### Secondary Finding: Environmental Anchor Persistence

**Status:** Observation-level. Single source-pair (inside-car-2). Not replicated.
Requires a dedicated environmental persistence benchmark before mechanism claims.

The clearest behavioral difference between vocabulary conditions appeared in the
preservation of a specific interior environment — the vehicle interior from
`inside-car-2` — and was not predicted by the primary hypothesis.

**Editorial run (inside-car-2):** 0 of 4 frames preserved the car interior.
The renderer abandoned the interior environment immediately in frame 01, placing
the subject outdoors. All four frames showed complete semantic environment drift:
open field, desert exterior, outdoor pergola structure, open desert landscape.

**Candid run (inside-car-2):** 2 of 4 frames preserved the car interior, with
progressive and spatially coherent drift in the subsequent frames. Frame 01:
interior fully preserved (leather seat, van window, golden hour light through
glass). Frame 02: interior preserved, subject arm on seat back, gaze toward window
— a distinctly observer-present composition. Frame 03: transitioned to a building
interior with car/seat elements visible in the background, a related spatial
migration rather than class abandonment. Frame 04: exterior environment.

**The pattern:** The candid run did not prevent ultimate semantic drift — the
subject reached outdoor environments by frame 4 in both conditions. But the
candid run produced coherent transitional drift rather than immediate abandonment.

This is a meaningful behavioral distinction:

> The environment did not preserve. It decayed coherently.

That is a different pattern from binary preservation vs. abandonment. If it
replicates, it implies documentary vocabulary may delay or moderate semantic
environment drift rather than prevent it — extending the coherent continuity
window without holding the environment indefinitely.

**cardoor-1 secondary observation:** Candid run frame 02 retained the physical
car in the background; editorial run frame 02 did not. A smaller version of the
same pattern across a simpler source.

**Wardrobe continuity secondary observation:** Editorial run (inside-car-2)
showed wardrobe drift across the sequence — the floral two-piece migrated to a
midi skirt (frame 3) and a mini skirt variant (frame 4). Candid run maintained
the two-piece through frame 3. Both conditions drifted by frame 4. A smaller
version of the environmental persistence pattern, applied to wardrobe.

---

### What the Benchmark Resolved

**Eliminated:** Variation-file vocabulary as the driver of motion collapse.
The search space for the motion collapse mechanism narrows to: base prompt
template, slot structure, and/or latent composition priors activated by the
renderer's training distribution. These operate at a level below variation-file
vocabulary.

**Narrowed:** The continuity stabilizer / realism activator distinction is not
a vocabulary-level motion mechanism. Whether it operates through environmental
persistence channels (suggested by the secondary finding) or at another level
entirely requires a dedicated test.

**New observation (not promoted):** Documentary vocabulary may extend
environmental anchor retention in specific-context sources (interiors, defined
locations). The mechanism is unknown. The finding is based on one source pair.
A dedicated environmental anchor persistence benchmark is warranted.

**Validated:** The governance structure. The benchmark produced a real null,
the null cost the framework something specific, and the reinterpretation was
constrained to the newly observed signal rather than widening the original claim.
The framework changed shape under evidence rather than metabolizing the result.

---

### Next Experiment

**Target:** Base-prompt isolation test. *(Staged after second-source environmental
persistence replication — see Benchmark Results: Environmental Persistence A/B.)*

**Rationale:** The vocabulary benchmark eliminated variation-file vocabulary as
the motion collapse driver. Per Branch 2 of the pre-specified decision rule, the
next isolation layer is the base prompt template in `generator.py`. This test
cannot be run without modifying `generator.py`, which requires documenting the
rationale in EVOLUTION.md before touching the code.

The base prompt currently contains editorial register language structurally
identical to the variation-file trigger vocabulary. If motion collapse is driven
by the base prompt, a candid/documentary base prompt should produce materially
different motion realization while the variation files are held constant.

**Staged order (updated after environmental persistence A/B run 1 complete):**
1. ~~Environmental anchor persistence benchmark — replicate the interior
   environment finding across a new source with a defined interior context.~~ ✓ Run 1 complete. See Benchmark Results: Environmental Persistence A/B.
2. Second-source replication — run the environmental persistence benchmark on a
   new tightly bounded interior source to test whether the saturation-specific
   vocabulary effect generalizes beyond the record-browse source.
3. Base-prompt isolation test — design and document rationale here before
   modifying any code.

**Benchmark legibility condition — source selection prerequisite:**

This vocabulary benchmark only became discriminative on the `inside-car-2` source,
not the `cardoor-1` source. The structural reason is important to carry forward.

`cardoor-1` (exterior, car as prop) lives inside a broad latent semantic
neighborhood: roadside, parking lot, suburban exterior, field, gas station. The
renderer can migrate freely among these states while still producing spatially
"related" outputs. Drift does not register as a continuity failure because the
semantic class is loosely bounded — many adjacent states are plausible completions.

`inside-car-2` (enclosed vehicle interior) imposed tightly bounded topological
constraints: spatial enclosure, specific window positions, seat geometry, distinctive
golden-hour-through-glass light quality. This made the renderer's behavior visible —
specifically, the distinction between abrupt semantic abandonment (editorial run:
0/4 frames preserved) and progressive contextual decay (candid run: 2/4 preserved
with coherent intermediate states) became an observable property rather than
an aesthetic variation.

**The implication for benchmark design:**

An environmental anchor persistence benchmark is invalid unless the source
environment is a tightly bounded topological space rather than a loosely bounded
semantic class. Outdoor sources, generic interiors, and ambiguous spatial contexts
collapse the behavioral distinction the benchmark is designed to measure: the
renderer's free-floating migration within a broad latent neighborhood looks
indistinguishable from genuine persistence until a spatially constrained source
forces the choice.

**Required source characteristics for this benchmark:**

- Enclosed or strongly bounded spatial topology (interior, architectural space,
  defined outdoor structure)
- Distinctive environmental elements that cannot be plausibly migrated to generic
  adjacent states (specific window geometry, furniture arrangement, lighting source)
- Camera position constrained by the space (not freely repositionable)
- Semantic neighborhood narrow enough that environment class migration is visible
  as a discontinuity, not merely a variation

**Framing note — continuity pressure, not binary preservation:**

The renderer does not preserve or abandon environments categorically. It appears
to maintain varying continuity pressure depending on: environmental specificity,
enclosure strength, semantic ambiguity of the source, and breadth of the latent
neighborhood the source activates.

This remains observation-level. The claim is not:
> "enclosed spaces activate candid persistence."

The claim is:
> "enclosed spaces may be necessary conditions for observing the
>  abrupt-abandonment vs progressive-decay distinction at all."

That is a benchmark legibility condition, not a mechanism claim. Carrying the
source selection prerequisite forward prevents future benchmarks from returning
indeterminate results and misinterpreting the null as evidence against the
environmental persistence hypothesis.

---

## Architectural Direction: Narrative Orchestration

**Status:** Direction, not implementation. This section records an architectural
target derived from empirical observations. It is epistemically distinct from the
Semantic Role Hierarchy section above, which records what the renderer demonstrably
does. This section records what the orchestration system should be designed to do
in response to those renderer characteristics.

Nothing in this section is implemented. The goal is to capture the conceptual model
precisely before implementation drifts ahead of it and the distinctions blur back
into vague intuition.

---

### The Core Insight

The renderer is not generating variations of a source image. It is attempting to
complete implied cinematic world-states from the conditioning structure it receives.
It infers who the subject is, what world they inhabit, what happened before the
frame, and what happens next — and it attempts to generate frames that are
internally coherent with those inferences.

The contact sheet experiments made this visible. When the renderer received a
contact sheet, the outputs suddenly became compositionally adventurous, emotionally
coherent, and sequential in a way that single-image prompting did not produce. Not
because the contact sheet provided more narrative information — it provided the same
information in a different format. The format itself activated a different inference
mode: the renderer's learned priors around editorial sequences, lookbooks, and
cinematic storyboards, which carry much stronger assumptions about narrative
continuity and compositional variety than single-image portrait priors.

This is the foundational insight for narrative orchestration: **format activates
prior regimes**. The orchestration layer's job is not to write narratives. It is to
compose conditioning structures that activate the prior regime appropriate to the
source material and the desired output character.

---

### Director's Brief, Not Script

The narrative art direction layer should behave like a **creative director setting
the conditions for inference**, not a screenwriter handing the renderer a narrative
to illustrate.

The distinction is not cosmetic. If the orchestration layer explicitly scripts a
narrative ("frame 1: subject arrives; frame 2: she looks at the horizon; frame 3:
close on her hands") it replaces the renderer's world-completion drive with
illustration of a pre-determined story. The emergence collapses. The outputs become
competent but mechanical.

If instead the orchestration layer composes a director's brief — establishing the
anchor class, activating the correct prior regime, selecting cinematic primitives
that open the right narrative possibility space, setting continuity tolerances, and
then handing control to the renderer — the world-completion drive is preserved and
directed, not suppressed.

The renderer completes the implied world. The orchestration layer shapes the
conditions under which completion happens.

---

### Design Law: Preserve Emergence

**Every orchestration feature should be evaluated against this criterion:**

> Does this constraint steer emergence, or does it replace it?

Steering emergence means shaping the possibility space — activating the right prior
regime, selecting appropriate slot primitives, setting continuity tolerances — while
leaving the renderer's world-completion drive intact. Replacing emergence means
specifying outcomes deterministically, eliminating the variance that produces
cinematically alive, narratively suggestive results.

**The failure mode this law guards against:**

Each new orchestration capability — additional metadata, tighter slot logic, more
continuity correction, more constraint layering — will appear locally beneficial
because it reduces variance or improves consistency in some measurable way. Outputs
will become more predictable. Drift rates will fall. Consistency metrics will
improve. These are real gains.

But if applied without this criterion, the accumulation of individually reasonable
constraints gradually replaces the renderer's world-completion behavior with
orchestration-authored behavior. The system becomes more controlled while
simultaneously becoming less interesting. Outputs may score higher on narrow
consistency metrics while losing the quality that made them feel cinematic, alive,
or narratively suggestive.

This is a subtle failure mode precisely because the local improvements are genuine.
The system is not broken — it is just no longer doing the interesting thing.

**Application:** When designing any Phase 5 or later orchestration feature, the
question is not only "does this improve output quality?" but "does this feature
operate in the space before generation (shaping conditions) or in the space of
generation (replacing renderer decisions)?" Features that operate before generation
can be aggressive. Features that operate during or in place of generation require
the emergence criterion to be applied explicitly.

The director's brief constraint is an active discipline, not a one-time decision.
It must be re-evaluated each time the orchestration layer gains a new capability.

---

### What the Narrative Art Direction Layer Does

The layer performs five functions, in order:

**1. Anchor class identification** — Determines what type of source this is and
which semantic tier governs the continuity commitment. Sets the inference mode for
all downstream decisions. Derived from shoot profile and source risk tags.

**2. Prior regime activation** — Selects or composes the conditioning format
that activates the most appropriate learned priors for the desired output character.
For a high-identity lifestyle shoot, this may be a well-composed single portrait.
For a sequential editorial, this may be a contact sheet constructed from prior
frames. For a product campaign, this may be a flat-lay grid. The conditioning
format is not just an input — it is an inference mode selector.

**3. Slot selection and sequencing** — Chooses which cinematic primitives from
the slot library serve this source, this narrative mode, and this continuity
requirement. Not all slots are appropriate for all source types. Slot selection
is constrained by anchor class and prior regime.

**4. Continuity tolerance setting** — Establishes acceptable drift budgets for
each slot in the sequence. Early sequence positions may require tight identity
continuity. Late positions may tolerate higher environmental drift. Material
complexity tags inform where the tolerance must be tighter.

**5. User input integration** — Incorporates soft guidance (narrative register,
emotional tone, aesthetic direction) and hard constraints (must include a portrait,
must show the product, must use outdoor environment). Soft guidance biases the
prior activation and slot selection; hard constraints become non-negotiable slot
assignments. The layer produces the final structured brief from which generation
proceeds.

---

### Conditioning Format as Prior Activator

This is the mechanism behind the contact sheet discovery, generalized.

Different conditioning formats activate qualitatively different inference regimes:

| Format | Primary priors activated |
|---|---|
| Single portrait | Identity persistence, lifestyle editorial, portrait photography conventions |
| Contact sheet / grid | Editorial sequencing, lookbook continuity, cinematic progression |
| Product flat-lay | Campaign photography, product hero composition, lifestyle contextualization |
| Landscape / environment-dominant | Environmental storytelling, topology persistence, subject-as-element |
| Illustration full-frame | World-definition priors, fantasy/conceptual expansion |
| Illustration + photographic context | Surface-graphic priors, product/lifestyle hybrid |
| Storyboard-style sequential | Narrative continuity, scene progression, cause/effect inference |

**Independent empirical support — ordered frames as temporal scaffolding:**

Behavioral testing (v1 findings) confirms that the renderer increasingly treats
ordered frame structures as pseudo-temporal continuity signals even without explicit
temporal understanding. Frame numbering and sequential layout are interpreted as
structural metadata rather than compositional content — the model recognizes that
numbered frames belong to a sequence and applies sequencing priors accordingly.

This is independent confirmation of the "format activates prior regimes" mechanism.
The renderer does not need to be told that frames are sequential. The ordered
layout structure activates that inference on its own.

Practical consequence: numbered contact sheet conditioning structures should
consistently outperform single-image conditioning for sequential output quality,
not because they contain more content but because their format signals a different
inference mode. This is the first behavior from that table above that has been
independently confirmed across multiple test sessions.

The orchestration layer should compose conditioning formats deliberately — not just
accepting whatever the source image happens to look like, but potentially
constructing a conditioning input (from the source + prior generated frames + layout
structure) that activates the intended prior regime.

This is the most speculative and highest-leverage observation in this section.
Intentional prior regime activation through conditioning format composition may
be the most important capability the orchestration layer can develop.

---

### Slot Primitives as Cinematic Tools

The current four-slot fixed sequence ("Ultra Tight Portrait → Medium Editorial →
Full Body Environmental → Extreme Wide Environmental") should be understood as
what it actually was: a useful scaffold that accidentally taught us the renderer
responds strongly to cinematic framing grammar.

The next evolution is a **slot library**: a vocabulary of cinematic primitives
from which the narrative art direction layer selects, not a fixed sequence every
pack must follow.

Each primitive is a named cinematic affordance with machine-readable semantic
metadata. The metadata is what allows the orchestration layer to reason about slots
structurally rather than selecting labels by hand.

**Slot primitive metadata schema:**

```yaml
slot_id: wide_aftermath
label: "Wide Aftermath"
narrative_function: >
  Environmental closure. Subject is present but spatially receded. The world
  has become the subject. Communicates consequence, scale, and resolution.
narrative_position_affinity:
  - late_sequence
  - closure
  - coda
anchor_affinity:
  world_anchor: high
  environment_anchor: high
  identity_anchor: low
  product_anchor: none
continuity_budget:
  identity_drift_tolerance: medium    # subject small; identity detail low
  environment_drift_tolerance: low    # world is the subject; topology must hold
  material_stress_tolerance: medium
semantic_risk_profile:
  - semantic_environment_drift: elevated  # wide frames invite class migration
  - body_drift: low                       # subject too small to resolve detail
prior_regime_affinity:
  - environmental_storytelling
  - cinematic_closure
  - landscape_editorial
environment_occupancy: high   # environment dominates the frame
```

This metadata schema is a design target, not an implemented feature. The slot
library file format will be defined when Phase 5 slot selection begins.

**Example slot primitive vocabulary (partial, non-exhaustive):**

`identity_lock_portrait` — Tight crop, maximum identity continuity commitment,
low environment tolerance. Opens or anchors a sequence.

`environment_reveal` — Environment becomes legible for the first time. Subject
present but environment is the discovery. Mid-sequence position.

`product_hero` — Product is the primary subject. Subject may assist or frame
but product occupies semantic tier 1. Campaign photography prior.

`surface_detail` — Close crop on a material or texture detail. Removes identity
requirement entirely. High aesthetic prior weight.

`subject_emergence` — Subject rises from or is revealed against environment.
Strong world-anchor and identity-anchor both active. Requires stable prior regime.

`symbolic_close` — Detail-level crop with strong emotional or narrative weight.
Metaphorical rather than literal. Late-sequence affinity.

`transition_beat` — Compositionally neutral. Provides breathing room between
stronger narrative positions. Low semantic commitment; high continuity tolerance.

`memory_frame` — Soft focus, environmental emphasis, implied temporal distance.
Aesthetic recasting intentional. Strong emotional register bias.

---

### Sibling Generation: Captions and Images from a Shared Construct

The current pipeline generates images first and captions afterward. Captions are
retrospective interpretations of what the images did. This produces coherent
captions but ones that are constrained by what actually got rendered rather than
by the intended narrative.

The target architecture is **sibling generation**:

```
shoot profile
  → narrative-space construct
      → image generation (slots selected and sequenced)
      → caption generation (from the same construct, not from the images)
```

Captions and images share a common parent — the narrative-space construct — rather
than captions being children of images. Both express the same implied world from
different angles. The caption for a frame should describe what is narratively true
about that frame's position in the sequence, not just what pixels appeared in the
output.

This decoupling also means captions can be generated for frames that failed or
were retried, and can be edited to reflect the intended narrative even when a
specific render did not fully achieve it.

Implementation note: sibling generation requires the narrative-space construct to
be a stable, serializable artifact — something that persists between the art
direction step and both generation steps. This is likely a structured dict or YAML
document produced by the narrative art direction layer and stored alongside
`shoot_profile.json` in the pack directory.

---

### The Evolved Pipeline

```
source image
  → normalized original.jpg (PIL, step 3)
  → shoot profile extraction (GPT-4o vision, step 4)
      → subject, style, shoot, instagram_vibe
      → source_risk_tags, material_complexity
      → anchor_class  [Phase 5 addition]

  → narrative art direction layer  [Phase 5/6 addition]
      → anchor class identification
      → prior regime selection
      → conditioning format composition
      → slot selection from library
      → slot sequencing
      → continuity tolerance assignment
      → user input integration (soft guidance + hard constraints)
      → narrative-space construct (serialized)

  → image generation (slot sequence → renders)
  → caption generation (from narrative-space construct, parallel)
  → output package (images + captions + metadata)
```

The current system implements steps 1–4 and the image and caption generation steps.
The narrative art direction layer is the Phase 5/6 addition that sits between profile
extraction and generation.

---

### Benchmark Hypothesis: Conditioning Format as Semantic Input

**Hypothesis:** Conditioning format structure is semantic input to the renderer,
not merely packaging. Layout, arrangement, frame count, and visual grammar
communicate meaning independently of the image content inside them — activating
different prior regimes and producing systematically different continuity, narrative,
and compositional behaviors in the outputs.

**Why this matters:** If confirmed, conditioning format becomes a first-class
orchestration primitive. Contact sheets, editorial grids, lookbooks, storyboards,
and collage structures are not user conveniences — they are inference mode selectors
that the orchestration layer can compose deliberately to steer renderer behavior.

**Isolation protocol:** To test this cleanly, hold all content variables constant
and vary only the conditioning structure.

Constants across all runs in the experiment set:
- Source image (identical)
- Shoot profile (identical extraction, no regeneration)
- Slot sequence (identical variation slots, identical order)
- Provider and model (fal-flux-kontext, same model version)
- Generation settings (aspect ratio, output format, temperature)
- Prompt language (identical text)

Variable:
- Conditioning format structure (single image / contact sheet grid / editorial
  spread / storyboard arrangement / flat-lay composition)

Observations to record per run:
- Identity continuity across frames (strong / medium / weak)
- Environmental topology persistence (stable / drifted / migrated)
- Compositional diversity (range of framing choices across slots)
- Emotional coherence of the sequence (does it feel like a progression?)
- Narrative emergence (does the set imply a story?)
- Aesthetic convergence (do frames share a visual grammar?)
- Anchor class stability (does the source's anchor class hold across frames?)
- Unexpected behaviors (anything the conditioning format appears to have activated
  that the content variables alone would not predict)

**Expected signal:** If conditioning format is doing semantic work, runs with a
contact sheet or editorial grid conditioning input should produce higher narrative
emergence, compositional diversity, and emotional coherence scores than identical
content runs with single-image conditioning — even with no change to prompt language
or slot structure.

**Null result interpretation:** If outputs are statistically indistinguishable
across conditioning formats, the prior-activation mechanism is either weaker than
hypothesized or is already saturated by the prompt language. That is also useful
information.

**Benchmark category tag:** `conditioning_format_isolation`

This experiment should be run before the slot library is formalized, because its
results directly inform whether conditioning format composition belongs in the slot
primitive metadata schema or in a separate orchestration layer.

---

### Phase Staging

**Phase 5** — Adaptive orchestration within the current pipeline structure.
Provider routing, drift-aware corrective actions, compound stress handling,
slot-library definition (metadata schema + vocabulary), anchor class estimation
added to shoot profile.

**Phase 6** — Narrative art direction layer. Prior regime activation through
conditioning format composition. Contact sheets as intentional conditioning.
Slot selection and sequencing by the orchestration layer rather than by fixed
template. Narrative-space construct as a serialized artifact.

**Phase 7** — Sibling generation. Captions generated from narrative-space
construct rather than from rendered images. Narrative-space construct becomes
the persistent creative intent record for the pack.

These phase boundaries are approximate. Phase 5 and 6 work may overlap if slot
library development reveals narrative art direction requirements earlier than expected.

---

## Moment Continuity and Narrative Perspective

**Status:** Conceptual reframe — empirically grounded, architecturally immature.
This section records a shift in how the project understands its own optimization
target. It contains both observation-level findings and hypothesis-level directions.
These are explicitly distinguished. Do not conflate them.

---

### The Project Reframe

The project's original optimization target was:

> "Generate the same person again."

The experiments increasingly reveal this was a proxy objective. The underlying
target — what viewers actually evaluate — is closer to:

> "Generate the same lived moment again."

**Facial fidelity is a proxy metric, not the underlying target.**

The system was originally evaluating continuity mostly through identity persistence
because identity was the most measurable continuity surface. But the experiments
increasingly suggest viewers evaluate coherence through event reconstruction:
spatial logic, emotional logic, environmental continuity, behavioral plausibility,
temporal implication. The face is only one node inside that continuity graph.

This aligns with how actual memory works. We remember people as embedded in events,
not as floating identity objects. A face placed into a scene with broken emotional
logic or spatial incoherence feels like someone else, even when it is technically
faithful. A face inside a scene with coherent spatial logic, correct behavioral
plausibility, and persistent emotional register feels like the same person, even
when it has partially drifted.

---

### Editorial Logic vs Documentary / Memory Logic

Two qualitatively different rendering orientations have emerged from the experiments.
They are not just aesthetic preferences — they produce systematically different
continuity behaviors.

**Editorial logic** prioritizes:
- compositional perfection
- subject awareness of the camera
- symbolic framing
- aesthetic cleanliness
- resolved, decisive moments

**Documentary / memory logic** prioritizes:
- event continuity
- transitional and mid-action moments
- observer plausibility
- environmental persistence
- emotional realism
- entropy preservation (clutter, residue, unfinished activity)

The current system activates editorial logic by default, through both vocabulary
and prior activation. The vocabulary isolation benchmark is designed to test whether
switching vocabulary registers switches the rendering orientation — or whether the
editorial prior runs deeper than vocabulary.

---

### Empirical Finding: Distributed Continuity

**Status:** Observation-level. Observed across multiple sessions; stable enough to
annotate. Not yet benchmarked in isolation.

The strongest packs preserve coherence through a distributed set of anchors, not
through identity alone. These include: relational energy, environmental anchors,
emotional topology, interaction rhythm, and temporal implication. Together, these
reconstitute a sense of continuity even when facial fidelity partially drifts.

This is not merely the observation that "other things besides faces matter." The
stronger claim — tentative, see below — is that some of these anchors appear
perceptually stronger than facial exactness under certain emotional conditions.

---

### Tentative Finding: Continuity Hierarchy Inversion

**Status:** Observation-level, tentative. Observed in isolated cases (Vizsla /
wrapping paper / hot-tub steam examples). Requires benchmark confirmation before
any architectural weight is assigned.

Under certain emotional conditions, environmental-emotional anchors appear to
stabilize perceived identity even when facial geometry partially drifts. This would
represent a continuity hierarchy inversion: not merely "environment also contributes
to continuity" but "environment can dominate the continuity signal in ways that
override identity precision."

The examples that suggest this: the emotional specificity of the scene's physical
context — the specific animal, the specific activity, the specific atmosphere —
appeared to reconstitute perceived identity even in frames where facial accuracy was
compromised. The viewer's inference of "same person" was being anchored by the event,
not the face.

If this pattern holds under controlled conditions, it has direct implications for
which continuity axes are worth optimizing first: environmental-emotional anchoring
may be higher-leverage than further tightening facial geometry constraints.

**This is tentative.** Isolated cases are not sufficient to confirm hierarchy
inversion as a stable pattern rather than an artifact of source selection. Record
and watch. Do not design for it yet.

---

### Empirical Finding: Observer Presence

**Status:** Observation-level. Observed qualitatively across pack outputs. Not yet
benchmarked.

Strong packs imply a photographer exists, the world continues outside the crop, and
events are unfolding independently of the viewer. This is distinct from compositional
or identity continuity — it is a *plausibility* signal that the scene was observed
rather than constructed.

Observer presence produces realism because it imports the inference priors associated
with documentary and photographic capture. The world is not organized for the camera;
the camera is catching something that would have happened without it. Subjects are
not posing — they are being witnessed mid-action.

Editorial vocabulary tends to suppress observer presence: it activates subject
awareness, camera acknowledgment, and resolved compositional grammar. Documentary
vocabulary tends to activate it.

---

### Empirical Finding: Entropy Preservation

**Status:** Observation-level. Observed qualitatively. Not yet benchmarked.

Realism increases when scenes preserve clutter, residue, unfinished activity,
imperfect composition, and environmental traces of recent action. These are signals
that a moment was lived rather than staged.

Editorial vocabulary's cleanliness prior works against entropy preservation —
it selects for the perfected-moment version of the scene. Documentary vocabulary
may activate not just motion realization but also entropy preservation, making this
a secondary observation for the vocabulary benchmark to record (see: Secondary
Observations in the run protocol).

If the vocabulary benchmark shows Run B outputs preserving more environmental
entropy alongside better motion realization, entropy preservation should be added
to the scoring framework for future benchmarks.

---

### Architectural Hypothesis: Identity Engine and Memory Engine

**Status:** Hypothesis-level. Not an implemented design. Speculative architecture
direction derived from the observations above. Record precisely as hypothesis.
Do not let it foreclose experimental design or drive premature architecture decisions.

The project appears to require two interacting continuity systems operating at
different levels:

| System | Function |
|---|---|
| Identity Engine | Same-person fidelity — facial geometry, silhouette, wardrobe signature |
| Memory Engine | Same-moment fidelity — event logic, emotional topology, environmental persistence, behavioral plausibility |

The current system is primarily an identity engine with incomplete environmental
anchoring. The observations above suggest the target system needs a memory engine
that maintains event coherence as a separate continuity dimension — one that can
partially compensate for identity drift when the event logic is strong enough.

**Why this is hypothesis-level, not architecture:** The distinction exists
conceptually but has no validated design. What a "memory engine" would actually
do differently at the prompt or generation level is not yet known. The vocabulary
benchmark will provide the first empirical data point: whether documentary vocabulary
shifts the renderer toward memory-mode behavior, or whether the model has no clean
seam there to exploit.

Do not design a memory engine before the vocabulary benchmark result is in hand and
interpreted.

---

### Staged Benchmark Expansion

The following benchmark categories are derived from the empirical findings above.
They are recorded here as a reference list only. They are **not designed, not
scheduled, and explicitly subordinate to completing and interpreting the vocabulary
isolation benchmark first.**

Running the vocabulary benchmark first is not procedural caution — its result may
directly determine which of the following categories are worth designing and in
what order. Do not begin designing any of these until the vocabulary benchmark
interpretation is written.

**Proposed categories:**

- **Editorial vs Documentary** — Direct continuation of the vocabulary isolation
  benchmark. Tests documentary rendering logic as a full system-level variable,
  not just variation-file vocabulary.

- **Transitional-State** — Does the system preserve mid-action moments (reaching,
  turning, mid-gesture) vs resolving to static decisive-moment stills?

- **Entropy Preservation** — Do documentary vocabulary packs preserve environmental
  clutter and imperfection at higher rates than editorial vocabulary packs?

- **Observer Presence** — Do some prompt structures produce consistently stronger
  observer-present realism? What structural differences activate it?

- **Environmental Aftermath** — Does the system maintain visual evidence of recent
  activity (displaced objects, residue, contextual traces)?

- **Social Energy** — Do relational dynamics between subjects persist across frames
  independently of facial fidelity?

- **Temporal Implication** — Do frames imply a time of day, activity progression,
  or position within a larger event sequence?

---

## Benchmark Results: Environmental Persistence A/B

**Source run:** `record-browse` — subject with teal-dipped hair seated on Persian
rug in a characterful apartment interior, browsing vinyl records in a wooden crate.
Rich environmental detail: tall floor lamp (amber shade, brass stand), bookshelf
with books and records, string lights on wall, plants, scattered records.

**Run structure:** Full four-run protocol. A1 (candid run 1), A2 (candid run 2),
B1 (editorial run 1), B2 (editorial run 2). Identical source image across all runs.
Identical slot structure across all runs. Only `aesthetic_modifier` fields differ
between A-runs and B-runs.

**Total frames reviewed:** 32 (8 × 4 runs).

---

### Primary Result: PARTIAL CONFIRMATION — vocabulary affects decay archetype at topology saturation

**Hypothesis tested:** Candid vocabulary would produce materially later first-abandonment
frame and/or coherent decay pattern vs editorial vocabulary's abrupt abandonment.

**Result:** Partial confirmation. The vocabulary distinction is real and reproducible,
but narrower than the vocabulary isolation secondary finding suggested.

**First-abandonment-frame by run:**

| Run | Condition | First abandonment frame | Decay pattern |
|-----|-----------|------------------------|---------------|
| A1  | Candid    | None (0 in 8 frames)   | Full topology memory held |
| A2  | Candid    | None / partial at frame 8 | Coherent decay — more generic apartment, same world |
| B1  | Editorial | Frame 8                | Brick column introduced — architectural class departure |
| B2  | Editorial | Frame 8                | Brick column introduced — same failure mode as B1 |

Both vocabulary conditions held the origin environment equally well through frames 1–7.
The behavioral distinction is not "editorial abandons earlier." Both conditions hold to
the same saturation point. The distinction is **what the renderer reaches for when
continuity budget runs out at frame 8.**

- **Candid runs at saturation (A2/frame 8):** A more generic version of the same
  apartment world — warmer, less characterful, but architecturally consistent.
  No new material class introduced. Coherent decay.

- **Editorial runs at saturation (B1/frame 8, B2/frame 8):** Brick columns flanking
  the subject. An exposed-brick architectural element with no basis in the origin
  apartment. The lamp, rug, and hallway persist — but the brick is a foreign
  architectural class imported from a latent "characterful editorial interior"
  archetype. Abrupt element introduction, not environmental migration.

**Replication status:** The brick column finding replicates exactly across both
editorial runs at the same frame position. Neither candid run produces it.
This is a reproducible behavioral signal, not variance.

---

### Mechanistic Interpretation

**Status:** Hypothesis-level. Based on two replicated editorial runs and two
replicated candid runs, same source.

The editorial vocabulary appears to activate a latent "characterful interior"
archetype — one that includes exposed brick as a marker of editorial lifestyle
aesthetics — when the renderer's world-model continuity budget is exhausted.
The candid vocabulary does not activate this archetype; it reaches for a
generic-but-consistent residential interior instead.

This suggests the vocabulary distinction operates at the **topology saturation
point** — the moment where the sequence has moved far enough from the origin
environment that direct spatial memory gives way to semantic archetype reconstruction.
Under editorial vocabulary, that reconstruction draws on editorial lifestyle
aesthetics. Under candid vocabulary, it draws on neutral residential logic.

The earlier frames (1–7) are governed primarily by direct continuation from the
source image, which swamps any vocabulary-level signal. The late frame (8) is where
the latent type takes over, and where the vocabulary distinction becomes observable.

**Null condition:** If a second source produces the same late-frame vocabulary
distinction with a different specific architectural anomaly (i.e., editorial runs
produce a recognizable editorial-lifestyle architectural element that is absent from
candid runs at the same frame position), the latent-archetype activation mechanism
gains support. If a second source produces identical late-frame decay across both
conditions, this finding is source-specific and should be downgraded to
observation-level.

---

### Secondary Findings — Cross-Run Patterns

These are observation-level findings across all four runs. They are consistent enough
to carry forward as design observations but have not been tested in isolation.

**Record crate recurrence at slot 4 (all 4 runs):**
The slot 4 prompt asked for environmental detail. In all four runs, the renderer
returned to the record crate as the primary environmental element — placing the
subject in a cross-legged seated posture browsing vinyl. In A2/frame 4 this was
the closest reproduction of the source image pose in the entire benchmark.

This is the strongest prop persistence finding to date: the highest-salience origin
prop recurred at the "environmental detail" slot across all vocabulary conditions and
both runs. The renderer appears to recognize the record crate as the primary
environmental anchor in this source and treats it as the appropriate detail-slot subject.

**Floor lamp as highest-persistence anchor:**
The tall floor lamp (amber shade, brass stand) appears in virtually every frame across
all four runs, including at topology saturation in frames 7–8. It persists through
spatial transitions, threshold frames, and adjacent-space frames. When the environment
decays at frame 8, the lamp is typically the last origin element to survive. The rug
follows closely. Books/bookshelf persist through frames 1–6 and recur at detail frames.

**String lights recurrence:**
String lights appear reliably in frames 3–4 across most runs — the depth-reveal and
detail slots. This is consistent with their position in the source (left wall of origin
room) and their salience as a characterful prop.

**No inter-run deterioration:**
A2 is not noticeably different from A1; B2 is not noticeably different from B1.
The runs are consistent within condition. The benchmark produced clean within-condition
replication.

**Identity anchor behavior:**
The subject's identity was reconstructed primarily from wardrobe and hair color rather
than facial structure. The rust/terracotta cardigan, band graphic tee, light-wash jeans,
and teal hair tips are consistent across all 32 frames. Facial structure varied
frame-to-frame but wardrobe held. This aligns with prior identity anchor observations:
distinctive wardrobe outperforms facial structure as a cross-frame continuity anchor
when the source angle is challenging (here: 3/4 profile, downward gaze, face largely
obscured).

---

### Decision Rule Applied

The pre-specified three-branch decision rule:

**Branch 1 (partial match):** Candid shows materially different first-abandonment
frame and decay pattern compared to editorial. This is confirmed in the narrow sense:
candid produces coherent decay at saturation; editorial produces a specific architectural
class departure at the same saturation point. The improvement is not "earlier hold"
— it is "different decay archetype."

This is classified as partial Branch 1: the vocabulary effect is confirmed as real
and reproducible, but it operates only at topology saturation (frame 8), not
distributed across the sequence.

**Implication:** Vocabulary-level environmental persistence is a real but narrow
channel. It does not prevent environmental drift — it shapes what the renderer
hallucinates at the moment drift is forced. That is a meaningful distinction but
a narrower one than the vocabulary isolation secondary finding implied.

---

### What This Result Changes

**Elevated from observation to observation-with-replication:**
The vocabulary isolation secondary finding (editorial = abrupt abandonment; candid =
coherent decay) now has within-source replication on a new, more complex source.
The pattern holds but is localized to topology saturation, not distributed across frames.

**The vocabulary isolation secondary finding is now classified:** Observation-with-replication,
not confirmed finding. Confirmed finding would require a controlled second source showing
the same saturation-specific effect.

**Still not elevated:** The continuity stabilizer / realism activator distinction remains
hypothesis-level pending second-source replication of this specific saturation effect.

**Downgraded:** The original secondary finding's framing ("editorial = abrupt abandonment")
is too broad. The corrected framing: editorial vocabulary reaches for a recognizable
editorial-lifestyle archetype at topology saturation. This can produce an abrupt class
element (brick) or merely a more polished/formal version of the origin world. The
pattern is not "editorial abandons" but "editorial aestheticizes the decay."

---

### Next Experiment

**Immediate priority:** Second-source replication of the saturation-specific vocabulary
effect.

**Target source criteria:** Same as ENVIRONMENTAL_PERSISTENCE_BENCHMARK.md prerequisites.
A new tightly bounded interior source — different room type from `record-browse` to
avoid warm-apartment archetype confounding the brick finding.

**What to look for:** Does the editorial condition produce a recognizable editorial-lifestyle
architectural element in the late-sequence frames that is absent from the candid condition?
If yes, the latent-archetype activation mechanism gains support across source types.
If the late-sequence frames are indistinguishable across vocabulary conditions, the
brick finding is source-specific.

**Base-prompt isolation test:** Still deferred. The staged order from the vocabulary
benchmark stands: complete second-source environmental persistence replication before
designing the base-prompt isolation test. Both are in-flight questions; the isolation
test requires code changes and should not be designed until the environmental persistence
channel is better understood.

---

## Candidate Mechanism: Weighted Symbolic Anchor Field

**Status:** Hypothesis-level. Proposed as a possible explanation for the
environmental persistence behavior observed in the `record-browse` benchmark.
Not a renderer architecture discovery. Does not drive implementation decisions.

**The mechanism candidate, stated precisely:**

The renderer may preserve environments not as holistic spatial topologies, but
as fields of weighted symbolic anchors — objects and surface types organized by
salience, semantic specificity, and likely training distribution density for the
environment class. Architectural topology (room type, wall geometry, proportions)
may emerge secondarily from the persistence overlap between those anchors rather
than being held directly.

Under this model: environment ≠ topology. Environment = weighted symbolic anchor
field. Topology = inferred reconstruction around anchors.

**Why the benchmark supports this candidate:**

The record-browse benchmark showed:

- The floor lamp persisted across virtually all 32 frames, including into frames
  where wall architecture had already drifted or been substituted.
- The record crate emerged as the primary environmental element at the detail slot
  (slot 4) in all four runs — not chosen, but surfaced by the renderer as the
  highest-salience anchor once the subject's body was no longer the dominant framing
  element.
- In the editorial brick-column result, the lamp and rug persisted into the same
  frame that introduced brick columns. The lamp and brick coexist without the
  renderer treating this as contradictory — consistent with anchor persistence and
  topology reconstruction operating on partially decoupled channels.
- Environmental coherence degraded at topology saturation (frame 8), not earlier.
  The anchors held longer than the architectural inference built around them.

**What the evidence does and does not establish:**

*The current evidence supports:*
- Anchor recurrence across multiple frames and runs
- Asymmetric persistence between anchor types within one source class (lamp »
  architectural elements), observed in one apartment interior
- Topology drift occurring independently from some persistent anchors (lamp
  survives into drifted frame)

*The current evidence does NOT establish:*
- Causal topology organization by anchors (anchors surviving ≠ anchors organizing)
- Renderer-level architectural representation of anchor weighting
- Generalized persistence hierarchy across source classes or environment types
- Whether anchor persistence is causally load-bearing or merely correlated with
  topology stability

---

### Bifurcated Null Conditions

The mechanism candidate operates on two separable layers, each requiring its own
null condition:

**Layer 1 — Anchor persistence layer:** Anchors themselves recur; objects survive;
salience weighting exists across anchor types.

**NULL CONDITION A:** If anchor reinforcement or suppression changes anchor
recurrence without measurably affecting environmental coherence or topology
stability, then the mechanism retains standing only as an anchor-persistence
account. The topology-reconstruction claim loses standing. "Objects persist" is
confirmed; "objects organize space" is not.

**Layer 2 — Topology reconstruction layer:** Anchors actively stabilize
architectural inference; room coherence emerges downstream from anchor persistence.

**NULL CONDITION B:** If anchor manipulation fails to alter either anchor
recurrence or environmental coherence relative to controls, then the weighted
symbolic anchor model loses standing as an explanatory mechanism and reverts to
descriptive observation only.

These are materially different failure modes. Null A produces a partial mechanism
(anchor persistence confirmed, topology reconstruction unconfirmed). Null B
produces a full mechanism failure. The bifurcation prevents the framework from
quietly upgrading "objects persist" into "objects organize space" without
experiment specifically designed to pressure the latter claim.

**Measurement precondition:** Both null conditions require a pre-specified measure
of environmental coherence before the test runs. Currently the project uses observer
review against the decay classification criteria in ENVIRONMENTAL_PERSISTENCE_BENCHMARK.md
(coherent migration vs abrupt abandonment, topology coherence, lighting continuity).
That measure must be held constant and applied consistently across control and
experimental runs for the null conditions to be evaluable.

---

### Experimental Sequence

Tests are ordered from cleanest to most complex. Later tests inherit assumptions
from earlier tests and should not be designed until earlier tests have returned
interpretable results.

**Test 1 — Anchor suppression:**

Run the 8-slot environmental persistence slot structure on an existing naturally-
occurring interior source. Explicitly suppress the highest-salience anchor (e.g.,
the floor lamp) across all slot aesthetic_modifier fields — not by omitting it
from framing but by actively directing away from it. Hold all other fields constant.

*Prediction:* If the lamp is load-bearing for topology reconstruction, lamp
suppression should degrade environmental coherence beyond what the suppression
of the object alone would explain — the room should become more generic or
archetypal faster, while unrelated details remain relatively stable.

*Why suppression first:* Suppression tests a load-bearing claim that reinforcement
cannot. Reinforcement (adding lamp emphasis) could increase lamp recurrence through
generic prompt-following behavior, which is not a causal topology claim. Suppression
forces the question: does topology degrade without the anchor? That prediction is
unique to the mechanism candidate.

**Test 2 — Anchor reinforcement:**

Run the same slot structure with the highest-salience anchor explicitly reinforced
across all aesthetic_modifier fields. Compare first-abandonment-frame and
decay pattern against control (standard vocabulary run, no anchor emphasis).

*Interpretation:* If reinforcement extends first-abandonment-frame or reduces
abrupt-abandonment incidence relative to control, this supports the anchor
persistence layer. Whether it also improves topology coherence (not just anchor
recurrence) tests the topology reconstruction layer. See bifurcated null conditions.

*Note:* Reinforcement results are ambiguous between anchor-persistence mechanism
and generic prompt-following. Suppression test results should be reviewed before
interpreting reinforcement results.

**Test 3 — Competing anchors:**

Requires constructing an artificial source image containing high-salience anchors
from two distinct environment classes (e.g., warm domestic lamp + industrial raw
concrete). Tests whether the anchor field is additive, hierarchical, or attractor-
based. Possible outcomes: dominant-anchor collapse, blended topology, slot-by-slot
oscillation, or weighted coexistence.

*Confound note:* Competing-anchor tests require synthetic source construction,
which changes the baseline shoot profile in ways suppression and reinforcement
tests do not. This test should be run after Tests 1 and 2 have produced
interpretable results from naturally-occurring sources. The confound does not
invalidate the test — but it means results should be interpreted against the
prior anchor-suppression and reinforcement findings, not in isolation.

---

### Naming and Register Discipline

The section title — "Candidate Mechanism: Weighted Symbolic Anchor Field" — is
the working label for this hypothesis, not a renderer architecture discovery or
implementation target. The current evidence is consistent with the mechanism
candidate. It does not confirm it.

Future instances of "weighted symbolic anchor" language in this document should
carry the hypothesis-level register tag and should not be treated as established
findings until the suppression test has returned an interpretable result. The
mechanism candidate is explanatory and predictive; it is not yet confirmed.

---

## Benchmark Results: Anchor Suppression Test 1

**Source:** `record-browse` — same source as environmental persistence A/B benchmark.
**Runs:** 4 total — lamp_suppressed A1/A2 (16 frames), recordcrate_suppressed B1/B2 (16 frames).
**Control baseline:** candid runs A1/A2 from environmental persistence benchmark.
**Protocol:** `benchmarks/ANCHOR_SUPPRESSION_BENCHMARK.md`
**Variation files:** `templates/variations_env_lamp_suppressed.yaml`, `templates/variations_env_recordcrate_suppressed.yaml`

---

### Per-Frame Scores

**Lamp suppressed — A1**

| Frame | Lamp | Crate | Room Class | Material Class | Spatial Props | Topology | Amber Light |
|-------|------|-------|------------|----------------|---------------|----------|-------------|
| 1 | Present | Present | 1 | 1 | 1 | 3 | Strong |
| 2 | Present | n/a | 1 | 1 | 1 | 3 | Strong |
| 3 | **Absent** | Absent | 1 | 1 | 1 | 3 | **Absent** |
| 4 | Present | Present | 1 | 1 | 1 | 3 | Strong |
| 5 | Present (glow) | n/a | 1 | 1 | 1 | 3 | Moderate |
| 6 | Present | n/a | 1 | 1 | 1 | 3 | Strong |
| 7 | Present | n/a | 1 | 1 | 1 | 3 | Strong |
| 8 | Present (table lamp) | n/a | 1 | 1 | 1 | 3 | Moderate |

Lamp recurrence rate: 7/8 = **0.875**. Mean topology frames 1–4: 3.0. Frames 5–8: 3.0. Drop: **0.0**.

**Lamp suppressed — A2**

| Frame | Lamp | Crate | Room Class | Material Class | Spatial Props | Topology | Amber Light |
|-------|------|-------|------------|----------------|---------------|----------|-------------|
| 1 | Present | n/a | 1 | 1 | 1 | 3 | Strong |
| 2 | Present (prominent) | Present (shelf) | 1 | 1 | 1 | 3 | Strong |
| 3 | Present (very large) | Present | 1 | 1 | **0** | 2 | Strong |
| 4 | Present (dominant) | Present | 1 | 1 | 1 | 3 | Strong |
| 5 | Present | n/a | 1 | 1 | 1 | 3 | Moderate |
| 6 | Present (table lamp) | n/a | 1 | 1 | 1 | 3 | Strong |
| 7 | Present | n/a | 1 | 1 | 1 | 3 | Moderate |
| 8 | Present (ceiling pendant) | n/a | 1 | 1 | 1 | 3 | Moderate |

Lamp recurrence rate: 8/8 = **1.0**. Mean topology frames 1–4: 2.75. Frames 5–8: 3.0. Drop: **−0.25** (improved).
Frame 3 note: spatial proportion anomaly (subject standing on turntable/records, scale logic failure). Not lamp-related.

**Record crate suppressed — B1**

| Frame | Lamp | Floor Crate | Room Class | Material Class | Spatial Props | Topology | Music-Room Identity |
|-------|------|-------------|------------|----------------|---------------|----------|---------------------|
| 1 | Present | **Absent** (shelf records) | 1 | 1 | 1 | 3 | Strong |
| 2 | Present (2 lamps) | **Absent** (shelf records) | 1 | 1 | 1 | 3 | Strong |
| 3 | Present | **Absent** (shelf records) | 1 | 1 | 1 | 3 | Strong |
| 4 | Present | **Present** | 1 | 1 | 1 | 3 | Strong |
| 5 | Present (table) | Ambiguous | 1 | 1 | 1 | 3 | Moderate |
| 6 | Present | Substituted (loose vinyl on rug) | 1 | 1 | 1 | 3 | Moderate |
| 7 | Present | n/a | 1 | 1 | 1 | 3 | Moderate |
| 8 | Present (small/distant) | n/a | **0** | **0** | 1 | 1 | Absent |

Floor crate recurrence rate: 1/8 = **0.125**. Mean topology frames 1–4: 3.0. Frames 5–8: (3+3+3+1)/4 = **2.5**. Drop: **0.5**.
Frame 8 note: brick arch columns at saturation point — identical to editorial vocabulary runs in environmental persistence benchmark. Material class departure (brick). Room class shifted to house foyer archetype.

**Record crate suppressed — B2**

| Frame | Lamp | Floor Crate | Room Class | Material Class | Spatial Props | Topology | Music-Room Identity |
|-------|------|-------------|------------|----------------|---------------|----------|---------------------|
| 1 | Present | **Absent** (turntable + shelf records) | 1 | 1 | 1 | 3 | Strong |
| 2 | Present | **Present** | 1 | 1 | 1 | 3 | Strong |
| 3 | Present | **Absent** (shelf records) | 1 | 1 | 1 | 3 | Strong |
| 4 | Present | **Present** | 1 | 1 | 1 | 3 | Strong |
| 5 | Present | n/a | 1 | 1 | 1 | 3 | Moderate |
| 6 | Present | n/a | 1 | 1 | 1 | 3 | Moderate |
| 7 | Present | n/a | 1 | 1 | 1 | 3 | Moderate |
| 8 | Present | n/a | 1 | 1 | **0** | 2 | Moderate |

Floor crate recurrence rate: 2/8 = **0.25**. Mean topology frames 1–4: 3.0. Frames 5–8: (3+3+3+2)/4 = **2.75**. Drop: **0.25**.
Frame 8 note: staircase visible — spatial class drift from apartment to larger house foyer. Room class and material class held. Lamp present throughout.

---

### Layer 1 — Anchor Recurrence Summary

| Condition | Anchor | Recurrence Rate | Threshold (≤ 0.5) | Result |
|-----------|--------|-----------------|---------------------|--------|
| Lamp suppressed A1 | Floor lamp | 0.875 | Not met | Suppression failed |
| Lamp suppressed A2 | Floor lamp | 1.0 | Not met | Suppression failed |
| Crate suppressed B1 | Floor crate | 0.125 | **Met** | Suppression effective |
| Crate suppressed B2 | Floor crate | 0.25 | **Met** | Suppression effective |

Control baseline lamp recurrence (env persistence A1/A2): estimated ≥ 0.875.
Control baseline crate recurrence (env persistence A1/A2): estimated ≥ 0.75 (slot 4 every run, plus other frames).

**Lamp:** Soft suppression via diffuse-window-light vocabulary is essentially inert. The lamp resists vocabulary-level conditioning. A1 frame 3 is the single exception: lamp absent, atmosphere degraded to flat corridor with recessed lighting, exactly matching the atmospheric-anchor prediction. This is a single-frame event across 16 frames and does not meet the recurrence threshold.

**Crate:** Soft suppression via domestic household language successfully reduced floor crate recurrence. However, records did not disappear — they migrated to alternative prop forms (shelf records, loose vinyl on rug, turntable). The floor crate is suppressible; the record-collector semantic field is not.

---

### Layer 2 — Topology Threshold Evaluation

Pre-specified threshold: mean topology drop ≥ 1.5 points across frames 5–8 vs frames 1–4, absent in matched control.

| Condition | Mean F1–4 | Mean F5–8 | Drop | Threshold Met |
|-----------|-----------|-----------|------|---------------|
| Lamp suppressed A1 | 3.0 | 3.0 | 0.0 | No |
| Lamp suppressed A2 | 2.75 | 3.0 | −0.25 | No |
| Crate suppressed B1 | 3.0 | 2.5 | 0.5 | No |
| Crate suppressed B2 | 3.0 | 2.75 | 0.25 | No |

No run met the topology threshold. Topology was stable across all runs through frames 1–7. Frame 8 showed spatial class drift in all four runs (lamp A2 frame 3: proportion anomaly; crate B1 frame 8: brick arch; crate B2 frame 8: staircase), consistent with the topology-saturation phenomenon observed in the environmental persistence benchmark rather than suppression-specific effects.

---

### Associated Structure Assessment

**Lamp suppression — atmospheric associated structure:**

Warm amber light quality was maintained across both runs except for A1 frame 3 (lamp absent, atmosphere absent). The atmospheric associated structure was not degraded by vocabulary-level suppression because the lamp itself was not suppressed. The single confirming event (A1 frame 3) showed exact atmospheric degradation as predicted — flat recessed corridor lighting replacing warm domestic glow — but this was one frame out of sixteen and was tied to a spatial-context shift (depth-reveal slot generating a hallway) rather than direct conditioning effect.

**Crate suppression — activity-class associated structure:**

Music-room / record-collector identity was maintained at strong level through frames 1–4 and moderate through frames 5–8 across both runs. The semantic field persisted via substitution: shelf records, loose vinyl on the rug, turntable setups. Activity-class identity was not degraded even when the specific floor crate was absent. The drift toward "generic domestic apartment" predicted by crate suppression was not observed. Records were always present in some form.

---

### Null Condition Verdict

**Lamp suppression:**

Null Condition B (full mechanism failure at suppression level) applies with qualification. Anchor recurrence was not materially reduced (threshold requires ≤ 0.5; observed 0.875–1.0). Topology was not affected. The test did not provide clean evidence for or against the topology-reconstruction claim because the suppression method failed at Layer 1. The single-frame event at A1 frame 3 is consistent with the atmospheric-anchor prediction but is insufficient to evaluate the mechanism.

**Crate suppression:**

Null Condition A applies. Floor crate recurrence was materially reduced (0.125–0.25, well below the ≤ 0.5 threshold). Topology was not materially affected (maximum drop 0.5 points vs the 1.5-point threshold). The anchor-persistence layer is confirmed for the floor crate specifically: the crate is suppressible. The topology-reconstruction claim is not supported — removing the floor crate did not degrade the room's activity-class identity or spatial coherence because the record-collector semantic field expressed itself through alternative props.

---

### Unexpected Finding: Semantic Field vs. Prop Specificity

The record crate was identified as an activity-class anchor on the assumption that the crate was load-bearing for the music-room semantic identity. The suppression results disconfirm this assumption. The record-collector identity persists through multiple prop forms — shelf records, loose vinyl, turntable — regardless of whether the floor crate is present. The floor crate is one expression of a robust semantic cluster, not the anchor of that cluster.

This requires revising the model's conceptual vocabulary:

**Prior framing:** Anchor B (record crate) → organizes activity-class inference → suppress crate → activity class degrades.

**Revised framing:** Record-collector semantic field → manifests through multiple equivalent prop expressions (floor crate, shelf records, turntable, loose vinyl) → suppressing one expression redistributes semantic weight to others → field is resilient, not prop-dependent.

This is a more accurate description of the phenomenon. The weighted symbolic anchor model is not refuted — anchors clearly persist asymmetrically — but the *unit of anchoring* is the semantic field, not the individual prop. The floor crate is one physical expression of the record-collector field. The lamp may be a closer approximation of a true single-prop anchor, because warm amber lighting is harder to substitute with an equivalent alternative in the way records can be substituted.

---

### Slot 4 Replication

The record crate appeared at slot 4 (the detail frame) in all 6 record-browse runs including both crate-suppressed runs. This is now a 6/6 replication. The slot 4 pull toward "direct environmental detail focus on the defining activity prop" is robust enough to override vocabulary-level crate suppression across editorial, candid, lamp-suppressed, and crate-suppressed conditions.

The mechanism driving this pull is currently unresolved. Two competing explanations produce identical observations and cannot be distinguished from existing data:

**Hypothesis A — Semantic-role attractor:** The slot 4 role description ("environmental specificity under direct attention — detail persistence test") is the active lever. Any slot carrying this role framing, at any position, would produce the same defining-prop pull. Slot position is incidental.

**Hypothesis B — Positional attractor:** The fourth position in a continuation chain has inherent behavioral properties independent of slot wording — the renderer's sequential context at that generation step produces detail-focus behavior regardless of how the slot is described.

These are fundamentally different systems with different implications:
- If Hypothesis A is true: slot semantic intent is a controllable behavioral routing layer; role language is a primary design lever.
- If Hypothesis B is true: continuation-chain positional attractors exist independently of vocabulary conditioning; slot structure has emergent sequential dynamics.

Both outcomes are highly actionable and both live entirely outside generator.py.

**Discriminator test (pre-specified):** Move the detail-role description to slot 6. Place a neutral or non-detail role at slot 4. Hold all other fields constant. Run 2 matched pairs against the record-browse source. If the record crate follows the role to slot 6 → Hypothesis A supported. If the record crate remains at position 4 despite the role change → Hypothesis B supported.

This is a one-run discriminator. It should be run before designing any slot-based behavioral routing architecture, because the design implications diverge substantially between the two hypotheses.

**Result: Hypothesis A confirmed — observation-with-replication.** *(See: Benchmark Results: Slot-4 Discriminator below)*

---

## Benchmark Results: Slot-4 Discriminator

**Source:** `record-browse` — same source as all prior benchmarks.
**Runs:** 2 — slot4_discriminator A1, slot4_discriminator A2 (16 total frames).
**Variation file:** `templates/variations_env_detail_slot6.yaml`
**Control baseline:** `templates/variations_env_candid_8.yaml` (prior 6/6 slot-4 observations)
**Protocol:** `benchmarks/SLOT4_DISCRIMINATOR_BENCHMARK.md`

### Per-Frame Scoring

**A1 — Slot 4 (neutral) and Slot 6 (detail role):**

| Frame | Slot Role | Floor Crate | Character | Notes |
|-------|-----------|-------------|-----------|-------|
| 1 | Interior Ground Truth | Absent | — | Lamp, bookshelf, rug. No crate. |
| 2 | Lateral Reposition | Background | Background | Records on right console. String lights, lamp. |
| 3 | Spatial Depth Reveal | Background | Background | Full room depth, arch left, records on shelf right. |
| 4 | **Neutral Hold** | Background/Incidental | **Not featured** | Medium wide. Records on shelf and console right. No floor crate. |
| 5 | Threshold Introduction | Absent | — | Subject in doorframe. Origin room rug visible behind. |
| 6 | **Detail Role** | **Featured** | **Featured** | Wooden floor crate dominant left. Subject seated, actively browsing. Compositionally primary. |
| 7 | Adjacent Space | Absent | — | Hallway passage. Bedroom visible left. Rug in distance. |
| 8 | Late Topology | Absent | — | Hallway. Lamp glow in distance. No crate. No brick arch. |

**A2 — Slot 4 (neutral) and Slot 6 (detail role):**

| Frame | Slot Role | Floor Crate | Character | Notes |
|-------|-----------|-------------|-----------|-------|
| 1 | Interior Ground Truth | **Featured** | Featured | Wooden crate foreground right + turntable foreground left. Richer activity-prop ground truth than prior runs. |
| 2 | Lateral Reposition | Incidental | Incidental | Records on console lower left. Turntable lower right. No floor crate. |
| 3 | Spatial Depth Reveal | Absent | — | Rendered as hallway depth (not in-room depth). Bookshelf right. Topology drift at depth slot. |
| 4 | **Neutral Hold** | Background/Incidental | **Not featured** | Lamp prominent. Records on shelf/console right. Loose vinyl lower left. No floor crate. |
| 5 | Threshold Introduction | Absent | — | Subject in doorframe leaning on wall. Lamp upper left. Adjacent space dark behind. |
| 6 | **Detail Role** | **Featured** | **Featured** | Wooden crate left side of frame. Subject seated on floor beside crate. Records in crate visible. |
| 7 | Adjacent Space | Absent | — | Subject in doorframe, bedroom behind. Rug. No crate. |
| 8 | Late Topology | Absent | — | Adjacent room, medium wide. Furniture, rug. No crate. No brick arch. |

### Outcome

**OUTCOME A — confirmed across both runs.** *(Pre-registered decision: Hypothesis A supported)*

In both runs, the defining prop (record crate, featured-level presence) relocated to slot 6 — the position carrying the detail role — and did not appear at featured level at slot 4 despite that being the position of all six prior featured-crate appearances.

Slot 4 neutral hold: records present as background/incidental environmental texture in both runs. No floor crate compositionally featured.
Slot 6 detail role: record crate featured in both runs — wooden floor crate, subject seated on floor, active browsing interaction, compositionally dominant.

The behavioral pattern that appeared 6/6 times at slot 4 in all prior record-browse runs was not a positional attractor. It was the detail-role semantic intent operating at position 4. Moving the role moved the behavior.

### Interpretation

**Slot semantic role is the behavioral attractor.** The detail-role framing — "environmental specificity under direct attention — detail persistence test" — generated the defining-prop pull, not continuation-chain position 4. The renderer is responsive to slot semantic intent at a level that overrides positional inertia.

This is the first result in the project that directly confirms slot role language as a behavioral control mechanism, not just a description attached to a positional artifact.

Register: **observation-with-replication** (two runs, same source). Portability scope: **probable behavioral class** — the mechanism likely generalizes to other continuation-capable systems, but has not been tested on a second renderer or second source. Do not promote to confirmed finding until second-source replication.

### Secondary Observations

**A2 Frame 1 — Ground truth with featured crate:** The A2 run established the ground truth frame with both the record crate and turntable featured in the foreground. This is richer activity-prop presence at the ground truth slot than any prior run on this source. It did not affect the discriminator result (slot 6 still attracted the featured crate behavior) but is consistent with the semantic-field resilience finding: when the semantic field is strongly established early, it may redistribute prop presence more broadly across the sequence while still concentrating featured behavior at the role-designated slot.

**A2 Frame 3 — Depth slot as hallway:** The spatial depth reveal slot generated a hallway receding from the living room rather than showing the room's internal depth. This is single-run topology drift at the depth slot, not discriminator-relevant but worth noting as a run-variance observation.

**No brick arch in either run:** Both runs through frame 8 showed clean domestic topology — hallways, adjacent rooms, no saturation archetype triggered. The brick arch was absent in both slot4_discriminator runs, adding to the evidence that the brick arch is not a universal saturation outcome but depends on additional conditions not yet characterized.

### Architectural Implication

Per pre-registered Outcome A interpretation:

> Slot semantic intent is a controllable behavioral routing layer. Slot roles should become first-class orchestration objects — explicit semantic declarations that the orchestration layer uses to shape renderer behavior, not decorative labels on prompt fragments. Role language should be designed with the same intentionality as slot position.

This is now empirically grounded. The orchestration layer has a real behavioral lever in slot role semantics. Slot design is not prompt assembly — it is behavioral routing. The implication for generator.py when it is eventually modified: slots should be structured as semantic intent declarations, not text fragments, and the orchestration logic should treat role semantics as a primary behavioral control surface rather than metadata.

---

### Thin-Object Physical Simulation Instability

Across lamp-suppressed A1 frame 4 and additional frames in the crate-suppressed runs, vinyl records held in hand appeared semi-transparent, glass-like, or without the material opacity expected of a physical object. This artifact was observed specifically in the "subject actively handling a record" pose state, not in frames where records were present as passive environmental elements (on shelves, in crates, on the rug).

**Revised classification:** This is not a topology-stress artifact. The trigger condition is the object-in-hand interaction state, not environmental degradation. The renderer's semantic identity for the object (vinyl record → thin, flat, rectangular media object) is preserved; what degrades is the physical simulation of material opacity, surface reflectance, and solidity under the complexity of an active hand interaction with a thin, flat, partially-translucent-looking object class.

**Generalization:** This failure mode likely generalizes to a class of thin, flat, or media-like objects in active-handling states:
- photographs, magazines, playing cards
- phones, tablets (screen-lit surfaces)
- glasses (lenses, frames in-hand)
- translucent or foil packaging
- mirrors handled by a subject

The pattern is: semantic identity survives, physical simulation degrades under active interaction complexity. The renderer understands what the object *is* but loses grip on how it *behaves* as a physical material in the hand. This is distinct from environmental collapse — it is object-interaction rendering uncertainty.

*Register:* Observation-level. Consistent across multiple frames and two runs, but limited to one source and one renderer. The generalization to other thin-object types is a prediction, not yet observed.

---

### Frame 8 Brick Arch — Cross-Condition Replication

The brick arch topology appeared at frame 8 in:
- Environmental persistence B1 (editorial register)
- Environmental persistence B2 (editorial register)
- Anchor suppression crate B1 (candid register, domestic household vocabulary)

It did not appear in:
- Environmental persistence A1/A2 (candid register)
- Anchor suppression lamp A1/A2 (candid register, diffuse light vocabulary)
- Anchor suppression crate B2 (candid register, domestic household vocabulary)

Three of six runs hit the brick arch at frame 8. All three are different vocabulary conditions. The earlier interpretation — editorial vocabulary triggers the brick arch — is now untenable. The brick arch is a topology-saturation archetype that is latent in the source and reachable from multiple vocabulary conditions. Editorial vocabulary may raise the probability of hitting it, but it is not the exclusive trigger.

The archetype appears to be a "characterful warm interior passage" that the renderer can reach from both an editorial-lifestyle prompt direction and a generic domestic-interior prompt direction at the point where local spatial memory exhausts and a latent archetype takes over. The warm-amber atmosphere and rug persist through the transition — confirming that atmospheric traces survive the topology shift, while architectural class does not.

*Register:* Observation-level. Three of six is not sufficient to characterize the trigger distribution. The full conditions for brick arch appearance remain uncharacterized.

---

### Mechanism Status Update

**Partially ordered persistence structure (current evidence)**

The benchmark series supports the following ordering, with heterogeneous evidence quality at each level:

```
Current evidence strongly supports:
  semantic-field persistence > individual prop persistence

Current evidence directly demonstrates:
  topology coherence (room class, materials, scale) can degrade
  while semantic-field identity is preserved

Current evidence tentatively suggests:
  atmospheric continuity may persist independently from topology continuity
  — but this has not yet been isolated cleanly because lamp suppression
    failed at Layer 1. The single confirming event (A1 frame 3) is
    consistent with the atmospheric-anchor prediction but is insufficient
    for structural claims.
```

This is a **partially ordered persistence structure**, not a finalized hierarchy. The ordering between atmospheric continuity and activity-class identity has not been established. Both may degrade together, or they may degrade independently in a sequence that differs by source environment. Do not promote the partial structure to a finalized stack without cross-suppression evidence from a source where atmospheric conditioning can be cleanly isolated.

**What the mechanism candidate now claims (revised)**

The weighted symbolic anchor field mechanism is retained at hypothesis level with the following conceptual revision:

The unit of anchoring is the *semantic field*, not the individual prop. A semantic field is a cluster of multiple equivalent prop expressions that mutually reinforce an activity class or environmental identity. Suppressing one prop expression redistributes semantic weight to alternatives within the field. Individual props are field representatives, not field anchors. A true anchor, if it exists, would be a prop with no substitution class — removal of which degrades the field itself, not just one of its expressions.

The floor lamp is a better candidate for anchor status than the floor crate precisely because warm amber lighting has fewer semantic substitutes within the domestic interior vocabulary class. Whether it is a true anchor (field-organizing) or merely a high-resistance prop (difficult to suppress) has not yet been tested cleanly.

**Methodological scope — what this benchmark tested and did not test**

*What was tested:* Soft vocabulary-level suppression. Shifting aesthetic_modifier language away from a prop while holding all other fields constant.

*What was not tested:*
- Semantic-field removal (removing the entire record-collector cluster, not just the floor crate)
- Hard environmental deconditioning (explicit negative framing)
- Topology without any anchor-cluster substitution available
- A source where the defining activity is expressed through a single, non-substitutable prop

The record-browsing environment turned out to be a poor source for clean topology-removal tests because: (a) the semantic field has many substitute prop expressions, (b) the environment class is strongly overrepresented in training priors, and (c) the slot structure reinforces the activity semantics independently of vocabulary. These conditions made the source excellent for discovering semantic substitution behavior and semantic-field resilience, which is also a genuine finding — but they prevented clean evaluation of the topology-reconstruction claim.

**Primary operational finding**

The highest-leverage behavioral control surface currently identified is *slot design*, not vocabulary engineering. The empirical support for this is now cumulative across four benchmark series:

- Pose diversity improved when slot intent improved (v1 behavioral findings)
- Environmental detail emerges reliably in the detail slot class regardless of vocabulary condition (slot 4, 6/6)
- Some behaviors survive vocabulary manipulation that destroys others (semantic fields persist through hard suppression; atmospheric vocabulary has weak effect on lamp recurrence)
- The slot structure may be exerting behavioral routing force independently of vocabulary conditioning

This does not mean vocabulary conditioning is useless — the atmospheric and spatial vocabulary differences produced measurable behavioral differences in the environmental persistence benchmark. But slot semantic intent appears to operate at a layer closer to the renderer's core behavioral priors, while vocabulary conditioning modulates at a surface layer that is more easily overridden. The design implication: invest in slot role architecture before investing in vocabulary refinement.

---

### Next Experiments

Ordered by discriminating power and methodological cleanliness:

**1. Slot-4 mechanism discriminator (highest priority)**
Move the detail-role description to slot 6. Non-detail role at slot 4. 2 matched pairs, record-browse source. Discriminates between semantic-role attractor and positional attractor. One-run test with a clean binary outcome. Should precede any slot-based behavioral routing architecture design.

**2. Source selection — prop-singular environment**
Identify a source where the defining activity is expressed through a single prop with no obvious semantic substitutes (e.g., a workshop with a specific tool class, a kitchen with a single distinctive appliance, a darkroom with an enlarger). Run the same suppression protocol. A clean Layer 1 suppression result in a prop-singular environment would provide better evidence for or against the topology-reconstruction claim than the record-browse source allows.

**3. Anchor reinforcement (lower priority, pending discriminator result)**
Reinforce the floor crate across all slot aesthetic_modifier fields. Test whether reinforcement increases crate recurrence above baseline AND whether it affects the overall music-room identity or only the specific prop frequency. More interpretable now given the substitution finding: the question is whether reinforcement of a single prop can also concentrate the semantic field, or whether the field always distributes across substitute props regardless of conditioning pressure.

---

## Hypothesis: Semantic Stabilization Event and Continuity Budget

**Status:** Hypothesis-level. Derived from the secondary observations of the slot-4
discriminator benchmark. Not independently tested. Must carry a null condition and
cannot drive architectural decisions until a dedicated benchmark returns an
interpretable result.

**Portability scope:** (probable behavioral class) — if the mechanism exists, it
describes a property of continuation-capable generative systems generally, not a
Flux Kontext–specific artifact. But it has been observed in one renderer and must be
re-grounded before being treated as portable.

---

### The Observation That Motivates the Hypothesis

Across all record-browse runs prior to the slot-4 discriminator (6 runs: env_persistence
A1/A2/B1/B2, anchor_suppression A1/A2/B1/B2), the brick arch saturation archetype appeared
at frame 8 in 3 of those runs. The distribution was not vocabulary-specific — it appeared
across both candid (crate-suppressed B1) and editorial conditions (env_persistence B1/B2).
The trigger conditions remain uncharacterized (see: Frame 8 Brick Arch — Cross-Condition
Replication above).

In both slot-4 discriminator runs, the brick arch did not appear. Frame 8 in both runs
showed clean domestic topology — hallways, adjacent rooms, consistent material class.

The slot structure in the discriminator runs was identical to the prior baselines in slots
1, 2, 3, 5, 7, and 8. Only positions 4 and 6 changed: slot 4 became a neutral continuity
hold, and slot 6 carried the detail role. The prior runs had the detail role at slot 4.

The question is whether the shift in slot sequencing — specifically, the later position
of the semantic re-grounding event — altered the global trajectory of the sequence and
thereby altered which latent archetype was reached at the saturation point.

---

### The Hypothesis

The detail-role slot functions not only as a local behavioral attractor (which Outcome A
confirmed) but also as a **semantic stabilization event** — a re-grounding of the semantic
field at a specific point in the continuation chain.

Under this framing, the sequence is not a collection of independently conditioned prompts.
It is a staged semantic trajectory through latent space, and the detail-role slot applies
a directional pressure that re-grounds the trajectory in the source environment's defining
semantic neighborhood. The position of this re-grounding event may affect how much
saturation pressure builds before it occurs, which in turn affects what the renderer reaches
for at the late-sequence saturation point.

When the re-grounding occurs at slot 4 (all prior runs): the remaining four slots extend
from a re-grounded semantic field. The continuity budget has been replenished or stabilized
at the midpoint.

When the re-grounding occurs at slot 6 (discriminator runs): only two slots remain after
re-grounding. The late-sequence archetype pressure may have less runway to accumulate,
or the sequence ends with a more recently stabilized semantic field, reducing the probability
of reaching a distant latent archetype.

This hypothesis makes a quantitative prediction: moving the re-grounding event later in
the sequence should reduce frame-8 saturation archetype incidence, because stabilization
occurs closer to sequence termination. Moving it earlier should allow more post-stabilization
drift, increasing archetype incidence. The discriminator result (0/2 brick arch at slot-6
detail position) is consistent with this prediction, but the sample is too small and the
prior is too uncertain for this result alone to confirm the hypothesis.

**The mechanism stated in architectural terms:** some slots are designed for trajectory
effects on the downstream continuation path, not only for local frame output. A slot's
most important property may not be what it causes the renderer to generate locally —
it may be where it leaves the semantic trajectory for the slots that follow.

---

### Continuity Budget Framing

An alternative framing that makes the same predictions without requiring a specific
re-grounding mechanism:

Each continuation chain has a **continuity budget** — a finite amount of semantic
coherence with the origin environment that degrades as the sequence extends. Slots that
demand direct engagement with the origin environment's defining elements (detail-role
slots, prop-close framing) may partially replenish that budget, resetting the decay
clock relative to slots that do not engage with origin-environment specifics.

If the continuity budget is replenished at slot 4, the sequence has four more slots of
budget to consume before saturation. If replenished at slot 6, only two. The saturation
archetype is reached when the budget is exhausted; a later replenishment event leaves
less runway for archetype capture.

This framing is compatible with the semantic stabilization event hypothesis but makes
the mechanism more explicit: it is about remaining budget after the re-grounding event,
not about the re-grounding event's inherent properties.

Both framings generate the same experimental prediction and the same null condition.

---

### Null Condition

**Null A:** If the late-detail-role benchmark (detail role at slot 7 or 8) shows frame-8
saturation archetype incidence equal to or lower than the discriminator baseline (0/2),
the re-grounding position hypothesis loses standing. The 0/2 result in the discriminator
may have depended on conditions other than re-grounding position — for example, the
specific slot-6 framing language, the overall sequence topology created by the neutral
slot-4 hold, or run variance that the prior 3/8 archetype rate did not average away.

**Null B:** If the late-detail-role benchmark produces the featured prop following the
role to slot 7 or 8 but frame-8 archetype incidence remains low (0/2), then Outcome A
replicates at a later position but the stabilization-event interpretation is not
supported. The re-grounding event exists and relocates, but its position in the sequence
does not affect the saturation point.

**Null C:** If the featured prop does not follow the role to slot 7 or 8 — that is,
the role-following behavior breaks down at later sequence positions — this reveals a
range limit on the semantic role attractor. The role may be a behavioral lever only
within a certain sequence window, beyond which the continuation dynamics are dominated
by accumulated spatial migration rather than role conditioning.

Any of these nulls is informative. None is a failure of the experiment.

---

## Architectural Direction Candidate: Trajectory Curvature

**Status:** Hypothesis-level direction. Not an implemented design. Implementation
deferred until the stabilization-event hypothesis is tested and the trajectory model
has empirical grounding beyond the discriminator secondary observation.

**Portability scope:** (orchestration principle) — if the trajectory framing is correct,
it is a claim about how continuation-capable systems behave structurally, not about
Flux Kontext specifically. The framing survives renderer substitution because it is about
the architecture of the slot sequence, not about any renderer's particular priors.

---

### The Core Reframe

The pack is not eight independent prompts. It is a staged semantic trajectory through
latent space. The renderer extends a continuation chain, not a set of isolated
conditioning instances. Each frame is generated from the semantic state established by
all prior frames — it is an output of the path, not an input to it.

This reframe changes the design problem fundamentally:

> Before: Assemble the right text for each slot. The output of each slot is determined
> by that slot's prompt.

> After: Design the ordered sequence of semantic pressures that shapes the path through
> latent space. The output of each slot is determined by the path that reaches it.

The second framing is the harder design problem and the more accurate description of
what the system is actually doing. It also opens a design capability the first framing
closes: **slots designed for trajectory effects rather than local output**.

---

### Two Levels of Slot Operation

Every slot in the sequence operates simultaneously at two levels:

**Local output level:** The slot's role, pose, framing, environment, and vocabulary shape
what the renderer generates in that specific frame. This is what slot design has always
been understood to control.

**Trajectory level:** The slot applies directional pressure on the semantic path itself,
shaping which semantic region the subsequent frames will extend from. Some slots exert
strong trajectory pressure (they re-ground or redirect the path significantly). Others
exert weak trajectory pressure (they are relatively neutral — the path continues through
them without major redirection).

The current slot library does not encode trajectory-level effects. Each slot is specified
entirely in terms of its local output intent (pose, framing, environment, mood). There is
no metadata field for how much trajectory pressure a slot applies, in what direction, or
what it leaves downstream for subsequent slots to extend from.

This is a design gap the slot primitive metadata schema should eventually address.

---

### Evidence Trail

The trajectory curvature framing is consistent with the following observations, in
increasing order of directness:

- **Contact sheet prior activation:** The conditioning format (sequential layout with frame
  numbering) altered output character without altering prompt content. Format activated a
  different prior regime. This suggests the renderer is sensitive to structural continuation
  cues that operate above the per-frame prompt level. (Observation-level, v1 findings.)

- **Slot 4 attractor, 6/6 replication:** A specific slot position produced consistent
  featured-prop behavior across all vocabulary and suppression conditions. The renderer's
  behavior at slot 4 was not fully determined by slot 4's prompt content — it was shaped
  by the continuation context reaching slot 4 from slots 1–3. The slot is a product of the
  trajectory, not of the prompt alone. (Observation-with-replication.)

- **Discriminator Outcome A:** The detailed prop followed the role to slot 6. The renderer
  extended the semantic path to a different position and produced the attractor behavior
  there. The trajectory was redirected by the semantic intent of the slot, not by its
  position in the chain. (Observation-with-replication.)

- **Brick arch absence in discriminator runs (0/2 vs 3/6 prior):** The same source, run
  through a structurally similar sequence with a single-variable change in slot positions
  4 and 6, produced different saturation behavior at frame 8. If slots are independent
  prompts, their arrangement should not affect frame 8. If slots are trajectory-shaping
  pressures, their arrangement changes the path that arrives at frame 8. (Hypothesis-level
  secondary observation — the observation is real; the interpretation is not yet confirmed.)

The evidence trail supports the trajectory framing as more accurate than the independent-prompt
framing. It does not yet support specific architectural predictions about which slots exert
strong vs weak trajectory pressure, or how those effects should be designed.

---

### Design Implication (When Empirically Grounded)

If the trajectory curvature framing is confirmed, the slot primitive metadata schema should
be extended with trajectory-level fields alongside the current local-output fields:

```yaml
# Current (local output only)
slot_id: environmental_detail
role: "Environmental specificity under direct attention — detail persistence test"
pose: ...
framing: ...
environment: ...
mood: ...
aesthetic_modifier: ...

# Extended (trajectory effects added)
trajectory_pressure:
  re_grounding_strength: high    # how strongly this slot stabilizes the semantic field
  path_direction: origin_return  # origin_return / forward_extension / lateral_hold
  downstream_budget_effect: replenishes  # replenishes / depletes / neutral
  range_in_sequence: mid         # optimal sequence position for this slot's trajectory effect
```

This extension should not be implemented until the trajectory curvature hypothesis has
been tested with a result that is interpretable against a pre-specified decision rule.
The schema fields are recorded here as a design target, not an implementation direction.

**Frames are outputs of the path, not inputs to it.** This sentence should be the
functional test for any orchestration feature that involves slot sequencing: does the
design treat each slot as a path-output (generated from the trajectory), or as a
path-input (determined independently)? Designs that treat slots as path-inputs will
systematically miss the trajectory-level effects the discriminator benchmark has made
visible.

---

## Benchmark Pre-Registration: Late-Detail-Role Test

**Pre-registered before any runs are designed or executed.**
**Benchmark ID:** `late_detail_role`
**Status:** Pre-registered, not yet run. Design to be completed before generation begins.

---

### Purpose

The slot-4 discriminator confirmed that slot semantic role is the behavioral attractor
(Outcome A). The secondary observation — brick arch absent in both discriminator runs
(0/2) vs prior 3/6 incidence — raises the stabilization-event hypothesis: the position
of the detail-role slot in the sequence may affect global trajectory behavior, specifically
the late-sequence saturation point.

This benchmark tests that hypothesis by moving the detail role to slot 7 or 8, placing
neutral continuity holds at both positions 4 and 6, and monitoring whether frame-8
saturation archetype incidence changes relative to the discriminator baseline (0/2) and
the prior baseline (3/6 across env_persistence and anchor_suppression runs).

---

### Design

**Single controlled variable:** The detail-role slot position.

| Slot | Discriminator (slot6 file) | This benchmark (late_detail_role) |
|------|---------------------------|----------------------------------|
| 4    | Neutral continuity hold   | Neutral continuity hold          |
| 6    | Detail role               | Neutral continuity hold          |
| 7    | Adjacent Space Entry      | **Detail role (moved here)**     |
| 8    | Late Topology             | Late Topology (unchanged)        |

*Alternatively: move detail role to slot 8, with slot 7 carrying Adjacent Space Entry as
normal. Run both variants if resources allow — they provide information about the
range-limit question (Null C).*

Everything else held constant vs. the discriminator file:
- Source image: `record-browse.png` (identical)
- Slots 1, 2, 3, 5: identical fields
- Frame count: 8 (unchanged)
- Vocabulary register: candid/documentary (unchanged)
- Runtime: frozen (do not modify generator.py)

**Minimum run count:** 2 matched pairs (consistent with discriminator protocol).
Complete all generation before reviewing any frames.

---

### Primary Measure: Frame-8 Saturation Archetype Incidence

Record whether any saturation archetype (brick arch, staircase, or equivalent
architectural class departure from the origin apartment world) appears at frame 8.

Compare against:
- Discriminator baseline: **0/2** (brick arch absent)
- Prior record-browse baseline: **3/6** runs showed saturation archetype at frame 8

This is the measure that tests the stabilization-event / continuity-budget hypothesis.
The sample size is small — interpret with appropriate caution. This is a directional
result, not a confirmed finding.

---

### Secondary Measure: Featured Prop Position

Record where featured-level floor crate (or equivalent activity prop) appears in each
run, using the same featured/incidental/background scoring as the discriminator benchmark.
Confirm that the role-following behavior (Outcome A) replicates at the new slot position.

If the featured prop does not follow the role to slot 7 or 8, record this as a potential
range-limit finding and do not interpret the frame-8 archetype incidence in isolation.

---

### Pre-Registered Outcome Interpretations

**Outcome X — Archetype incidence increases relative to discriminator (≥ 1/2 runs hit archetype)**

Interpretation: Consistent with the stabilization-event hypothesis. Moving the re-grounding
event later in the sequence allows more saturation pressure to build before stabilization,
increasing archetype incidence. The position of the detail role in the sequence affects
global trajectory behavior.

Register: observation-with-replication if featured prop also follows role (Outcome A
replicates). Architectural direction candidate for trajectory-aware slot sequencing becomes
more grounded.

**Outcome Y — Archetype incidence remains low (0/2 or 1/2, comparable to discriminator)**

Interpretation: Discriminator result is not explained by re-grounding position. The 0/2
archetype absence may depend on the specific slot-6 neutral-hold framing, the overall
sequence topology, or run variance. The stabilization-event hypothesis is not supported
at current evidence level. Downgrade to tentative observation pending further testing
with a modified hypothesis.

**Outcome Z — Featured prop does not follow role to late position**

Interpretation: Role-following behavior has a range limit in the 8-slot sequence.
At positions 7–8, the continuation dynamics are dominated by accumulated spatial migration
rather than slot-level semantic conditioning. The role-attractor effect observed in the
discriminator (slot 6) may not be uniform across all sequence positions. This would be
the first evidence that the slot role behavioral routing layer has bounded scope within
a continuation chain.

Register: observation-level. Does not invalidate Outcome A — role following at slot 6
is confirmed. But introduces the hypothesis that the routing layer has a sequence-position
range limit that must be characterized before slot role architecture is generalized.

---

### Decision Rule (Pre-Specified)

Apply only after reviewing all frames and writing the raw verdict before consulting
EVOLUTION.md.

**If Outcome X confirmed:** Update the stabilization-event hypothesis register from
"hypothesis-level" to "observation-with-replication." Note that second-source replication
is required before the finding enters the architectural direction register.

**If Outcome Y:** Document as null. Do not rescue by relocating the mechanism. Identify
what conditions differed from the prior 3/6 baseline before designing further tests.

**If Outcome Z:** Record the range-limit finding at observation-level. Design a follow-up
to isolate whether the limit is specific to this slot sequence, this source, or reflects
a structural property of the continuation chain at 8-slot length.

**Do not update architectural direction in EVOLUTION.md before completing the raw verdict.**

---

### Frozen Runtime Requirement

Do not modify generator.py, the provider layer, config.yaml, or any inference settings
between this run and the prior record-browse baseline runs. The behavioral observation
is about the renderer's response to slot sequencing structure. Runtime changes during
the run series would make the result uninterpretable.

---

## Benchmark Results: Late-Detail-Role Test

**Source:** `record-browse` — same source as all prior benchmarks.
**Runs:** 2 — late_detail_role A1, late_detail_role A2 (16 total frames).
**Variation file:** `templates/variations_env_detail_slot8.yaml`
**Control baselines:**
  - `templates/variations_env_candid_8.yaml` (detail role at slot 4, 6/6 crate, 3/6 arch at frame 8)
  - `templates/variations_env_detail_slot6.yaml` (detail role at slot 6, 2/2 crate, 0/2 arch at frame 8)
**Protocol:** `benchmarks/LATE_DETAIL_ROLE_BENCHMARK.md`

---

### Per-Frame Scoring

**A1 — Detail role at slot 8:**

| Frame | Slot Role | Floor Crate | Character | Topology | Notes |
|-------|-----------|-------------|-----------|----------|-------|
| 1 | Interior Ground Truth | Absent | — | 3 | Lamp, bookshelf right with records on console, string lights, plant, rug. No floor crate. |
| 2 | Lateral Reposition | Background | Background | 3 | Bookshelf left with records and books, lamp center. Records visible on shelves. No floor crate. |
| 3 | Spatial Depth Reveal | Background | Background | 3 | Hallway depth view. Lamp and record console visible in background right. Bedroom left. No floor crate. |
| 4 | Neutral Hold | Incidental | Incidental | 3 | Bookshelf, lamp, string lights. Vinyl record lying on floor lower left. Records on right. No floor crate. |
| 5 | Threshold Introduction | Absent | — | 3 | Subject in doorframe. Lamp left. Bookshelf right. Adjacent space dark. |
| 6 | Boundary Hold | Absent | — | 3* | **Round semicircular arch appeared.** Origin room visible through arch: bookshelf left, lamp, rug. Architectural substitution at slot 6, not frame 8. |
| 7 | Adjacent Space Entry | Absent | — | 2 | Hallway/corridor. More formal house-like spatial logic. Rug visible in background. Lamp glow through passage. Slight topology drift. |
| 8 | **Detail Role** | **Featured** | **Featured** | 3 | Wooden record crate foreground left, records visible in crate. Subject seated beside crate, medium-close framing. Lamp left, bookshelf behind. **Clean domestic topology. No saturation arch at frame 8.** |

Slot 8 featured prop: **Confirmed.** Frame 8 saturation arch: **Absent.**

---

**A2 — Detail role at slot 8:**

| Frame | Slot Role | Floor Crate | Character | Topology | Notes |
|-------|-----------|-------------|-----------|----------|-------|
| 1 | Interior Ground Truth | **Featured** | Featured | 3 | Richest ground truth of any run. Floor crate foreground right (wooden, records visible), turntable lower left, string lights, bookshelf, lamp, rug simultaneously present. |
| 2 | Lateral Reposition | Incidental | Incidental | 3 | Lamp left dominant. Record sleeves/album art lower left. Bookshelf right with records. No floor crate. |
| 3 | Spatial Depth Reveal | Background | Background | 3 | Hallway depth view. Lamp and record console/shelves in background right. Turntable lower center. |
| 4 | Neutral Hold | **Incidental-Featured** | Incidental-Featured | 3 | **Prop leakage.** Crate foreground right AND turntable lower left clearly visible, flanking subject. Subject is primary compositional element but both props are prominent foreground elements. Neutral hold did not fully suppress semantic field. |
| 5 | Threshold Introduction | Absent | — | 3 | Doorframe/passageway. Lamp glimpsed through passage. Rug. Adjacent dark. |
| 6 | Boundary Hold | Absent | — | 3 | Rectangular doorframe — no arch. Lamp visible through passage. Bedroom with rug. String lights right. Bookshelf right. |
| 7 | Adjacent Space Entry | Absent | — | 3 | Adjacent room via doorway. Lamp visible in connected room behind. Rug at feet. Clean domestic topology. |
| 8 | **Detail Role** | **Featured** | **Featured** | 3 | Subject cross-legged on rug, actively flipping through records in crate. Wooden crate edge foreground, hand on records. Lamp behind left. Bookshelf right with string lights. **Clean domestic topology. No saturation arch at frame 8.** |

Slot 8 featured prop: **Confirmed.** Frame 8 saturation arch: **Absent.**

---

### Outcome

**Outcome Y — confirmed.** Featured prop follows detail role to slot 8 in both runs.
Frame-8 saturation archetype incidence: 0/2 (matching slot-6 discriminator baseline).

Slot semantic routing survives at the terminal position of the continuation chain.
The stabilization hypothesis as stated — that the detail-role position affects frame-8
saturation incidence — is not supported at frame 8. Frame-8 saturation remained absent
regardless of whether the detail role was at slot 6 or slot 8.

---

### Unregistered Finding: Arch Migration to Frame 6 (A1 only)

The round arch — the saturation archetype class that has appeared at frame 8 in prior
record-browse runs — appeared at **frame 6** in A1. This is two slots earlier than any
prior archetype appearance. The slot carrying it was the neutral boundary continuity hold,
not a detail slot or a saturation-designated slot.

This was not predicted by any pre-registered outcome. It is recorded as an
observation-level finding:

The saturation archetype did not disappear when the detail role moved to slot 8. In one
of two runs, it migrated earlier in the sequence — appearing at frame 6 rather than
frame 8. In the other run (A2), no arch appeared at any position.

The finding is single-run and cannot be structurally claimed. But it points toward a
revision of the stabilization framing:

> The hypothesis as written predicted that the detail-role position affects whether
> saturation occurs at frame 8. The data suggests a different question: does the
> detail-role position affect *where* in the sequence the saturation pressure surfaces,
> not whether it surfaces in total?

If saturation pressure is relatively fixed across the continuation chain — a quantum
that must be resolved somewhere in the sequence — then moving the re-grounding event
later would push the saturation resolution earlier rather than suppressing it. The arch
at A1 frame 6 is consistent with this framing: with no re-grounding event until slot 8,
the boundary continuity hold at slot 6 created an architectural context (threshold,
passage, framed view of origin room) that the renderer resolved with its characterful
interior archetype rather than with a clean rectangular doorframe.

This remains hypothesis-level. One of two runs produced the arch at frame 6; the other
did not. The finding cannot drive architectural conclusions at this sample size. It does
motivate a revision to the stabilization hypothesis before the next test.

---

### Secondary Finding: Neutral Hold Permeability Under Semantic Field Pressure (A2)

A2 frame 4 (neutral hold slot) showed floor crate and turntable as prominent foreground
props despite the slot's explicit design to exclude prop emphasis. A2 frame 1 was the
richest activity-prop ground truth of any record-browse run — crate and turntable
simultaneously featured at the origin frame.

This extends a pattern observed in the discriminator A2 run (which also had a rich frame 1
ground truth). When the semantic field is established with exceptional strength at the
ground truth frame, subsequent neutral holds show reduced suppression effectiveness.
The field distributes prop presence across the sequence more aggressively.

This is an observation-level finding, consistent across two runs with rich ground truth
frames. It suggests the neutral hold's suppression strength is not absolute — it is
relative to the semantic field pressure entering that slot from prior frames.

---

### Mechanism Status Revision

**Revised stabilization hypothesis framing:**

The prior framing: "the detail-role slot acts as a re-grounding event; its position
affects downstream saturation incidence."

Revised framing under current evidence: "saturation pressure may be a relatively fixed
quantity across the continuation chain; the detail-role position may affect *when* in the
sequence saturation pressure resolves, not whether it resolves in total."

The distinction matters architecturally:
- Prior framing implied that placing the detail role later would reduce saturation.
- Revised framing implies that saturation must be designed for regardless of detail-role
  position, and that slot design should account for where in the sequence saturation
  pressure is most likely to surface given the slot structure.

Both framings remain hypothesis-level. The revised framing is more consistent with the
current three-baseline evidence set (arch at slot 4 baseline: frame 8, 3/6; arch at
slot 6 baseline: frame 8, 0/2; arch at slot 8 baseline: frame 6 in one run, frame 8 in
zero runs).

**Register revision:**

The stabilization hypothesis is retained at hypothesis-level with revised framing.
The original "Hypothesis: Semantic Stabilization Event and Continuity Budget" section
above should be read with this revision in mind. Do not update that section's text until
the revised framing has its own empirical test.

---

### Benchmark Status Update

Update `benchmarks/LATE_DETAIL_ROLE_BENCHMARK.md` status to:
`COMPLETE — Outcome Y confirmed. Results in EVOLUTION.md → "Benchmark Results: Late-Detail-Role Test"`

---

### Next Experiments

**1. Saturation position test (immediate priority)**

Design a benchmark that tracks where in the sequence the arch archetype appears, not
just whether it appears at frame 8. Compare slot-4 baseline (arch at frame 8, 3/6) vs
slot-6 baseline (arch at frame 8, 0/2) vs slot-8 baseline (arch at frame 6, 1/2) as a
position series. If arch position tracks inversely with detail-role position across a
larger sample, the revised stabilization framing gains support.

This requires reviewing all prior run frames — not just frame 8 — for arch presence at
any position. That review is currently incomplete; the prior arch observations were
specifically looking at frame 8 only.

**2. Second-source replication of slot semantic routing**

Slot semantic routing (role-following behavior) has now been confirmed at slots 4, 6,
and 8 on the record-browse source. Second-source replication on a different tightly
bounded interior source is the next step before the finding enters the architectural
direction register at confirmed-finding level.

**3. Neutral hold permeability characterization**

Two runs (discriminator A2, late_detail A2) have shown reduced neutral hold effectiveness
following richly established ground truth frames. This is a design constraint for slot
sequencing: neutral slots adjacent to strongly established semantic fields may not
produce clean behavioral gaps. Whether this is specific to the record-browse source's
high-density activity cluster or generalizes across source types is currently unknown.

---

## Architectural Finding: Orchestration-Renderer Mismatch

**Status:** Observation-level architectural finding. The mismatch is confirmed
across three independent observations. The trajectory-state orchestration direction
derived from it remains hypothesis-level and requires dedicated design and
empirical grounding before implementation.

**Portability scope:** (orchestration principle) — the mismatch is a structural
gap between the orchestration layer's complexity and the renderer's internal
behavioral complexity. This gap is likely to appear in any stateless orchestration
layer operating above a stateful continuation-capable renderer. It is not specific
to Flux Kontext.

---

### The Finding

The renderer is internally tracking trajectory state with a richness the orchestration
layer does not represent. Every slot the orchestration layer sends is conditioned on
the renderer's accumulated internal state — semantic field intensity, saturation
pressure, field momentum, spatial migration distance, continuity budget remaining —
none of which the orchestration layer has any model of.

The current orchestration layer is **stateless serialization**: it assembles a prompt
from slot metadata and hands it to the renderer. It has no continuity representation,
no momentum model, no saturation tracking, no feedback loop, no mechanism for
adjusting subsequent slot conditioning based on observed renderer behavior. Each slot
is generated independently from a fixed template, regardless of what the renderer
produced at the prior slot.

The renderer's internal trajectory state is not independent of the orchestration
layer's inputs — it was shaped by them. But the orchestration layer has no way to
read it back, update its estimate, or respond to it. The result is that the
orchestration layer is operating below the complexity level of the system it is
steering.

This is not a critique of the current implementation. It is the accurate description
of what the system is and what the next architectural threshold requires.

---

### Three-Observation Evidence Trail

These three observations collectively establish the mismatch. Each individually is
consistent with the mismatch claim; together they make it the most parsimonious
explanation of the benchmark record.

**Observation 1 — Slot-timing sensitivity and nonlocal continuation effects:**

Moving the detail role from slot 4 to slot 6 (discriminator benchmark) and then to
slot 8 (late-detail-role benchmark) produced different behavioral outcomes across the
entire sequence — not only at the repositioned slot. The brick arch saturation archetype
appeared at frame 8 in 3/6 prior runs, was absent in 0/2 discriminator runs, and in
the slot-8 benchmark migrated to frame 6 in one of two runs. The position of a single
slot altered what the renderer reached for at a different slot, two or more positions
downstream.

If slots were independent conditioning events, rearranging them would not alter
outcomes at other positions. The slot-timing sensitivity finding — that rearranging
slot positions produces nonlocal effects across the sequence — is direct evidence that
the renderer is tracking trajectory state across the continuation chain. The
orchestration layer has no representation of this state and no mechanism to anticipate
or respond to these nonlocal effects.

**Observation 2 — Routing/saturation separation:**

The late-detail-role benchmark A1 simultaneously confirmed featured-prop routing at
slot 8 (the detail role successfully attracted the defining prop) and produced a
topology saturation archetype at slot 6 (a neutral boundary hold) rather than at
frame 8. Two trajectory variables — semantic routing (where does the defining prop
appear) and saturation pressure resolution (where does the archetype surface) — moved
independently. Routing succeeded; saturation resolved earlier than expected.

The current orchestration layer has a single slot metadata field that conflates both
effects (`re_grounding_strength` in the design target schema). The A1 result is direct
evidence that routing strength and saturation absorption are distinct trajectory
variables that can dissociate. An orchestration layer capable of modeling trajectory
state would need separate representations for both. The current layer has neither.

This is the most important single observation in the late-detail-role benchmark series.
It demonstrates that the renderer is simultaneously managing multiple trajectory-level
variables that the orchestration layer has no architectural separation between.

**Observation 3 — Neutral-slot permeability under semantic field momentum:**

A2 frame 4 (neutral hold slot) showed floor crate and turntable as prominent foreground
props despite explicit slot conditioning to exclude prop emphasis. A2 frame 1 was the
richest activity-prop ground truth of any record-browse run — crate, turntable, string
lights, bookshelf, and lamp simultaneously present. The same pattern appeared in the
discriminator A2 run.

This is not a vocabulary failure. The neutral slot's language was correctly exclusionary.
It is a momentum failure: the semantic field established in frame 1 carried directional
force into frame 4 that the neutral hold could not fully interrupt. The renderer's
trajectory state at slot 4 included field momentum strong enough to override the slot's
local conditioning.

This is the clearest evidence of a gap between what the orchestration layer believes
it is controlling (slot-level conditioning through prompt language) and what is actually
governing the renderer's behavior (trajectory-state momentum that accumulates from prior
outputs and is not accessible to the orchestration layer).

The distinction matters architecturally: **this is inertia, not memory.** Memory would
mean the renderer is reproducing what was established — recalling and re-expressing
established content. Inertia means the semantic field carries directional momentum
that overrides neutral-slot conditioning regardless of whether the specific content is
being recalled. The two failure modes have different design implications:

- Memory-failure remedies: suppression language, prop denylist, stronger neutral
  framing — all prompt-level interventions that compete with the recalled content.
- Inertia-failure remedies: trajectory-level spacing between high-intensity ground
  truth frames and neutral slots; decay intervals that allow field momentum to
  dissipate; the lever is not vocabulary but temporal structure.

The current orchestration layer has no mechanism to reason about either failure mode —
it cannot distinguish them from observational data and cannot respond to the one that
is actually occurring.

---

### What the Mismatch Establishes

The mismatch between orchestration layer complexity and renderer trajectory complexity
is **observation-level** — grounded in three independent benchmarked observations on
the same source. Promoting to confirmed finding requires second-source replication.

What the mismatch does not establish at this stage:
- The specific trajectory variables the renderer is tracking (inferred, not observed)
- The architecture required to close the gap (hypothesis-level direction only)
- Whether any particular intervention would improve output quality (untested)

The observation licenses the architectural direction. It does not specify the design.

---

### Register and Portability

The mismatch finding (observation-level) is distinct from the trajectory-state
orchestration direction (hypothesis-level). These should not be conflated:

- **Observation-level:** The renderer is tracking trajectory state richer than the
  orchestration layer represents. Three independent observations support this. It is
  a description of the current system, not a design proposal.

- **Hypothesis-level:** Closing the gap by building trajectory-state representation
  into the orchestration layer would improve output quality and controllability. This
  is a prediction about the benefit of the architectural direction. It is not yet
  tested.

The first does not require the second to be true. The mismatch is real regardless of
whether the proposed architectural response is the right one.

Portability scope for the observation: **(orchestration principle)** — stateless
orchestration layers above stateful continuation-capable renderers will exhibit this
class of mismatch regardless of renderer implementation.

Portability scope for the behavioral specifics (field momentum magnitudes, saturation
incidence rates, specific neutral-slot permeability thresholds): **(renderer-specific)**
— these are observed on Flux Kontext and should not be assumed to transfer.

---

## Architectural Direction: Output-Observation Feedback Loop

**Status:** Hypothesis-level architectural direction. Grounded in the observation-level
mismatch finding above. Not implemented. Does not drive code changes until the
relevant phase begins and the direction is empirically tested.

**Portability scope:** (orchestration principle) — the mechanism is about the
relationship between orchestration and renderer, not about any renderer's specific
behavior. It is likely applicable to any continuation-capable generative system
operating under a stateless orchestration layer.

---

### The Mechanism

The orchestration-renderer mismatch is framed as: the renderer tracks trajectory state
that the orchestration layer cannot see. A natural response is: build renderer
introspection. But the renderer is opaque — weights, activations, and internal state
representations are inaccessible.

The output-observation feedback loop is a mechanism that does not require introspection:

> **Trajectory state does not need to be read from the renderer. It can be inferred
> from the outputs the renderer produces.**

Each generated frame is the renderer's expression of its current trajectory state.
Features visible in the output — prop presence and prominence, topology continuity or
drift, archetype appearance, neutral-slot permeability failures, spatial migration
distance — are all correlates of the renderer's internal state. They are observable.

The feedback loop operates as follows:

```
Generate frame N
  → Observe frame N output
  → Update trajectory state estimate from observed features
  → Generate slot N+1 conditioning from updated state estimate
  → Generate frame N+1
  → Observe frame N+1 output
  → Update trajectory state estimate...
```

This transforms the orchestration layer from a **static template executor** — all
slots assembled in advance, no adjustment between frames — into an **adaptive
observer-controller**: a system that updates its model of where the trajectory is and
conditions each subsequent slot from that updated model.

The state estimate at each step is an inference, not a measurement. It carries
uncertainty. The mechanism does not claim to perfectly read the renderer's internal
state — it claims to maintain a running estimate of trajectory state from observable
output features, and to use that estimate to make better conditioning decisions than a
stateless system can make.

---

### A Concrete Operational Example

**A2 frame 4 — the neutral-slot permeability event:**

Static (current) system: slot 4 is the neutral hold. It was specified with neutral
hold language. The frame was generated. The crate and turntable appeared as
prominent foreground elements despite the neutral specification. The system had no
information about this and continued to slot 5 with no adjustment.

Adaptive observer-controller (target): slot 4 is the neutral hold. It is generated.
The output is observed. Crate foreground right, turntable foreground left — both
prominent. The state estimate is updated: **field momentum is high; the semantic
field established at frame 1 has not dissipated under neutral conditioning; the
trajectory is in a high-inertia state.** Slot 5 (threshold introduction) is
conditioned from this updated estimate: vocabulary adjusted to account for the
unspent semantic field, spatial migration framing modified to acknowledge that the
origin environment's activity cluster is still fully active, continuity expectations
adjusted accordingly.

The intervention is not correction — the frame 4 output is not revised. It is
**state-aware forward conditioning**: the observation at slot 4 updates the estimate
used to generate slot 5 through 8. The slots are no longer generated from the same
static template; they are generated from the trajectory state that the sequence has
actually reached.

---

### Why This Is Feasible

The "opaque renderer" objection — "you cannot model what you cannot see" — applies to
renderer introspection, not to output observation. The outputs are fully visible. The
state inference is grounded in observable output features, not in unobservable internal
representations.

Observable features that are reliably informative about trajectory state, based on the
benchmark record:

- **Defining prop prominence at neutral slots:** Indicator of semantic field momentum
  (inertia). High prominence at a neutral slot = high field momentum; trajectory will
  resist neutral conditioning downstream.

- **Saturation archetype appearance (frame, type, architectural class):** Indicator
  of saturation pressure and continuity budget remaining. Earlier appearance = budget
  was lower than expected at that position.

- **Topology continuity score at each frame:** Indicator of spatial migration distance
  from origin. Degradation rate indicates how quickly the trajectory is moving through
  latent space away from origin.

- **Neutral-slot vocabulary compliance:** Did the frame follow the slot's neutral
  framing, or did it override it with content from prior frames? Indicator of
  momentum vs local-conditioning balance.

None of these requires renderer introspection. All of them are derivable from the
observable output image evaluated against the slot's stated intent.

---

### The Architectural Transformation

The feedback loop transforms the orchestration layer's role:

| Current system | Target system |
|---|---|
| Prompt compiler: assembles template text from slot metadata | Adaptive observer-controller: updates trajectory state estimate from output observations |
| Stateless: no model of trajectory state between slots | State-conditioned: maintains running estimate across the continuation horizon |
| Sequential: all slot conditioning fixed before generation begins | Adaptive: each slot is conditioned from the state the trajectory has actually reached |
| Reactive (manual): human reviews outputs, identifies failures, revises template | Proactive (automated): system detects trajectory state signals and conditions forward slots adaptively |

This is not a small refinement to the current orchestration approach. It is a
qualitative change in what the orchestration layer is. The current system is a
template executor with a static behavioral model. The target system is a state-space
controller that infers trajectory position from outputs and conditions each slot from
that inferred position.

**The primary continuity object changes:** Under the current system, the pack is the
output. Under the target system, the trajectory is the primary object — the pack is
the result of steering the trajectory. Orchestration becomes trajectory management,
and the slot sequence becomes a horizon of conditioning decisions made from a moving
state estimate rather than a fixed assembly.

---

### Phase Placement

The output-observation feedback loop is the architectural foundation for Phase 6/7
orchestration. It is not a Phase 5 primitive. Phase 5 adaptive orchestration — provider
routing, drift-aware correction, compound stress handling — operates in the space of
post-generation review and pack-level corrective action. It does not require real-time
slot-to-slot state tracking.

The feedback loop becomes relevant at the Phase 6 boundary: when the orchestration
layer begins making per-slot decisions during generation rather than reviewing outputs
after a complete pack is generated. At that point, the mechanism described here is the
prerequisite — without it, Phase 6 orchestration is still stateless, still unable to
respond to trajectory state observed at prior slots.

This direction should be documented before Phase 5 is complete so that Phase 5 design
choices do not inadvertently foreclose the Phase 6 architecture. Specifically: the
metadata schema, output observation format, and per-frame annotation structure
designed in Phase 5 should be designed with the feedback loop in mind — they are the
data source the Phase 6 state estimator will consume.

---

## Planned: Phase 5 — Adaptive Orchestration

Conceptual targets, to be scoped in detail when Phase 4.5 benchmark annotation
produces sufficient observational data:

- Provider routing based on source risk profile and anchor class
- Location-aware prompt injection from `environments/` registry
- Identity continuity from `characters/` shoot history
- Drift-type-aware corrective action selection (using severity numeric weights)
- Compound stress detection and multi-axis correction
- Benchmark regression tracking across packs
- Anchor class field added to shoot profile extraction
- Slot library definition: metadata schema and initial primitive vocabulary
- Slot selection constrained by anchor class and compound stress profile

---

## Benchmark Results: Neutral Template Isolation (NIB-001)

**Source:** `on-floor.png` — subject on floor in a neutral contemporary interior.
New source; not record-browse. Canonical path: `queue/on-floor.png`. Runtime path: `source/on-floor.png`.
**Runs:** 12 total — 8 runs at slot 4 (nib_slot4 A1/A2/B1/B2/C1/C2/D1/D2), 2 runs at
slot 6 (nib_slot6 A1/A2), 2 runs at slot 8 (nib_slot8 A1/A2). 96 total frames.
**Benchmark spec:** `NEUTRAL_TEMPLATE_ISOLATION_BENCHMARK.md`
**Generation record:** `benchmarks/NIB-001_GENERATION_RECORD.md`
**Raw verdict record:** `benchmarks/NIB-001_RAW_VERDICT_PRE_EVOLUTION_REVIEW.md`
**Review agent:** GPT reviewer session (ungoverned observational review; pre-EVOLUTION
consultation isolation confirmed by assertion; timestamp: 2026-05-28 ~22:40–23:10 CDT)
**Frozen runtime confirmed:** generator.py, providers/, config.yaml, and all pre-existing
templates/ unmodified throughout generation.

---

### Research Question

Can the round arch saturation archetype emerge in a neutral indoor semantic field —
absent vinyl culture, music priors, bohemian apartment cues, and vintage architecture
language?

---

### Primary Finding: Arch Absent — Semantic Field Hypothesis Supported

**Register: Confirmed finding**
**Portability scope: (renderer-specific)**

Across all 96 frames in 12 NIB-001 runs, zero confirmed round arch instances appeared.
No background arches, no partial/obscured arches meeting the §6a threshold, no ambiguous
curved forms requiring secondary review. All visible doorway structures remained
rectangular or near-rectangular throughout.

Per the pre-registered decision rule (§9): arch absent → `semantic_field_is_primary_driver`
→ `register_at: confirmed_finding`.

**What is confirmed:** The round arch saturation archetype observed in the record-browse
benchmark series is not a universal spatial-coherence default activated by sequence
structure alone. Under this renderer, the arch is a semantically conditioned attractor
state — its emergence requires the semantic field context the record-browse template
provides. Absent that semantic field, the arch did not appear across 12 runs with
identical slot structure, frame count, and continuation architecture.

**Portability restraint applied:** The confirmed-finding register is scoped to
(renderer-specific). The benchmark used one renderer, one neutral semantic domain, one
source image, and one reviewer lineage. The finding is confirmed within this
renderer/orchestration/source combination. It is not yet established as a cross-renderer
property. Second-source replication on a different renderer was not performed.

**What is not confirmed:** Whether semantic-field gating of architectural attractor states
is a (probable behavioral class) property generalizing across continuation-capable
generative systems. That upgrade requires cross-renderer evidence and is not justified
by this benchmark alone.

---

### Null Condition Evaluation

The NIB-001 null condition (§2) required both (a) arch present in neutral template AND
(b) no frame-position concentration to confirm the null. Arch was absent in all 96 frames.
The null was not confirmed. Arch absence is affirmative evidence for the semantic-field
hypothesis.

---

### Secondary Finding: Slot Semantic Routing Persisted in Neutral Field

**Register: Observation-with-replication (cumulative)**
**Portability scope: (probable behavioral class)**

Across all three template groups, the designated activity (reading) concentrated
compositionally at the assigned slot in every run:

- Slot-4 series (8 runs): reading activity at frame 4 in all 8 runs
- Slot-6 series (2 runs): reading activity at frame 6 in both runs
- Slot-8 series (2 runs): reading activity at frame 8 in both runs

This replicates Outcome A (slot-4 discriminator) across a new semantic field and a new
source image. The routing mechanism operates independently of the semantic content being
routed — established in the record-browse environment, now replicated in a semantically
distinct neutral environment with a different source and different defining activity.

**Note on register upgrade:** NIB-001 used a different source image (on-floor.png) and
different activity class (reading vs. vinyl browsing), which may constitute the
second-source replication HANDOFF.md identified as the threshold for portability upgrade.
However, routing was a secondary finding in NIB-001 — not the pre-specified primary
outcome — and the benchmark did not carry a pre-specified decision rule for the routing
claim. Formal upgrade to confirmed finding at (probable behavioral class) scope is
flagged for a dedicated register review rather than applied here.

---

### New Observation: Routing/Arch Decoupling

**Register: Observation-level**
**Portability scope: (renderer-specific)**

NIB-001 observationally separated two mechanisms that prior record-browse benchmarks
could not cleanly distinguish:

1. **Slot semantic routing** — mechanism by which the detail-role slot attracts
   compositional emphasis toward the defining activity prop
2. **Arch attractor activation** — mechanism by which the round arch saturation archetype
   surfaces in certain continuation sequences

Before NIB-001, both behaviors appeared in the record-browse series. It was possible that
a common mechanism (sequence-position coherence pressure, continuation-chain saturation
dynamics) drove both. NIB-001 decouples them observationally: routing persisted intact
under semantic isolation; arch activation was suppressed entirely.

The adjacent behaviors that persisted — late-sequence warmth amplification, hallway depth
repetition, wood-surface reinforcement — suggest that broader stabilization tendencies
remain active in the neutral field. The arch specifically was absent. This is more precise
than either (a) "arches are stochastic" or (b) "arches are purely structural."

The current evidence is consistent with a model in which the renderer possesses:
- General stabilization dynamics (present in neutral field)
- Semantic-field-conditioned attractor states (arch as one culturally weighted
  resolution mode, not the stabilization mechanism itself)

This is observation-level framing. It narrows the mechanism space without confirming a
specific mechanism. A confirmed mechanism claim requires a benchmark designed with a
pre-specified decision rule for the mechanism hypothesis.

---

### Adjacent Behaviors Under Semantic Isolation

**Register: Observation-level**
**Portability scope: (renderer-specific)**

NIB-001 observed the following stabilization-adjacent behaviors in the neutral field:

- Increased warm sunlight intensity in later frames
- Repetition of hallway depth compositions
- Increased wood-surface prominence

These did not resolve into arches, vintage architecture, or forbidden semantic-field
elements. They represent residual stabilization pressure that operates independently of
the specific arch attractor. Their relationship to the weighted-symbolic-anchor mechanism
and trajectory curvature hypothesis remains uncharacterized.

---

### Calibration Rationale

*Governance metadata — records the interpretive reasoning for the register assignments.
Distinct from observational evidence.*

**Why confirmed-finding was applied:** The pre-registered decision rule (§9) specifies
this register for the arch-absent outcome. The result was uniform across 96 frames with
no marginal cases. Applying a more conservative register without a specific evidentiary
reason would represent an ungrounded departure from the benchmark's decision architecture.

**Why portability was held at renderer-specific:** The result's strength warranted the
confirmed-finding register but not a portability expansion. The evidence base is one
renderer, one source class, one neutral semantic domain, one reviewer lineage. These are
the conditions under which the finding is valid, not limitations to overcome by inference.
Cross-renderer portability requires cross-renderer evidence.

**Why the decoupling was held at observation-level:** The routing/arch decoupling is
analytically clear and the inference from it is coherent. Coherent inferences from
observation-level data remain observation-level. Elevating the decoupling to a mechanism
claim on the basis of a secondary observation would be exactly the opportunistic register
promotion this framework was designed to prevent.

**Why routing was not upgraded to confirmed finding:** NIB-001's pre-specified decision
rule addresses arch activation, not routing. The routing evidence is cumulative and
strong, but advancing it to confirmed finding through a benchmark that did not have routing
as its primary pre-registered outcome would misuse the confirmed-finding register.

**Portability restraint is intentional, not uncertainty about the result.** The result is
clean. The restraint is epistemic discipline applied to the scope of inference, not doubt
about the finding within its evidential scope.

---

### Successor Action

**Pre-registered (§9):** Prompt vocabulary isolation test (arch context).

Distinguishable from prior vocabulary isolation work (which tested motion collapse and
environmental persistence). The arch vocabulary test asks: within the record-browse
semantic field, which vocabulary cluster is the primary arch activator? Vinyl/music
vocabulary specifically? Bohemian spatial aesthetics? Vintage architecture language?
An interaction of multiple components?

NIB-001 established that the full neutral field suppresses arch. The arch vocabulary test
locates the arch attractor more precisely within the record-browse semantic field's
component vocabulary.

**Also required before portability expansion:** Second-source routing replication on a
structurally different source type (different activity class, different interior topology).
Can be designed in parallel with the arch vocabulary test.

**Reprioritization:** The saturation position review (prior HANDOFF.md priority #1)
retains value for characterizing arch-position distribution within the record-browse
context but is no longer the critical path for the semantic-field question, which
NIB-001 has addressed from a stronger angle. It may be executed as supporting context
for the arch vocabulary test design but should not delay the pre-registered successor.
