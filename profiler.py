"""
profiler.py — Extract a structured shoot profile from a source image using GPT-4o vision.

The shoot profile is the memory object that drives all continuation image prompts
and caption generation. It is stored in metadata.json and shoot_profile.json.
"""

from __future__ import annotations

import base64
import json
from pathlib import Path

from openai import OpenAI


# ---------------------------------------------------------------------------
# Prompts
# ---------------------------------------------------------------------------

SYSTEM_PROMPT = """\
You are a professional photography art director and creative strategist.
Your job is to analyze a source photo and extract a precise, detailed shoot profile
that will be used to generate visually consistent continuation images.

Be specific and descriptive. Vague descriptions produce inconsistent generations.
Return ONLY valid JSON — no markdown, no explanation, nothing else.\
"""

USER_PROMPT = """\
Analyze this photo and return a shoot profile using this exact JSON structure.
Be as specific as possible — details drive consistency in continuation images.

{
  "subject": {
    "gender": "e.g. woman / man / non-binary presenting",
    "apparent_age": "e.g. late 20s",
    "hair": "e.g. dark brown, shoulder length, loose natural wave, parted left",
    "build": "e.g. athletic and lean",
    "skin_tone": "e.g. warm medium brown",
    "face": "e.g. strong jaw, high cheekbones, expressive dark eyes, full brows",
    "distinguishing": "e.g. small nose ring, visible tattoo on left forearm"
  },
  "style": {
    "wardrobe": "e.g. cream ribbed tank, high-waist light wash denim, white canvas sneakers",
    "aesthetic": "e.g. casual-elevated, clean, minimalist",
    "color_palette": ["warm white", "soft denim blue", "warm skin tones"]
  },
  "shoot": {
    "lighting": "e.g. soft diffused natural window light from left, warm afternoon tone",
    "setting": "e.g. modern minimal interior, white walls, wood floor",
    "mood": "e.g. calm, confident, relaxed warmth",
    "camera_feel": "e.g. 35mm prime lens feel, shallow depth of field, slightly warm color grade"
  },
  "instagram_vibe": "e.g. aspirational everyday lifestyle, relatable authenticity",
  "source_risk_tags": ["<include zero or more from this exact set only — include each tag if clearly visible in the image: water | glass | mirrors | translucent_fabric | wet_skin | full_body | low_light | crowded_scene | text_or_logo>"],
  "material_complexity": "<one of: none | surface | immersive | multi_physics — assess the overall rendering complexity of non-skin materials in the scene: none=simple flat surfaces, surface=basic reflections or texture, immersive=one dominant complex material e.g. water surface or sheer fabric, multi_physics=multiple interacting complex materials e.g. underwater scene with wet skin and caustics>"
}\
"""


# ---------------------------------------------------------------------------
# Image encoding
# ---------------------------------------------------------------------------

def _encode_image(image_path: Path) -> tuple[str, str]:
    """Return (base64_string, mime_type) for the given image file."""
    ext = image_path.suffix.lower().lstrip(".")
    mime_map = {"jpg": "image/jpeg", "jpeg": "image/jpeg", "png": "image/png", "webp": "image/webp"}
    mime = mime_map.get(ext, "image/jpeg")

    with open(image_path, "rb") as f:
        b64 = base64.b64encode(f.read()).decode("utf-8")

    return b64, mime


# ---------------------------------------------------------------------------
# Core extraction
# ---------------------------------------------------------------------------

def extract_shoot_profile(image_path: Path, client: OpenAI, model: str = "gpt-4o") -> dict:
    """
    Send the source image to GPT-4o and return a structured shoot profile dict.

    Raises:
        ValueError: if the model returns invalid JSON or an unexpected structure.
        openai.OpenAIError: on API failures.
    """
    b64, mime = _encode_image(image_path)

    response = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {
                "role": "user",
                "content": [
                    {
                        "type": "image_url",
                        "image_url": {"url": f"data:{mime};base64,{b64}", "detail": "high"},
                    },
                    {"type": "text", "text": USER_PROMPT},
                ],
            },
        ],
        response_format={"type": "json_object"},
        max_tokens=1500,
        temperature=0.2,  # Low temp for consistent, structured extraction
    )

    raw = response.choices[0].message.content
    try:
        profile = json.loads(raw)
    except json.JSONDecodeError as e:
        raise ValueError(f"GPT-4o returned invalid JSON: {e}\n\nRaw response:\n{raw}") from e

    # Basic structural check
    required_keys = {"subject", "style", "shoot", "instagram_vibe"}
    missing = required_keys - set(profile.keys())
    if missing:
        raise ValueError(f"Shoot profile missing expected keys: {missing}")

    return profile
