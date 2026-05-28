"""
providers/base.py — Abstract image provider interface.

This module defines the renderer/orchestrator boundary.

Everything ABOVE this interface is production logic (stateful):
  continuity management, prompt construction, metadata tracking, shot planning.

Everything BELOW this interface is render execution (stateless):
  API calls, image download, provider-specific authentication and behavior.

The orchestration layer (generator.py, main.py) imports from providers.base
and calls provider.generate(). It never touches provider-specific APIs directly.

Adding a new provider means implementing ImageProvider here and registering it
in providers/__init__.py. Nothing else in the orchestration layer changes.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from pathlib import Path


# ---------------------------------------------------------------------------
# Shared exception — lives at the interface layer, not inside any provider
# ---------------------------------------------------------------------------

class BlockedImageError(RuntimeError):
    """
    Raised when a generated image is detected as blocked or invalid.

    Defined here (at the interface boundary) so callers import from the
    interface, not from a specific provider implementation. This keeps
    caller code decoupled from provider internals.

    Common causes:
      - Content moderation filtering returning a black placeholder
      - API error returning an empty or corrupt image
      - Near-zero brightness image that would be unusable in a carousel

    The orchestration layer catches this, records a failure, and does not
    treat the pack as successfully completed.
    """
    pass


# ---------------------------------------------------------------------------
# Provider interface
# ---------------------------------------------------------------------------

class ImageProvider(ABC):
    """
    Abstract base class for all image generation providers.

    The orchestrator calls generate() and knows nothing about the underlying
    API, authentication, model specifics, or image validity logic.

    Implementors:
      - providers/fal_flux_kontext.py  (Phase 4 — current)
      - providers/comfyui_local.py     (Phase 7+ — multi-reference IP-Adapter)
      - providers/openai_images.py     (future — fast iteration)
    """

    @property
    @abstractmethod
    def name(self) -> str:
        """
        Human-readable provider identifier for logging and metadata.
        Example: "fal-flux-kontext"
        """

    @property
    @abstractmethod
    def capabilities(self) -> dict:
        """
        Declare what this provider supports.

        Expected keys:
            reference_image (bool):     Accepts a reference image input.
            multi_reference (bool):     Accepts multiple reference images.
            aspect_ratios (list[str]):  Supported aspect ratio strings.
            moderation (str):           Moderation level: "standard" | "relaxed" | "none".
            local (bool):               Runs locally (no external API call).
            cost_per_image_usd (float): Approximate cost per generated image.

        The orchestrator uses these to validate routing decisions and
        warn when a capability is requested that the provider doesn't support.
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
        Generate one image and save it to output_path.

        Args:
            prompt:               The assembled generation prompt.
            reference_image_path: Path to the source/reference image.
            output_path:          Where to save the generated image.
            aspect_ratio:         Target aspect ratio (e.g. "3:4", "4:5").
            output_format:        Image format ("jpeg" or "png").
            **kwargs:             Provider-specific optional parameters.

        Returns:
            dict with at minimum:
                provider (str):           self.name
                model (str):              specific model/version used
                prompt (str):             the prompt sent to the renderer
                seed (int | None):        generation seed if available
                generation_time_ms (int): wall-clock generation time
                result_url (str):         URL of the generated image (if applicable)
                aspect_ratio (str):       aspect ratio used
                output_format (str):      output format used

        Raises:
            BlockedImageError:  if the generated image fails validity check.
            RuntimeError:       if the provider returns no usable output.
        """
