"""
generator.py — Assemble prompts and delegate generation to a provider.

The orchestration layer (main.py) owns the loop: it decides which images to
generate, in what order, and what to do with the results. This module owns
two things:

  1. Prompt construction — translating a shoot profile + variation slot into
     a complete, renderer-ready text prompt.

  2. The generate_continuation() function — the single call site that takes
     a profile, a variation, a provider, and produces one image on disk.

No provider-specific code lives here. The provider object encapsulates all
API calls, authentication, download, and validity checking behind the
ImageProvider interface.

Backward-compat note:
  BlockedImageError is re-exported from providers.base so that callers using
  `from generator import BlockedImageError` continue to work without change.
"""

from __future__ import annotations

from pathlib import Path
from typing import Optional

from providers.base import BlockedImageError, ImageProvider  # re-export


# ---------------------------------------------------------------------------
# Prompt builder
# ---------------------------------------------------------------------------

def build_continuation_prompt(profile: dict, variation: Optional[dict] = None) -> str:
    """
    Assemble a Flux Kontext prompt from the shoot profile and an optional
    variation override dict.

    variation keys (all optional):
        pose, framing, environment, mood, aesthetic
    """
    subject = profile.get("subject", {})
    style   = profile.get("style", {})
    shoot   = profile.get("shoot", {})

    pose        = (variation or {}).get("pose",        "natural, relaxed pose, slight movement")
    framing     = (variation or {}).get("framing",     "medium shot, waist up")
    environment = (variation or {}).get("environment", shoot.get("setting", "same setting as source"))
    mood        = (variation or {}).get("mood",        shoot.get("mood", "calm, confident"))
    aesthetic   = (variation or {}).get("aesthetic",   style.get("aesthetic", "cinematic realism"))

    prompt = f"""\
Next frame — same shoot, camera repositioned.

SUBJECT — keep appearance identical to reference:
{subject.get('gender', '')}, {subject.get('apparent_age', '')},
hair: {subject.get('hair', '')},
skin tone: {subject.get('skin_tone', '')},
face: {subject.get('face', '')},
wearing: {style.get('wardrobe', '')}.

THIS FRAME:
Pose/action: {pose}.
Framing: {framing}.
Setting: {environment}.
Mood: {mood}, natural authentic expression.
Props and objects may change between frames. Do not carry over specific objects
from the reference image unless they are worn or carried by the subject.

TECHNICAL:
Lighting: {shoot.get('lighting', 'natural soft light')}.
Camera: {shoot.get('camera_feel', '35mm prime, shallow depth of field')}.
Style: {aesthetic}, authentic lifestyle photography,
Instagram editorial quality, cinematic realism.
Color palette: {', '.join(style.get('color_palette', ['natural']))}.
No AI artifacts. Real photo feel. High detail.\
"""
    return prompt


# ---------------------------------------------------------------------------
# Generation
# ---------------------------------------------------------------------------

def generate_continuation(
    source_image_path: Path,
    profile: dict,
    output_path: Path,
    provider: ImageProvider,
    aspect_ratio: str = "3:4",
    output_format: str = "jpeg",
    variation: Optional[dict] = None,
) -> dict:
    """
    Build the prompt, delegate generation to the provider, return metadata.

    The provider handles: API call, image download, validity check.
    This function handles: prompt construction, parameter assembly.

    Args:
        source_image_path: Path to the source/reference image.
        profile:           Shoot profile dict (subject, style, shoot keys).
        output_path:       Where to save the generated image.
        provider:          Configured ImageProvider instance.
        aspect_ratio:      Target aspect ratio string (e.g. "3:4", "4:5").
        output_format:     Image format ("jpeg" or "png").
        variation:         Optional variation slot dict with pose/framing/mood overrides.

    Returns:
        Metadata dict from provider.generate() plus:
            variation (dict): the variation slot used (empty dict if none).

    Raises:
        BlockedImageError: propagated from provider if the image fails validity check.
        RuntimeError:      propagated from provider if no image is returned.
    """
    prompt = build_continuation_prompt(profile, variation)

    metadata = provider.generate(
        prompt=prompt,
        reference_image_path=source_image_path,
        output_path=output_path,
        aspect_ratio=aspect_ratio,
        output_format=output_format,
    )

    # Attach the variation slot record to the returned metadata.
    # This is orchestration-layer context — the provider doesn't know about slots.
    metadata["variation"] = variation or {}

    return metadata


# ---------------------------------------------------------------------------
# Backward-compat re-export
# ---------------------------------------------------------------------------

__all__ = [
    "BlockedImageError",
    "build_continuation_prompt",
    "generate_continuation",
]
