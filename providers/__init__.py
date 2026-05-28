"""
providers/__init__.py — Image provider factory.

The orchestration layer imports from here. It never touches provider-specific
modules directly — it calls get_provider() and receives a configured
ImageProvider instance.

Phase 4: single provider only (fal-flux-kontext).
Future phases: add routing logic here based on config and capability requirements.
"""

from __future__ import annotations

from providers.base import BlockedImageError, ImageProvider


def get_provider(config: dict) -> ImageProvider:
    """
    Return a configured ImageProvider for the current run.

    In Phase 4, the only provider is fal-flux-kontext. The factory is the
    correct place to add multi-provider routing in future phases — nothing
    else in the orchestration layer needs to change.

    Args:
        config: The loaded config.yaml dict (full config, not a sub-section).

    Returns:
        A fully configured ImageProvider instance ready to call generate().

    Raises:
        ValueError: if an unknown provider name is specified in config.
    """
    from providers.fal_flux_kontext import FalFluxKontextProvider

    gen_cfg = config.get("generation", {})

    provider_name = gen_cfg.get("provider", "fal-flux-kontext")

    if provider_name == "fal-flux-kontext":
        return FalFluxKontextProvider(
            model=gen_cfg.get("model", "fal-ai/flux-pro/kontext"),
            brightness_threshold=float(
                gen_cfg.get("blocked_brightness_threshold", 10.0)
            ),
        )

    raise ValueError(
        f"Unknown provider: {provider_name!r}. "
        f"Phase 4 supports only 'fal-flux-kontext'. "
        f"Check generation.provider in config.yaml."
    )


__all__ = [
    "BlockedImageError",
    "ImageProvider",
    "get_provider",
]
