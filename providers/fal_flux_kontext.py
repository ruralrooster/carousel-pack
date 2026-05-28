"""
providers/fal_flux_kontext.py — fal.ai Flux Kontext Pro image provider.

Implements the ImageProvider interface for reference-image-guided editorial
still generation via the fal.ai API.

All fal.ai-specific code lives here. The orchestration layer never imports
fal_client directly — it calls provider.generate() through the interface.

Renderer characteristics (documented for routing decisions):
  - Single reference image only (multi_reference: False)
  - Strong semantic and aesthetic continuity from reference
  - Standard content moderation (may reject swimwear/editorial in some contexts)
  - No cross-call geometry persistence (stateless per generation)
  - Approximately $0.06/image at current fal.ai pricing

Topology ceiling (documented architectural constraint):
  This provider was not trained with cross-call spatial consistency objectives.
  Geometric topology persistence across independent generation calls is not
  achievable through prompt engineering alone. This is a renderer training
  objective problem, not an orchestration problem. See evolution document
  Section 15 (Renderer / Orchestrator Boundary) for full treatment.
"""

from __future__ import annotations

import time
from pathlib import Path

import httpx

from providers.base import BlockedImageError, ImageProvider


# ---------------------------------------------------------------------------
# Image validity check (provider-specific — lives inside the provider)
# ---------------------------------------------------------------------------

def _check_image_validity(image_path: Path, brightness_threshold: float = 10.0) -> None:
    """
    Raise BlockedImageError if the downloaded image appears to be a black placeholder.

    Detection: mean RGB brightness across all pixels.
    A fully black image (common content-moderation response) scores near 0.
    A legitimately dark editorial image typically scores 30–80+.

    Threshold of 10.0 is conservative — catches black placeholders while
    leaving even very dark legitimate images unaffected.
    """
    from PIL import Image, ImageStat

    img = Image.open(image_path).convert("RGB")
    stat = ImageStat.Stat(img)
    mean_brightness = sum(stat.mean) / 3  # average across R, G, B channels

    if mean_brightness < brightness_threshold:
        raise BlockedImageError(
            f"Generated image appears blocked or invalid. "
            f"Mean brightness: {mean_brightness:.1f}/255 "
            f"(threshold: {brightness_threshold}). "
            f"Content moderation likely returned a black placeholder. "
            f"Consider a different source image or a provider with a "
            f"different moderation profile."
        )


# ---------------------------------------------------------------------------
# Provider implementation
# ---------------------------------------------------------------------------

class FalFluxKontextProvider(ImageProvider):
    """
    fal.ai Flux Kontext Pro — reference-image-guided editorial still generation.

    Phase 4 default provider. The only provider implemented in Phase 4.
    See providers/base.py for the interface contract.
    """

    def __init__(
        self,
        model: str = "fal-ai/flux-pro/kontext",
        brightness_threshold: float = 10.0,
    ):
        self._model = model
        self._brightness_threshold = brightness_threshold

    @property
    def name(self) -> str:
        return "fal-flux-kontext"

    @property
    def capabilities(self) -> dict:
        return {
            "reference_image":    True,
            "multi_reference":    False,
            "aspect_ratios":      ["1:1", "3:4", "4:5", "16:9", "9:16"],
            "moderation":         "standard",
            "local":              False,
            "cost_per_image_usd": 0.06,
        }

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
        Upload the reference image, submit a generation request to fal.ai,
        download the result, validate it, and save to output_path.

        Returns generation metadata dict conforming to the ImageProvider contract.

        Raises:
            BlockedImageError: if the generated image fails the brightness check.
            RuntimeError:      if fal.ai returns no images.
            httpx.HTTPError:   if the result download fails.
            ImportError:       if fal-client is not installed.
        """
        try:
            import fal_client
        except ImportError:
            raise ImportError(
                "fal-client is not installed. Run: pip install fal-client"
            )

        # --- Upload reference image to fal.ai CDN ---
        print(f"  ↑ Uploading reference image...")
        source_url = fal_client.upload_file(str(reference_image_path))

        # --- Submit generation request ---
        print(f"  ⚙ Generating via {self._model}...")
        t_start = time.time()

        result = fal_client.subscribe(
            self._model,
            arguments={
                "prompt":        prompt,
                "image_url":     source_url,
                "num_images":    1,
                "output_format": output_format,
                "aspect_ratio":  aspect_ratio,
            },
        )

        elapsed_ms = int((time.time() - t_start) * 1000)

        # --- Extract result URL ---
        images = result.get("images") or []
        if not images:
            raise RuntimeError(
                f"fal.ai returned no images. Full response: {result}"
            )

        image_url = images[0]["url"]
        seed = result.get("seed")

        # --- Download generated image ---
        print(f"  ↓ Downloading...")
        resp = httpx.get(image_url, timeout=60)
        resp.raise_for_status()

        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_bytes(resp.content)

        # --- Validity check (blocked image detection) ---
        # Raises BlockedImageError if the image is a black placeholder.
        # Caller is responsible for catching, cleaning up, and recording failure.
        _check_image_validity(output_path, brightness_threshold=self._brightness_threshold)

        print(f"  ✓ Saved → {output_path.name}  ({elapsed_ms}ms)")

        return {
            "provider":           self.name,
            "model":              self._model,
            "prompt":             prompt,
            "source_url":         source_url,
            "result_url":         image_url,
            "seed":               seed,
            "aspect_ratio":       aspect_ratio,
            "output_format":      output_format,
            "generation_time_ms": elapsed_ms,
        }
