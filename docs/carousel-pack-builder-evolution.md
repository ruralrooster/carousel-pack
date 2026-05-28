# Carousel Pack Builder — Architecture Evolution
*Design document. Not an implementation guide. Last updated: 2026-05-22*

This document captures the architectural direction for the Carousel Pack Builder beyond Phase 2,
so the current schema remains extensible and we avoid assumptions that will need to be unwound later.
Nothing here requires immediate implementation.

**Phase 3 scope (next):** Operational quality-of-life — ZIP export, `--regenerate`, `--continue`,
folder watcher, async batching. Character structure, identity references, and the aesthetic
treatment layer are Phase 4 and beyond. This document is a design compass, not a sprint plan.

---

## System Identity

> This is not an AI image generator.
> It is an **AI-native cinematic production system**.

The emphasis is on: coherence, continuity, aesthetic consistency, metadata integrity,
reusable creative identity systems, and scalable organizational structure.
The output should feel like it came from a photographer and art director working together —
not from a slot machine.

> **The orchestration layer is the persistent product.**
> **Render engines are interchangeable execution layers.**

This is the most important architectural principle. The generation model is not the system —
it is the rendering substrate underneath the system. The system is the continuity supervision,
the shot planning, the anchor management, the metadata propagation, the provider routing.
All of that survives and compounds in value as render engines evolve and swap.
See Section 15 for the full elaboration of this boundary.

---

## Core Mental Model Shift

The system is evolving from a **file processor** into a **character-consistent creative production system**.

The distinction matters for every design decision:

| Old mental model | Evolved mental model |
|---|---|
| Process an image | Produce from a character's identity |
| Source folder of images | Characters with intake folders |
| Generate continuations | Direct a cinematic shoot |
| One reference per run | Layered context — identity + shoot + environment + style |
| Flat batch output | Organized creative productions |

The two-zone rule that should never change:

> **source/ = raw intake** (humans drop things here, no organization required)
> **output/ = organized creative productions** (the system creates this structure)

---

## Permanent Design Principles

These are not preferences. They are constraints that should be treated as laws across
all future phases. If a proposed feature violates one of these, the feature needs to change,
not the principle.

**1. The drop zone stays dumb.**
`shoots/` requires no naming conventions, no sub-folders, no metadata files, no registration
steps. Users drop photos and run the command. The system figures the rest out.
Any "organizational intelligence" belongs in the output pipeline, not the intake folder.
This rule protects the workflow from becoming a burden.

**2. Idempotency at every layer.**
Running the system twice on identical inputs produces identical results.
No surprise regenerations, no duplicate packs, no stale cache states.
Caching is hash-based (content-addressed), never time-based.

**3. All outputs are locally readable without tooling.**
Every metadata file, profile, and generation record is human-readable JSON or Markdown.
No database server required to inspect outputs. No external service required to audit history.
The file system is the source of truth.

**4. Graceful degradation, never hard requirements.**
If identity references don't exist → fall back to shoot image only.
If environment references don't exist → model invents freely.
If character.md doesn't exist → generic caption voice.
The system should work on the first run with zero configuration beyond API keys.

**5. Variation templates are character-agnostic.**
The carousel arc (Natural / Candid / Editorial / Lifestyle) applies universally.
Per-character aesthetic preferences live in `character.md` as modifiers,
not as parallel slot definitions.

**6. The prompt is assembled, not written.**
No prompt should ever be hand-authored for a specific run.
Every word in every generation prompt is derived from structured sources:
identity profile, shoot context, environment description, style definition, variation slot.
This is what makes the system scalable and auditable.

---

## 1. Character-Centric Source Structure

### Target Schema

```
source/
  jess/
    character.md                         # Character identity, voice, aesthetic rules
    identity/
      identity_reference_01.jpg          # Multi-angle likeness anchors
      identity_reference_02.jpg
      identity_reference_03.jpg
    shoots/                              # Simple drop zone — no sub-folders needed
      IMG_4812.jpg
      IMG_4813.jpg
    environments/                        # Optional — recurring location references
      office/
        environment_reference_01.jpg
        environment_reference_02.jpg
        environment.md
      balcony/
        environment_reference_01.jpg

  sarah/
    character.md
    identity/
      identity_reference_01.jpg
    shoots/
      IMG_5821.jpg
```

### Key Design Rules

**shoots/ is a drop zone.** No sub-folders. No naming conventions. No session metadata.
Users drop photos into `shoots/` the same way they currently drop them into `source/`.
All organizational intelligence lives in `output/`, not `source/`.

**characters/ are discovered, not configured.** Any directory inside `source/` that contains
a `shoots/` subfolder is treated as a character. The system walks `source/` and builds
a character list at runtime. No manifest file, no registration step.

**Backward compatibility.** A flat `source/` folder (no character subdirectories) should
continue to work as a default/anonymous character, equivalent to `source/_default/shoots/`.
Phase 2 code should not need to change to support the evolved structure — only the scanner
needs to learn the new layout.

---

## 2. Identity Reference Sets

### Purpose

Multiple reference images per character address the hardest problem in continuation
generation: **the model has only seen the subject from one angle, in one lighting situation,
with one expression.** When a variation calls for a profile angle or different lighting,
the model has nothing to anchor on.

Identity references are:
- Stable, persistent, reusable across all shoots
- Multi-angle, multi-expression, multi-lighting
- The answer to "who is this person?" not "what is she wearing today?"

### Identity vs. Shoot Image — Precise Distinction

```
identity/reference_01.jpg     WHO the subject is
  → face structure, skin tone, hair texture, body proportions,
    distinguishing features, characteristic expressions

shoots/IMG_4812.jpg           WHAT this session is
  → current outfit, current location, current lighting,
    current mood, current styling choices
```

This separation allows a future where identity references accumulate over time
(added once, used forever) while shoot images flow in and out per production.

### Context Assembly Strategy

The current `profiler.py` analyzes one image. The evolved profiler needs to assemble
a richer subject context from multiple sources:

**Step 1 — Identity synthesis (if identity/ exists):**
Pass all identity reference images to GPT-4o in a single call.
Ask it to synthesize a comprehensive, angle-aware subject description:

```
"You are looking at multiple reference photos of the same person.
Synthesize a single, detailed subject description that captures
consistent physical attributes across all angles and lighting conditions.
Focus on: face structure, distinguishing features, hair texture,
skin tone, body proportions. Note any features that vary by angle.
Be specific enough that a photographer could maintain continuity
across a long shoot."
```

This synthesis becomes the `subject` block in the shoot profile, replacing
the single-image extraction. It is stored once per character in
`source/jess/identity_profile.json` (cached, only regenerated when identity/ changes).

**Step 2 — Shoot context (always):**
Analyze the active shoot image for: current outfit, current setting, current lighting,
current mood. This becomes the `shoot`, `style`, and `environment` blocks.

**Step 3 — Merge:**
The final context object is identity synthesis + shoot context. The generator prompt
draws subject description from identity synthesis and session details from shoot context.

**Fallback behavior:**
If no `identity/` folder exists, fall back to the current behavior: extract
everything from the shoot image alone. The system degrades gracefully.

### Multi-Image API Challenge

Most generation APIs (including fal.ai Flux Kontext Pro) accept **one** reference image,
not a set. This is the technical constraint identity references must work around.

Options in priority order:

1. **Richer text description** (current feasible approach): Use GPT-4o to analyze all
   identity references and produce a highly detailed text description. The generation prompt
   carries the subject description as text, not as additional images.
   *Works today. Adds meaningful consistency without API changes.*

2. **Reference composite** (near-term): Generate a 2×2 or 3×3 montage of identity
   references as a single image. Pass the composite as the reference.
   *Loses per-image detail but exposes all angles to the model. Mixed results.*

3. **IP-Adapter / ComfyUI** (local, v2): With a local ComfyUI pipeline,
   IP-Adapter accepts multiple reference images with individual weights.
   This is the highest-quality path for multi-reference identity consistency.
   *Requires local GPU setup. Best long-term option.*

4. **Embeddings / vector memory** (future): Pre-compute face embeddings from identity
   references using InsightFace or similar. Inject at generation time via
   ControlNet-Face or InstantID.
   *Research territory. Not needed until local pipeline exists.*

For Phase 3, option 1 is the right call. Design the schema now for options 2–4 later.

---

## 3. Optional Environment Reference Sets

### Purpose

Environments are the "supporting character" in lifestyle content. An `office` that appears
in multiple shoots should look like the same office — same wall color, same light quality,
same furniture arrangement.

Without environment references: the model invents a generic "office" every time,
and it changes between shoots.
With environment references: the model anchors on a specific, recurring space.

### Schema

```
source/jess/environments/
  office/
    environment_reference_01.jpg     # Wide establishing shot
    environment_reference_02.jpg     # Detail/corner shot
    environment.md                   # Optional text description
  balcony/
    environment_reference_01.jpg
  studio/
    ...
```

### environment.md Format (future)

Environment references are not aesthetic mood inputs — they are **sparse spatial observations**.
Each reference image is a partial view of a persistent space from a known vantage point.
The more angular coverage provided, the more the model shifts from free semantic hallucination
("what offices generally look like") toward constrained spatial inference ("what this specific
office probably looks like from this angle"). This is the transition from generative sampling
to partial scene reconstruction, and it is why camera-position metadata belongs in the schema
from the beginning rather than as a later addition.

```markdown
# Office

## Spatial Description
Natural directional light from west-facing windows, afternoon.
Warm white walls, exposed brick accent wall on north side.
Vintage wood desk, dark walnut finish, slightly cluttered.
Monstera plant, large, left of frame when facing window.
Gallery wall of 8–10 film photos, mismatched frames, black and white.
IKEA KALLAX shelving unit, right side, books and plants.
Warm ambient: desk lamp with Edison bulb.
Recurring props: ceramic mug, open journal, film camera on desk.

## Reference Images
# Each entry records the approximate camera position for that reference image.
# This metadata is what transforms references from "mood examples" into
# spatial constraints — enabling future multi-view consistent providers to
# infer geometry rather than sample from the semantic prior.

- environment_reference_01.jpg
  position: wide establishing shot from doorway, facing west toward window wall
  height: standing eye level (~5.5ft)
  coverage: full room width visible, desk centered, window right background

- environment_reference_02.jpg
  position: northwest corner, facing southeast toward bookshelf and desk
  height: standing eye level
  coverage: bookshelf full height left, desk partial right, brick wall background

- environment_reference_03.jpg  # if available
  position: desk level low angle, facing north toward gallery wall
  height: ~3ft seated/low
  coverage: gallery wall full, ceiling partial, monstera left edge
```

When only one or two reference images exist, include them with position notes.
Partial spatial coverage is more useful than no coverage — even a single reference with
position metadata constrains the model's hallucination range versus a reference with no
positional context.

### Behavior Design

Environment references are **opt-in per shoot.** The generator does not assume
an environment should be maintained — the user signals it via the command:

```bash
# Future Phase 3+ command
python main.py pack --character jess --environment office
```

Or eventually via conversational shorthand:
```
"generate 3 more in the office"
"balcony version"
"rooftop — same vibe as last set"
```

When an environment is specified:
1. Load environment references → GPT-4o synthesis → environment description text
2. Inject into generation prompt alongside subject context and shoot context
3. Record environment used in metadata.json for future pack continuity

When no environment is specified: generation behaves as today — shoot image provides
the setting context, model invents freely within that aesthetic.

---

## 4. Multi-Character Scene Support (Future Path)

### Schema Compatibility

The character-centric `source/` structure is inherently multi-character:

```
source/
  jess/
  sarah/
  mike/
```

The system discovers characters by walking `source/`. Nothing prevents two characters
from existing simultaneously. This requires no schema change.

### What Needs Architectural Space

Future scene commands will reference multiple characters by name:

```bash
# Possible future syntax
python main.py scene --characters jess,sarah --environment office
python main.py scene --characters jess,mike --vibe "rooftop golden hour"
```

The scene pipeline is a distinct production type from a solo pack. Design notes
to preserve now:

- **Character context objects** should be first-class, not embedded in pack metadata.
  `character_context = load_character(name)` should be a clean function call
  that returns an assembled context object: identity profile + character.md rules.

- **The prompt builder** should accept a `characters: list[CharacterContext]` parameter,
  not a single `profile: dict`. Even when it's always a list of one today,
  the signature should not foreclose lists of many.

- **Output structure** should accommodate scene productions:

```
output/
  jess_pack_2026-05-22/          # Solo pack (current)
  jess_sarah_office_scene_01/    # Future scene production
```

- **Multi-subject API approach**: When two characters must appear in one frame,
  the reference-image-guided model approach may not be sufficient. This is where
  local ComfyUI with multiple IP-Adapter inputs, or future API developments (Flux
  multi-subject Kontext), become necessary. Plan for it; don't build it yet.

---

## 5. Context Priority Hierarchy

This defines how the prompt builder should assemble context when all sources are present.
Each layer answers a distinct question. Later layers supplement but do not override earlier ones.

```
Priority 1 — Identity References                          WHO
  Source:    source/{character}/identity/*.jpg
  Question:  Who is this person?
  Contains:  face structure, body proportions, skin tone,
             distinguishing features, characteristic expressions
  Stability: permanent — accumulates over time, rarely changes
  Prompt role: SUBJECT block — the locked description of the person

Priority 2 — Active Shoot Image                           WHAT (this session)
  Source:    source/{character}/shoots/{image}.jpg
  Question:  What is this shoot?
  Contains:  current outfit, current location, current lighting,
             current mood, current styling choices
  Stability: per-session — disposable after the pack is generated
  Prompt role: SESSION block — what this specific shoot is

Priority 3 — Environment References                       WHERE
  Source:    source/{character}/environments/{name}/*.jpg
  Question:  Where does this take place?
  Contains:  recurring location details — furniture, light, walls, props,
             spatial relationships, recurring objects
  Stability: semi-permanent — evolves slowly as spaces change
  Prompt role: ENVIRONMENT block — the specific place this shoot inhabits
  Optional:  yes — omit freely; model invents when not specified

Priority 4 — Aesthetic Treatment / Style                  HOW IT LOOKS
  Source:    styles/{style_name}/ (future global library)
             or --style flag at runtime
  Question:  What is the visual language of this production?
  Contains:  color grade, film stock, lighting treatment, era/mood cues,
             camera simulation, grain, contrast philosophy
  Stability: reusable across characters and environments
  Prompt role: STYLE block — the photographic treatment applied over everything
  Optional:  yes — omit for a neutral/natural default
  Examples:  warm_film_editorial, rainy_cinema, y2k_flash,
             luxury_rooftop, disposable_camera, analog_documentary,
             high_fashion_studio, cyberpunk_neon

Priority 5 — character.md                                 CREATIVE DIRECTION VOICE
  Source:    source/{character}/character.md
  Question:  How does this character want to show up?
  Contains:  brand voice, style preferences, caption tone, always-avoid rules,
             preferred hashtags, recurring themes, aesthetic sensibility
  Stability: slow-moving — updated deliberately
  Prompt role: CREATIVE DIRECTION — informs caption generation and aesthetic
               modifier choices; not injected raw into generation prompts;
               shapes how the captioner and prompt builder interpret other layers
  Optional:  yes — generic defaults when absent

Priority 6 — Variation Templates                          FRAME DIRECTION
  Source:    templates/variations.yaml
  Question:  What is this specific frame doing in the carousel sequence?
  Contains:  pose, framing, composition, movement, energy for this slot
  Stability: per-run configurable; character-agnostic
  Prompt role: FRAME DIRECTION — the composition and pose of this individual image
```

### Why the Aesthetic Treatment Layer Is Its Own Tier

The key insight: the same character, in the same environment, can produce radically different
productions depending on visual treatment. Identity, environment, and style are **orthogonal axes**.

```
jess + office + warm_film_editorial   →  one production
jess + office + rainy_cinema          →  a completely different production
jess + office + y2k_flash             →  another world entirely
```

This is not a variation slot concern (slots handle composition within a production).
This is not a character.md concern (that handles voice and brand direction).
Style is its own layer — applied after character and environment are assembled,
before the variation slot determines the individual frame.

### Prompt Assembly Sketch (Future)

```python
def build_context(
    character: str,
    shoot_image: Path,
    environment: Optional[str] = None,
    style: Optional[str] = None,
) -> Context:
    return Context(
        subject     = load_identity_profile(character),            # P1 — cached
        session     = extract_shoot_context(shoot_image),          # P2 — per-run
        environment = load_environment(character, environment),     # P3 — optional
        style       = load_style(style),                           # P4 — optional
        character   = load_character_md(character),                # P5 — optional
    )

def build_prompt(context: Context, slot: VariationSlot) -> str:
    # Assembles in priority order — each layer adds specificity
    # The prompt is derived, never hand-authored
    ...
```

---

## 6. Aesthetic Treatment / Style Layer (Future — Do Not Implement Yet)

### Concept

A style is a reusable, named visual treatment that can be applied to any character
in any environment. It is completely orthogonal to who is in the frame and where.

```
styles/
  warm_film_editorial/
    style.md
  rainy_cinema/
    style.md
  y2k_flash/
    style.md
  luxury_rooftop/
    style.md
  disposable_camera/
    style.md
  analog_documentary/
    style.md
```

### style.md Format (Proposed)

```markdown
# Style: Warm Film Editorial

## Visual Treatment
- Color grade: warm, golden, slight desaturation in shadows
- Film stock feel: Kodak Portra 400 — soft highlights, warm mids, lifted blacks
- Grain: fine, subtle, visible in shadow areas
- Contrast: medium — neither crusty nor flat

## Lighting Language
- Quality: soft and directional, diffused natural preferred
- Temperature: warm (3200–4500K feel), never cool-toned
- Shadows: open, never crushed black

## Camera / Lens Simulation
- Focal length feel: 35mm or 50mm prime
- Depth of field: shallow, background renders soft
- Sharpness: tack sharp on subject eyes, falls off naturally

## Mood
- Feeling: nostalgic, warm, present, real
- Era: contemporary but with analog soul
- Energy: relaxed and intentional, never frantic

## Prompt Modifiers
- Include: "Kodak Portra 400 film simulation, warm color grade,
  soft natural light, analog warmth, fine grain, cinematic realism"
- Avoid: "HDR, oversaturated, neon, cool blue tones, digital sharpness"
```

### Style as a Temporal Modifier (Future)

Styles can also be applied as environmental transformations rather than just visual treatments —
shifting the temporal or meteorological context of a shoot:

```
--style rainy_cinema         # Same location, overcast and rain
--style golden_hour          # Same location, end-of-day warm light
--style midnight              # Same location, night
--style overcast_morning     # Same location, soft flat morning
```

This is the foundation for concepts like:
"same shoot but nighttime/rain" or "Barton Springs summer vibe" applied as a style modifier
rather than a location change.

---

## 7. Platform and Export Flexibility (Future — Do Not Implement Yet)

The system currently produces one aspect ratio per run (default 4:5 Instagram portrait).
Future platform-aware export should support:

```
Platform presets:
  instagram_portrait   →  4:5  (1080×1350)
  instagram_square     →  1:1  (1080×1080)
  instagram_story      →  9:16 (1080×1920)
  twitter_landscape    →  16:9 (1200×675)
  linkedin_post        →  1.91:1
  print_square         →  1:1  at high DPI
```

A single pack run could eventually export to multiple aspect ratio targets from one generation,
using the generated image as a base and cropping/compositing to platform specs.

The metadata.json schema should eventually record `aspect_ratio` per image (already does)
and `platform_exports` as an array of derived assets per source generation.

**When this matters:** Not until the pipeline is proven stable at the single-platform level.
The right time to add platform flexibility is when a user says "I want this for Stories too."

---

## 8. character.md Schema (Proposed)

```markdown
# Character: Jess

## Identity
- Full name for captions: Jess
- Brand voice: warm, confident, unpretentious, Austin-grounded
- Avoid: filters, obviously AI-generated feels, overly posed looks

## Visual Style
- Aesthetic: casual-elevated, cinematic realism, editorial lifestyle
- Color palette tendencies: warm neutrals, earth tones, soft denim
- Avoids: loud prints, overly trendy pieces, heavy saturation
- Often wears: linen, denim, canvas sneakers, minimal jewelry

## Caption Voice
- Tone: personal, conversational, quietly confident
- Avoids: excessive hashtags, forced positivity, follower-bait phrasing
- Preferred CTA style: invitational, not urgent ("save this" not "COMMENT NOW")
- Signature themes: slow living, creative work, Austin culture, analog habits

## Shoot Preferences
- Preferred times: golden hour, overcast morning
- Preferred settings: interiors with natural light, outdoor Austin locations
- Preferred aesthetic modifiers: film grain, natural color grade, shallow DOF

## Generation Notes
- Always specify: warm skin tones (not cooled), natural expression
- Always avoid: oversharped skin, synthetic hair detail, "model pose" stiffness
- Subject should feel: present and real, not performative

## Hashtag Seeds
#austinlife #slowliving #editorialstyle #lifestylephotography #analoglife
```

---

## 9. Output Structure Evolution

### Current (Phase 2)

```
output/
  IMG_4812_pack/
    original.jpg
    carousel_01.jpg  through  carousel_04.jpg
    shoot_profile.json
    caption_pack.md
    metadata.json
```

### Evolved (Phase 3+)

```
output/
  jess/
    2026-05-22_IMG_4812/
      original.jpg
      carousel_01.jpg  through  carousel_04.jpg
      shoot_profile.json       # session-level context (outfit, lighting, location)
      identity_profile.json    # character-level context (cached from identity/)
      caption_pack.md
      metadata.json
    2026-05-28_IMG_5103/
      ...

  sarah/
    2026-06-01_IMG_6201/
      ...
```

The date prefix in output folder names provides natural chronological ordering.
The character sub-folder allows a future dashboard to show all of Jess's productions
as a coherent portfolio rather than a flat pile of packs.

### metadata.json Evolution

The existing schema extends cleanly. New fields to add when character support lands:

```json
{
  "pack_id": "jess_2026-05-22_IMG_4812",
  "character": "jess",
  "version": 1,
  "source_image": "IMG_4812.jpg",
  "identity_references_used": ["identity_reference_01.jpg", "identity_reference_02.jpg"],
  "identity_profile_version": "sha256:abc123",
  "environment_used": "office",
  "environment_references_used": ["environment_reference_01.jpg"],
  "character_md_version": "sha256:def456",
  "context_priority": ["identity", "shoot", "environment", "character_md", "variation"],
  "...": "existing fields unchanged"
}
```

---

## 10. Codebase Changes Required (When the Time Comes)

| Current module | Evolution needed |
|---|---|
| `scanner.py` (planned) | Learn character-centric `source/` layout; discover characters by folder structure |
| `profiler.py` | Become `context_builder.py`; accept identity/ folder + shoot image; synthesize multi-image subject profile; cache identity_profile.json |
| `generator.py` | Prompt builder accepts `Context` object (not flat `profile` dict); assembles SUBJECT + SESSION + ENVIRONMENT + STYLE + VARIATION blocks |
| `captioner.py` | Accept `character_md` as additional input; honor brand voice, caption preferences, hashtag seeds |
| `db.py` | Add `character`, `style` columns to `processed_images`; add `characters` and `identity_profiles` tables |
| `main.py` | Add `--character`, `--environment`, `--style` flags; keep anonymous/flat mode for backward compat |
| `config.yaml` | Add `characters_root`, `styles_root`, `identity_cache_ttl` settings |
| `templates/variations.yaml` | No change needed — slots remain character-agnostic |
| `styles/` (new) | Named style directories each with a `style.md` defining visual treatment |

---

## 11. What Not to Change Prematurely

A few things that should stay as-is regardless of how the system grows:

**The shoots/ drop zone must stay simple.** No sub-folder requirements, no naming conventions,
no metadata files that must be created before a shoot image will be processed. The "drop and run"
workflow is a core value of the system.

**Variation templates stay character-agnostic.** The carousel arc (Natural / Candid / Editorial /
Lifestyle) applies to any character. A character's `character.md` may suggest aesthetic
modifiers, but the slots themselves should not become per-character.

**Idempotency must hold at every layer.** Running the system twice on the same inputs should
produce the same result. Identity profile caching must be hash-based (invalidate when
identity/ contents change, not on a timer). Environment descriptions must be cached similarly.

**The system should never require internet to inspect its own outputs.** All metadata,
profiles, and generation records must be fully readable locally as JSON and Markdown.
No database server, no external metadata service.

---

## 12. Codename Suggestion

As this evolves from a pack generator into a character-consistent production system,
it may warrant a distinct name. A few options to consider:

- **Frame** — clean, photographic, memorable
- **STILL** — photography feel, implies permanence and continuity
- **SHOOT** — action-oriented, familiar creative vocabulary
- **PERSONA** — emphasizes the character-centric model
- **CAST** — implies multiple characters, production scale

Or it stays Carousel Pack Builder — the name is accurate and self-explanatory.

---

---

## 13. Provider Abstraction Layer (Phase 4 Groundwork)

### Core Principle

> The system itself is the product. Providers are interchangeable engines underneath it.

This is no longer a future-proofing consideration — it is the primary architectural seam
of the system. The provider abstraction boundary defines where the persistent production
intelligence ends and the stateless render execution begins. Every design decision in the
orchestration layer should be made with this boundary in mind.

The interface must be designed in Phase 4, before the codebase grows further against
Flux-specific assumptions. It does not need to be fully implemented — but code written
in Phase 4 and beyond should be written against the interface, not directly against
the Flux API. Coupling that forms before the abstraction boundary is established is the
most expensive coupling to remove later.

The orchestration layer — context assembly, variation routing, metadata tracking,
folder management, caption generation — should be entirely provider-agnostic.
`generator.py` calling `fal_client.subscribe("fal-ai/flux-pro/kontext", ...)` is an
implementation detail, not an architectural identity.

### Why This Matters

Different providers have meaningfully different strengths:

| Provider | Strength | Limitation |
|---|---|---|
| fal.ai Flux Kontext | Cinematic realism, reference-guided | Moderate moderation strictness |
| SDXL / Pony | Stylized, anime, creative | Less photorealistic |
| ComfyUI (local) | Max consistency, IP-Adapter multi-ref | Requires GPU, complex setup |
| Ideogram | Typography, text in images | Not ideal for portrait continuation |
| OpenAI gpt-image-1 | Fast, accessible | No reference-image grounding |
| Alternate providers | Editorial/fashion/swimwear tolerance | Provider-specific |

**The key editorial/fashion use case:** Legitimate swimwear, athletic, and fashion editorial
workflows are frequently over-moderated by major providers. The goal is not explicit content
generation — it is supporting professional creative workflows that some providers treat as
violations. A provider abstraction layer lets the system route specific style contexts to
providers with appropriate capability profiles without coupling the whole system to one
provider's moderation stance.

### Target Architecture

```
providers/
  base.py                  # Abstract base class / interface
  fal_flux_kontext.py      # Current default provider
  openai_images.py         # Future: gpt-image-1 for fast iterations
  comfyui_local.py         # Future: local GPU, IP-Adapter, InstantID
  ideogram.py              # Future: typography/design use cases
  provider_x.py            # Placeholder for alternate providers
```

### Provider Interface (Sketch)

```python
# providers/base.py
from abc import ABC, abstractmethod
from pathlib import Path

class ImageProvider(ABC):
    """
    All image generation providers implement this interface.
    The orchestrator calls generate() and knows nothing about
    the underlying API, authentication, or model specifics.
    """

    @property
    @abstractmethod
    def name(self) -> str:
        """Human-readable provider name for logging and metadata."""

    @property
    @abstractmethod
    def capabilities(self) -> dict:
        """
        Declare what this provider supports.
        Example: {"reference_image": True, "multi_reference": False,
                  "aspect_ratios": ["1:1", "3:4", "4:5", "9:16"],
                  "moderation": "standard"}
        """

    @abstractmethod
    def generate(
        self,
        prompt: str,
        reference_image_path: Path,
        output_path: Path,
        aspect_ratio: str = "3:4",
        output_format: str = "jpeg",
        **kwargs,
    ) -> dict:
        """
        Generate one image. Return metadata dict with at minimum:
        model, prompt, seed, generation_time_ms, result_url.
        Raise BlockedImageError if output is detected as invalid.
        """
```

### Routing Configuration (Future config.yaml)

```yaml
providers:
  default: flux_kontext

  routing:
    cinematic_editorial:
      provider: flux_kontext
    swimwear_editorial:
      provider: provider_x          # Alternate with appropriate capability profile
    ultra_consistent_character:
      provider: comfyui_local       # Local IP-Adapter for maximum likeness lock
    stylized_anime:
      provider: pony_sdxl
    fast_iteration:
      provider: openai_images       # Quick drafts, lower cost

  fallback_chain:
    - flux_kontext
    - openai_images                 # Try this if primary fails
```

### Provider Capability Metadata

Each provider declares its own capabilities. The orchestrator reads these to:
- Validate that a requested style route is compatible with the selected provider
- Warn when routing would send an unsupported aspect ratio to a provider
- Choose the correct reference-image strategy (single image, composite, text-only)

```python
# Example: fal_flux_kontext.py
class FalFluxKontextProvider(ImageProvider):
    @property
    def capabilities(self) -> dict:
        return {
            "reference_image":   True,
            "multi_reference":   False,       # Only one reference image accepted
            "aspect_ratios":     ["1:1", "3:4", "4:5", "16:9", "9:16"],
            "moderation":        "standard",  # Will reject some editorial content
            "local":             False,
            "cost_per_image_usd": 0.06,
        }
```

### Migration Path

The migration from the current tight coupling is straightforward:
1. Extract the fal.ai API calls in `generator.py` into `providers/fal_flux_kontext.py`
2. `generator.generate_continuation()` becomes `provider.generate()`
3. The orchestrator (`main.py`) selects the provider from config at startup
4. All existing metadata, logging, and error handling stays in the orchestrator

No behavior changes for existing users — the default provider produces identical output.
The abstraction layer is invisible until a second provider is added.

### What NOT to Do

Do not build full multi-provider routing logic until a second provider is actually
being used in production. The interface design is Phase 4 work; the routing configuration
and fallback chains are Phase 5+ work. The goal in Phase 4 is to extract the fal.ai
implementation into `providers/fal_flux_kontext.py` behind the `ImageProvider` abstract
interface, so that all orchestration code calls `provider.generate()` rather than
`fal_client.subscribe()`. That single extraction is the entire Phase 4 scope for this
component — it creates the clean boundary without over-engineering the routing layer.

The interface sketch above is a directive to establish the boundary now, not to build
the full routing system. What matters is that the seam exists and is clean.

---

## 16. System Horizon

*Strategic vision — not roadmap commitments. Captured here so future decisions
are made with awareness of the direction, not as implementation directives.*

---

### Production State as Primary

The system is converging toward a model where a single persistent production state —
character identity, environment context, aesthetic treatment, continuity metadata —
is the primary creative object, and all output formats are emissions from that state.

Today the only output type is editorial stills. Eventually the same production state
emits:
- editorial still packs (current)
- motion clips / reels
- platform-specific crops and sizes
- caption and hashtag packages (current, via captioner.py)
- structured metadata for import into campaign and scheduling tools

These are not separate features. They are different render passes from the same
production state, each with render-target-appropriate creative direction.

---

### Stills and Motion Are Parallel Output Types — Not a Hierarchy

Still photography and video/motion are distinct creative disciplines with different
optimization targets. They share the same production state (character, environment,
aesthetic treatment) but diverge at the render direction layer.

**Still composition** optimizes for a single decisive frame: deliberate subject placement
within the rectangle, intentional negative space, the one expression that lands, precise
lens compression and depth of field. These decisions have no analog in motion composition.

**Motion composition** optimizes for movement through time: leading space for the camera
to move into, pacing the reveal, transitions between shots, subject position relative to
direction of travel. A frame extracted from footage shot for motion will frequently be
mediocre as a still — wrong subject position, wrong negative space direction, expression
mid-movement rather than at peak. The reverse is equally true.

**Design principle:** when the system eventually supports both output types, stills and
motion are generated as parallel passes from the same production state, each with
discipline-appropriate creative direction. Neither feeds the other. Generating motion
is never a prerequisite for generating stills, and vice versa. When a user wants both,
both passes run independently.

Video for environment reference geometry (leveraging temporal models' spatial consistency
to constrain still generation) is a different concept — an optional technique within the
still generation pipeline, not a motion output product.

---

### Campaign Tools as Structured Output Consumers

The carousel pack builder is a production system. Campaign scheduling, posting management,
and content calendars are operations systems. These are different system categories and
should not be merged.

The right connection point: structured output packages. The system already produces
this with the caption pack — images, captions, hashtags, and metadata as a coherent
package that can be imported into whatever tool manages posting cadence. The output
format should be designed to be machine-readable and importable, not to embed
scheduling logic internally.

Eventual additions to the output package schema that make external import cleaner:
- explicit `platform_target` per asset (instagram_feed, instagram_story, tiktok, etc.)
- `campaign_group` identifier for batching related packs
- `suggested_posting_window` derived from shoot context (golden hour content → evening posting)

These are metadata additions to the existing output structure, not a new system.

---

### Production Asset Libraries (Future Potential — Not Scheduled)

The character, environment, and style library concepts are already in the Phase 4-5
roadmap. Additional library types — pose libraries, wardrobe libraries across shoots,
makeup references, soundtrack mood profiles — represent potential future primitives
but should not be formalized until the existing library system is stable and a specific
gap is confirmed in production. Schema proliferation ahead of implementation creates
architecture debt.

The concept is noted here for awareness. Formal schema work follows confirmed need,
not anticipated need.

---

### RRUMBI / Product Integration (Future Potential — Not Scheduled)

Product anchors (garment artwork, design assets, print regions) could eventually
become part of the continuity anchor graph alongside character and environment anchors.
This would shift the workflow from generating lifestyle imagery to generating product
campaigns — the shirt artwork maintains consistency across generated frames the same
way character identity does.

This requires multi-reference generation capability (a renderer capability not yet
available via the primary provider API) and is Phase 6+ territory. The provider
abstraction layer already makes space for this: when multi-reference capable providers
become available, product anchors route to them via the existing provider interface.

---

## 15. Renderer / Orchestrator Boundary

*Formalized: 2026-05-22. Source: architectural synthesis from multi-session
continuity testing and diagnostic pack analysis.*

This section defines the most important structural boundary in the system. All
future implementation decisions should be evaluated against it.

---

### The Fundamental Principle

The renderer is a stateless execution layer. It receives a complete description
of what to render and produces an image. It has no memory of prior generations.
It does not track continuity. It does not make decisions.

The orchestrator is the stateful production system. It maintains continuity across
an entire pack generation process. It measures anchor confidence. It routes to
providers. It propagates metadata between slots. It plans shot sequences. It is
the intelligence layer.

This separation is not a software engineering preference. It is the structural
design of every professional visual production pipeline that exists:

- Film production: cameras and lenses are stateless tools; the continuity supervisor's
  log, the script notes, and the production database are the stateful system.
- VFX pipelines: render engines are stateless per frame; shot tracking, asset versioning,
  and published shot notes are the stateful layer.
- Game engines: the GPU renderer is stateless per frame; the scene graph, physics
  simulation, and entity state are where statefulness lives.
- Render farms: thousands of stateless render nodes executing against a stateful
  production database that knows what each node should render and what came before.

Our system is converging on the same structural separation, for the same reasons.

---

### What Lives in the Renderer

The renderer is responsible for:
- Image synthesis from prompt + reference image
- Visual quality, realism, and aesthetic rendering
- Subject appearance within a single generation call
- Stylistic interpretation of prompt language

The renderer is **not** responsible for:
- Continuity between calls
- Tracking what was generated before
- Maintaining geometric state across frames
- Making decisions about compositional variation

Current renderer: fal.ai Flux Kontext Pro (`providers/fal_flux_kontext.py` in
the evolved architecture).

---

### What Lives in the Orchestrator

The orchestrator is responsible for:
- Anchor confidence measurement and propagation
- Continuity metadata accumulation between slots
- Slot parameter computation from measured state
- Provider selection based on capability requirements
- Shot planning and presentation sequence optimization
- Environment reference management and camera-position synthesis
- Identity profile management, caching, and multi-image synthesis
- Drift detection and quality assessment
- Pack metadata, history database, and audit trail

The orchestrator's statefulness does not require the renderer to be stateful.
The production system can become arbitrarily intelligent — scoring anchors,
adapting slot parameters, routing between providers — while each render call
remains a completely independent, stateless API request.

**This is the key architectural insight:** the "statefulness" lives in the
orchestration layer, not inside the rendering model. True temporal latent-state
persistence inside the renderer would require a fundamentally different model class
(video generation). Stateful orchestration above stateless renderers is achievable
now, with current infrastructure.

---

### The Continuity Budget — Formal Definition

**Continuity budget** is the renderer's finite latent attention available for
consistency maintenance within a single generation call. It is not binary — it is
a resource that is allocated, consumed, and can be exhausted progressively.

**Total continuity budget:** The renderer has a fixed amount of latent capacity
per generation. This capacity is distributed across all consistency demands
simultaneously. When more demands compete for the same capacity, each receives
less allocation. When one anchor receives insufficient allocation, it begins to drift.

**Budget allocation:** The total budget distributes across:
- Face anchor (identity fidelity, facial symmetry, eye consistency)
- Body anchor (proportion, structure, posture across viewing angles)
- Environment semantic anchor (location class, lighting character, setting coherence)
- Topology anchor (geometric consistency of architectural or spatial elements)
- Material interaction (refraction, reflection, translucency, submersion physics)

**Budget consumption:** Different generation conditions consume budget at different rates:
- *Camera distance from source viewpoint* — moderate consumption; the model must
  extrapolate subject and environment from an unrepresented angle
- *Environmental frame proportion* — high consumption; the more frame the environment
  occupies, the more geometry and semantic content must be hallucinated
- *Material complexity* — high consumption, independent of framing; water, glass,
  and translucent materials force simultaneous multi-physics rendering
- *Full-body framing* — high body-anchor consumption; body proportions have weaker
  angular invariance in training data than facial features

**Budget exhaustion:** Exhaustion is not a cliff — it is progressive degradation.
Anchors do not fail at a threshold; they degrade continuously as allocation decreases.
The practical effect: tight portrait frames show near-perfect identity lock; wide
environmental frames show softened identity, drifted body proportions, and
reinterpreted environments — all simultaneously, because all anchors are
receiving reduced allocation.

**Environment-to-subject ratio as a continuity proxy:** Subject frame occupancy
(the proportion of the frame the subject's body occupies) is an observable proxy
for environmental budget pressure. High subject occupancy = low environmental
hallucination demand = more budget available for identity anchors. Low subject
occupancy = high environmental hallucination demand = less budget for identity.

This metric is not yet tracked by the system. In Phase 5 adaptive orchestration,
slot 1's subject frame proportion could be computed from the generated image and
used to determine how aggressively slots 3 and 4 are allowed to widen. Below
approximately 30-40% subject frame occupancy (based on current diagnostic observations),
environmental budget pressure appears to overwhelm identity anchor stability.

**Material interaction complexity as a distinct failure axis:** Material complexity
stress operates independently from continuity budget allocation. A tight portrait
frame in water still exhibits material interaction failures (submerged anatomy
ambiguity, refraction edge instability) even when the face anchor is strong.
This is not a budget exhaustion problem — it is a physics simulation complexity
problem. The renderer is simultaneously solving: refraction geometry, reflective
light behavior, subsurface scattering, translucent material edge definition, and
body segmentation at submersion boundaries. These are separate computational loads
that compound with, but are not caused by, budget exhaustion from wide framing.

Materials requiring special attention in prompt architecture and source image
selection: water (especially immersion), glass, wet sheer fabrics, reflective
metals, and multi-material scenes.

---

### Problem Classification by Layer

This boundary defines which layer owns each problem class.

**Orchestrator problems** — solvable through better orchestration logic, regardless of renderer:

| Problem | Orchestration approach |
|---|---|
| Semantic environment drift | Better environment descriptions, biome anchoring |
| Anchor confidence decay | Measure slot 1, constrain subsequent slots dynamically |
| Camera movement continuity | Continuity metadata propagation between slots |
| Slot sequence optimization | Reorder presentation sequence for perceived continuity |
| Identity profile quality | Multi-image synthesis, identity reference accumulation |
| Provider selection | Route to capability-matched provider per shot type |
| Prop recurrence | Explicit suppression in prompt architecture |

**Renderer problems** — solvable only through renderer capability or provider swap:

| Problem | What actually solves it |
|---|---|
| Geometric topology persistence | Multi-view consistent renderer training objective |
| Spatial consistency across camera moves | Cross-call attention / NeRF-style scene representation |
| True cross-call identity lock | Multi-reference IP-Adapter or InstantID |
| Temporal motion continuity | Video generation model with shot control |

---

### The Topology Ceiling — Explicit Constraint

**Geometric topology persistence is a renderer training objective problem.**

A renderer trained on single-image reference generation with no cross-call spatial
consistency loss cannot maintain architectural geometry, railing perspective, or
room layout across independent generation calls — regardless of how sophisticated
the orchestration or prompt engineering becomes.

This is not a failure of prompting. It is the absence of a capability that was
never part of the optimization target. The model was not trained to maintain a
persistent 3D world representation. It was trained to produce a high-quality image
consistent with a reference image and a prompt. Those are different objectives.

**Implication for engineering decisions:**
Do not spend orchestration effort attempting to solve topological persistence through
prompt complexity. The correct responses are:

1. Document the ceiling (this section)
2. Design orchestration to mitigate what can be mitigated — semantic anchoring,
   camera metadata propagation, slot constraints, presentation sequence optimization
3. Accept that geometric continuity requires a different provider, and design the
   provider abstraction boundary so that provider swap is zero-cost when the
   capability becomes available

Prompt sophistication can improve semantic continuity, lighting continuity, and
aesthetic continuity. It cannot create persistent geometry in a renderer never
trained for multi-view consistency.

---

### What Future Providers Unlock Automatically

This is the compounding strategic value of maintaining the renderer/orchestrator
boundary correctly. When the abstraction seam is clean, every renderer capability
improvement is immediately available to the production system without orchestration
changes. The routing configuration adds a new provider entry; the capability
propagates to all existing production workflows.

| Provider capability (future) | Capability class unlocked |
|---|---|
| Multi-view consistent renderer (Zero123, MVDiffusion, NeRF-based) | Geometric topology persistence under camera movement |
| Multi-reference IP-Adapter (local ComfyUI) | Body-anchor continuity, not just face-anchor |
| Temporal video renderer with shot-level control | Motion continuity and pose transition realism between frames |
| Identity-embedding injection (InstantID) | Maximum face-anchor consistency without likeness drift |
| Stylization specialist (SDXL/Pony variants) | Non-photorealistic aesthetic treatment |

The orchestration layer does not change for any of these. The production intelligence —
the shot planning, the anchor scoring, the continuity metadata, the slot architecture —
accumulates value independently of renderer evolution and compounds when better renderers
arrive.

---

### The Sparse Photogrammetry Transition

Environment references, when combined with camera-position metadata, begin functioning
as sparse photogrammetric constraints rather than aesthetic mood inputs. This is a
categorical shift in what the model is computing:

**Without multi-angle environment references:**
The model samples: *"what a balcony generally looks like"* — free hallucination from
the semantic prior. Each generated frame is an independent sample; geometric consistency
is coincidental.

**With environment references + camera positions:**
A multi-view consistent renderer can infer: *"what this specific balcony probably looks
like from this new camera position"* — constrained inference from observed spatial evidence.
Hallucination freedom is structurally reduced because the model cannot freely invent
geometry that contradicts the multi-angle reference evidence.

The transition from free hallucination to constrained inference occurs when enough
angular coverage exists that the reference evidence uniquely constrains the plausible
geometry. This is not a smooth improvement curve — it is a regime change. Below the
constraint threshold, the model hallucinates freely. Above it, geometric consistency
emerges as an inference property.

This is why camera-position metadata belongs in the `environment.md` schema now,
even though current providers cannot yet leverage it. When multi-view consistent
providers become viable via API, the metadata structure is already in place.

---

## 14. Field Research Appendix — In-Context Generation Findings

*Research conducted: 2026-05-22. Source: ChatGPT multi-turn generation session
used as a controlled experiment to observe implicit continuity vs. our explicit
continuity architecture. Findings integrated into prompt engineering and variation
slot design.*

---

### Architectural Distinction: Implicit vs. Explicit Continuity

The ChatGPT session revealed a fundamental difference between two continuity strategies.

**In-context generation (ChatGPT workflow):** Each generation has access to all
prior images in the conversation history. The model conditions on the full visual
state of every preceding frame. Continuity is a byproduct of how attention operates
over a full conversation context. This is *implicit* continuity — the model maintains
it automatically because it can see what came before.

**Reference-anchored generation (our system):** Each fal.ai API call is stateless.
The only continuity anchor is the source image and the structured text description
built from the shoot profile. Each generation has no awareness of what other
generations in the pack produced. This is *explicit* continuity — the system
simulates statefulness through structured prompting.

The in-context approach felt more "stateful" because it technically was. Our system
compensates through prompt engineering precision. This is not a flaw — it enables
reproducibility, metadata integrity, and batch-scale operation. But it means our
prompts must work harder than the implicit approach requires.

---

### Drift Taxonomy

Five distinct failure modes observed, each requiring a different mitigation strategy:

**Layout drift** — The model interprets the prompt as requesting a multi-panel grid
rather than a single frame. Triggered by words associated with multi-panel formats
(including "carousel"). Mitigation: audit all generation prompts to ensure no
multi-panel vocabulary appears. Our current prompts are clean on this; the risk
is in future template additions.

**Likeness drift** — Subject features shift across frames: skin tone cools, hair
texture changes, face structure subtly varies. Most common when framing moves to
extreme close-up or profile angles the source image didn't contain. Mitigation:
the identity reference system (Phase 4) is the structural answer. Short-term:
more specific subject description in the shoot profile, especially for features
that vary by angle (jaw structure, ear shape, hairline).

**Environmental drift** — The setting shifts across generations, often pulling
toward the model's statistical prior for the environment type rather than the
specific setting in the source image. Austin drifts toward generic Pacific Northwest.
Coffee shop drifts toward a Starbucks. Mitigation: biome anchoring — replace
generic environment descriptors with specific regional and architectural detail.
Not "urban environment" but "Austin Texas, limestone architecture, live oak canopy,
urban heat, warm flat light." This is what `environment.md` files should contain.

**Aspect ratio drift** — The model's implied scene geometry shifts even within
a locked aspect ratio. A 3:4 frame can be composed as if the camera were shooting
landscape. Mitigation: our config-level aspect ratio lock already addresses this
at the API level. The deeper insight: aspect ratio isn't neutral metadata —
it's part of how the model encodes scene identity. "Crop identity behaves like
wardrobe continuity." Maintaining it locks the model's spatial assumptions.

**Prop recurrence drift** — Objects from the reference image appear in generated
frames where they shouldn't: the coffee mug follows the subject across all frames,
the phone stays on the table, the book recurs. The model treats visible props as
scene furniture it should maintain for continuity. Mitigation: explicit suppression
instruction added to `build_continuation_prompt` in generator.py (2026-05-22).

---

### Prompt Register Findings

**"Carousel" toxicity:** The word "carousel" associates with multi-panel page layouts
in the model's training distribution. Even indirect use can subtly influence
composition toward grid-formatted outputs rather than single editorial frames.
Word does not appear in our generation prompts (only in folder naming and internal
logic) — but this risk should be monitored in any future template additions.

**Temporal register matters:** "Continuation frame from the same professional
photo shoot" establishes a retrospective frame — it describes a relationship to
something that already happened. "Next frame — same shoot, camera repositioned"
implies the camera just moved, establishing a present-tense creative action.
The model responds to the temporal register of the prompt instruction.
Updated in generator.py (2026-05-22).

**Concise cinematic shorthand outperforms verbose description:** In the field
session, terse cinematographic directives ("85mm, looking up, body angled,
rule-of-thirds") produced more compositionally precise results than longer
natural-language descriptions of the same intent. This informed the restructuring
of variation slots to lead with physical camera direction before emotional register.

**Re-anchoring improves multi-turn consistency:** Periodically restating the
subject's core physical attributes (rather than relying on model memory) reduced
likeness drift in extended sessions. This is what our shoot profile extraction +
prompt assembly does structurally — we re-anchor on every generation call.

**Isolating variables produces cleaner variation:** Changing only one parameter
between generations (pose only, or framing only) produces more controllable
compositional variation than changing everything simultaneously. Our four-slot
system already structures this — but it suggests that future variation templates
should change at most 2–3 parameters per slot relative to the previous frame.

---

### Contact Sheet Discovery

An accidental finding from the field session: requesting a "contact sheet" or
"proof sheet" of images produces a multi-panel exploration grid in a single
generation — 6–9 loose compositional sketches rendered together. This is not
our current production mode (4 sequential full-resolution frames) but represents
a distinct and useful workflow for early-shoot ideation.

The shorthand "extract frame X / recreate frame X at full resolution" turns a
contact sheet exploration into a selection-and-continuation workflow: use the
grid to identify a promising composition, then regenerate that specific frame at
full quality as a production image.

**Future command this suggests:** `python main.py ideate` — intentionally generates
a single contact-sheet exploration image showing 6–9 loose compositional sketches
from different angles and framings. Output is a planning artifact, not a production
deliverable. A follow-up `python main.py pack --from-frame 3` would regenerate
the selected frame as a full pack anchor. This is a separate production mode from
`pack` and would be implemented as Phase 5+ functionality.

---

### Continuity Budget Diagnostic Test Findings (2026-05-22)

*Source: intentional stress-test diagnostic using a 4-slot progressive-framing
sequence: ultra-tight portrait → medium editorial → full-body environmental →
extreme-wide environmental. Same subject and water environment across all slots.
Designed to isolate the relationship between camera freedom, environmental load,
and continuity performance.*

**Confirmed: continuity budget exhaustion is real and progressive.**
The diagnostic strongly confirmed that continuity behaves as competitive latent
resource allocation rather than binary success/failure. As framing widened and
environmental complexity increased, eye stability degraded, facial symmetry
softened, body proportions drifted, and environmental reinterpretation accelerated —
each progressively, in sequence. The ultra-tight portrait produced the strongest
identity lock observed to date. The extreme-wide environmental produced the weakest.
This is not coincidence; it is the same phenomenon across multiple runs and source
images. See formal definition in Section 15.

**Confirmed: semantic gravity is the mechanism of semantic drift.**
The source environment was a natural swim-hole / spring setting. As framing widened,
the renderer progressively migrated toward luxury naturalistic pool, then resort pool,
then mansion/villa lifestyle imagery. This was not random drift — it was directional
completion. The renderer was answering the implicit question "what environment best
explains this framing?" with the highest-probability answer from its training
distribution: "cinematic swimwear editorial = luxury resort setting."

This is the *semantic gravity* mechanism: the renderer completes underspecified latent
space with high-probability priors, not with random samples. The direction of drift is
predictable given knowledge of what training distribution the framing context activates.

Implication for biome anchoring: you are not merely adding description — you are
fighting the pull of a specific high-probability prior. The stronger the semantic gravity
toward an alternative (resort pools are vastly more common in swimwear editorial training
data than natural limestone springs), the more specific and forceful the biome anchoring
must be to counteract it. Generic environment descriptions lose this fight; precise
regional and geological specificity can win it.

**New: material interaction complexity is a distinct failure axis.**
Water created a class of instability separate from continuity budget exhaustion:
submerged anatomy ambiguity, arm topology collapse, reflective/refraction confusion,
translucent edge instability, underwater body segmentation errors. These failures
occur independently of camera framing — they appear even in tight frames where the
face anchor is strong.

This is not a continuity budget problem. It is the renderer simultaneously solving
multiple complex physical simulation problems: refraction geometry, reflective light
behavior, subsurface scattering, translucent material edge definition, and submerged
body segmentation. These compound with continuity budget stress (a wide environmental
water shot has both high environmental budget consumption AND high material complexity
load) but they are analytically separate failure modes.

**Material interaction complexity** deserves formal classification as a distinct
renderer stress category. Mitigations differ from continuity budget mitigations:
continuity budget problems are addressed by tighter framing; material interaction
problems are addressed by reducing material complexity (shallower immersion, calmer
water surface, avoiding full submersion) or more explicit material description in
the shoot profile.

Other high-complexity materials to monitor: glass, translucent fabrics (wet sheer
fabric compounds with body anatomy), reflective metals, fire/smoke, and multiple
simultaneous material types in a single frame.

**New: environment-to-subject frame ratio as a continuity threshold concept.**
A clear correlation emerged between subject frame proportion and continuity stability.
The full-body environmental frame held surprisingly well because the subject still
occupied a meaningful frame proportion. Once the environment became the dominant
frame element, semantic override, topology drift, and identity degradation all
accelerated simultaneously.

This suggests a future orchestration metric: *environment-to-subject ratio threshold*.
Below a certain subject frame occupancy level (approximately 30-40% of frame area
based on current observations), the orchestrator should dynamically constrain the
slot's camera range to preserve anchor confidence. Not implemented in current system;
flagged for Phase 5 adaptive orchestration design.

**Confirmed: the renderer/orchestrator boundary is structurally validated.**
This diagnostic test represents the clearest confirmation of the architectural
boundary established in Section 15. Orchestration successfully maintained wardrobe
consistency, lighting character, and hair/teal-dye identity across all slots.
Orchestration could not prevent semantic gravity from migrating the environment class,
could not prevent topology collapse in wide environmental frames, and could not prevent
material interaction failures in water immersion contexts. The boundary between what
orchestration controls and what requires renderer capability is now empirically
demonstrated rather than theoretically asserted.

### Immediate Integrations (Completed 2026-05-22)

| Finding | Change Made | File |
|---|---|---|
| Temporal register of prompt opening | "Next frame — same shoot, camera repositioned" | generator.py |
| Prop recurrence drift | Explicit suppression instruction added to THIS FRAME block | generator.py |
| Cinematography language in slots | Camera position, lens feel, body orientation, compositional note added to all 4 slots | templates/variations.yaml |

### Deferred Integrations (Phase 4–5)

| Finding | Planned Change | Phase |
|---|---|---|
| Biome anchoring | environment.md files with regional specificity (not generic descriptors) | Phase 5 |
| Likeness drift | Identity reference system, multi-angle synthesis | Phase 4 |
| Contact sheet mode | `ideate` command, single multi-panel exploration image | Phase 5+ |
| Drift Detection Agent | Programmatic post-generation drift checking | Phase 5+ |

---

## Implementation Roadmap Summary

```
Phase 3  (done)    Operational quality-of-life
                   Output safety (no silent overwrites), versioned packs,
                   source intake hygiene (processed/ / failed/ movement),
                   --regenerate flag, continue command, blocked image detection,
                   metadata status states, terminal clarity
                   ZIP export and folder watcher: next in Phase 3

Phase 4            Character structure + Provider abstraction boundary
                   source/{character}/ layout, character.md,
                   identity/ references, evolved output structure

                   Provider abstraction (Phase 4 groundwork — not optional):
                   Design providers/base.py ImageProvider interface.
                   Extract fal.ai calls from generator.py into
                   providers/fal_flux_kontext.py.
                   All orchestration code calls provider.generate(),
                   never fal_client.subscribe() directly.
                   This is the primary architectural seam — establish it
                   before the codebase grows further against Flux-specific
                   assumptions. (See Section 13 and Section 15.)

Phase 5            Environment + Style layers + Orchestration intelligence
                   environments/ references with camera-position metadata,
                   styles/ library, --environment and --style flags,
                   GPT-4o multi-source context assembly.

                   Orchestration intelligence (Phase 5):
                   Slot 1 anchor confidence scoring (face similarity).
                   Continuity metadata propagation between slots.
                   Dynamic slot constraint based on measured anchor state.
                   Presentation sequence optimization.
                   Proto-Drift Detection Agent.

Phase 6            Platform + Export flexibility
                   Multi-aspect-ratio output, platform presets,
                   export profiles.

                   Multi-view consistent provider integration (when available):
                   Route environment-heavy slots to a multi-view consistent
                   provider via the provider abstraction layer.
                   Geometric topology persistence becomes available
                   without orchestration changes.

Phase 7+           Multi-character scenes
                   Scene productions, shared environments,
                   local ComfyUI backend (IP-Adapter multi-reference),
                   full Drift Detection Agent with adaptive orchestration.
```

*The renderer/orchestrator boundary (Section 15) is the architectural constraint
that governs all phase decisions. Problems that belong to the renderer layer are
not solved by orchestration effort — they are solved by provider swap when the
capability becomes available.*
