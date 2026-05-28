# Character: _default

The `_default` character is a placeholder for single-subject shoots where no
named identity record is needed. All packs generated without a `--character`
flag reference this entry.

When a persistent subject is established (a recurring client, talent, or brand
persona), create a new directory under `characters/` with their identifier and
copy this template.

---

## Identity Notes

_Add subject-specific notes here when a recurring identity is established._

Examples of useful notes:
- Distinctive features the renderer tends to hallucinate away (specific hair
  color, unusual eye shape, prominent freckles, etc.)
- Wardrobe signature items that should persist across shoots
- Poses or angles that work especially well for this subject
- Known moderation friction points for this subject's appearance

---

## Shoot History

Completed packs are recorded in `shoots/`. Each entry is a symlink or reference
to the pack's `metadata.json`. This enables future orchestration to load prior
shoot profiles as context for new generations.

_No shoots recorded yet._

---

## Phase 4 Note

This directory structure is groundwork only. No orchestration logic reads from
`characters/` in Phase 4. The schema here is a stable target for Phase 5+
features: identity continuity across shoots, shoot-profile inheritance, and
multi-shoot aesthetic consistency.
