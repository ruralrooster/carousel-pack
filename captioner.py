"""
captioner.py — Generate a multi-format caption pack from the shoot profile.

GPT-4o writes captions in four formats (short / medium / long / story arc),
two hashtag sets, and alt text — all saved as caption_pack.md.
"""

from __future__ import annotations

from pathlib import Path

from openai import OpenAI


# ---------------------------------------------------------------------------
# Prompt
# ---------------------------------------------------------------------------

SYSTEM_PROMPT = """\
You are a social media creative director and copywriter specializing in
Instagram lifestyle content. You write authentic, non-cringe captions that
feel human, editorial, and aspirational without being try-hard.

Your captions should match the mood and aesthetic of the photo shoot profile
provided. Write as if you know the subject personally — confident and warm.\
"""

def _build_caption_prompt(profile: dict) -> str:
    subject  = profile.get("subject", {})
    shoot    = profile.get("shoot", {})
    style    = profile.get("style", {})
    vibe     = profile.get("instagram_vibe", "authentic lifestyle")

    return f"""\
Write a complete Instagram caption pack for a photo carousel with this shoot profile:

Subject: {subject.get('gender', '')}, {subject.get('apparent_age', '')}
Setting: {shoot.get('setting', '')}
Mood: {shoot.get('mood', '')}
Aesthetic: {style.get('aesthetic', '')}
Instagram vibe: {vibe}

Return EXACTLY this structure (use the headers exactly as written):

## Short Form
[1–2 lines, punchy, no hashtags, works as a grid caption]

## Medium Form
[3–5 lines, carousel opener — draws people into the swipe, conversational, authentic]

## Long Form
[6–9 lines, storytelling, reflective, works for a personal brand moment]

## Carousel Story Arc
[A 4-slide caption arc: one short line per slide that builds a micro-narrative.
Format as: Slide 1: ... / Slide 2: ... / Slide 3: ... / Slide 4: ...]

## Hashtag Set A — Lifestyle & Editorial
[12–15 hashtags, mid-range reach, editorial/lifestyle/aesthetic focused]

## Hashtag Set B — Reach & Discovery
[12–15 hashtags, broader reach, community and creator focused]

## Alt Text
[A single descriptive sentence for accessibility, starting with "Photo of..."]

## Caption Notes
[2–3 lines of creative direction: what makes this set of captions work,
what tone to maintain, what to avoid in future captions for this aesthetic]\
"""


# ---------------------------------------------------------------------------
# Core generation
# ---------------------------------------------------------------------------

def generate_caption_pack(
    profile: dict,
    client: OpenAI,
    model: str = "gpt-4o",
) -> str:
    """
    Generate and return the full caption pack as a markdown string.
    """
    prompt = _build_caption_prompt(profile)

    response = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user",   "content": prompt},
        ],
        max_tokens=1800,
        temperature=0.75,  # Some creativity, still coherent
    )

    return response.choices[0].message.content.strip()


def write_caption_pack(
    profile: dict,
    output_path: Path,
    client: OpenAI,
    model: str = "gpt-4o",
) -> Path:
    """
    Generate the caption pack and write it to output_path.
    Returns the path written.
    """
    print("  ✍ Generating caption pack...")
    content = generate_caption_pack(profile, client, model)

    # Prepend a header with context
    subject = profile.get("subject", {})
    shoot   = profile.get("shoot", {})
    header  = (
        f"# Caption Pack\n"
        f"*{subject.get('gender', 'Subject').title()}, "
        f"{subject.get('apparent_age', '')} — "
        f"{shoot.get('setting', '')} — "
        f"{shoot.get('mood', '')}*\n\n"
        f"---\n\n"
    )

    output_path.write_text(header + content, encoding="utf-8")
    print(f"  ✓ Saved → {output_path.name}")
    return output_path
