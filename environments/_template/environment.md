# Environment: [name]

Copy this template to `environments/[your-location-name]/environment.md` to
register a recurring location.

---

## Location Description

**Display name:** [Human-readable name, e.g. "Barton Springs — South Bank"]
**Location class:** [e.g. outdoor_waterfront | indoor_cafe | urban_rooftop | residential_interior]
**Address or landmark:** [Optional — private notes only, never included in prompts]

**Prompt description:**
> [1–3 sentences describing the location as it would appear in a generation prompt.
> Focus on visual characteristics: light quality, surface materials, architectural
> elements, spatial depth. This is what the orchestrator injects into prompts.]

---

## Lighting Characteristics

**Natural light direction:** [e.g. south-facing, golden hour from the west]
**Quality:** [hard/soft, dappled, reflected, shaded]
**Best time of day:** [morning | midday | late afternoon | golden hour | dusk | night]
**Artificial light sources:** [if any]

---

## Camera Position Registry

Each entry documents a specific camera setup tested at this location.
These are sparse spatial observations — they constrain semantic sampling
toward the actual geometry rather than the renderer's training priors.

```yaml
camera_positions:
  - id: CP-01
    label: "North entrance, facing south"
    description: >
      Camera at north entrance, subject facing south into open courtyard.
      Strong rim light from behind subject. Background: open sky + tree line.
    elevation: eye_level          # eye_level | low | high | overhead
    focal_length_feel: 50mm       # 28mm | 35mm | 50mm | 85mm | 135mm
    background_depth: deep        # flat | shallow | medium | deep
    tested: false                 # true once a generation has been run from this position
    notes: ""
```

---

## Continuity Notes

**Known continuity risks:**
- [List any elements that cause semantic hallucination, e.g. "pool → resort override",
  "window reflections → indoor/outdoor confusion"]

**Recommended subject-to-environment ratio:**
- [e.g. "Keep subject occupying >50% of frame to maintain location continuity"]

**Material interaction warnings:**
- [e.g. "Water surface triggers multi-physics rendering load — expect drift in tight frames"]

---

## Phase 4 Note

This directory structure is groundwork only. No orchestration logic reads from
`environments/` in Phase 4. The schema here is a stable target for Phase 5+
features: location-aware prompt injection, camera-position-constrained generation,
and semantic drift monitoring by environment class.
