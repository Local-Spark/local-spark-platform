"""Versioned creative envelope; identity comes from the confirmed business kit."""

from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class GalleryModel(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True, allow_inf_nan=False)


class MotionDials(GalleryModel):
    enter_ms: int = Field(strict=True, ge=140, le=360)
    settle_overshoot: float = Field(ge=0, le=0.1)
    stagger_step_ms: int = Field(strict=True, ge=24, le=64)
    parallax_layers: int = Field(strict=True, ge=0, le=3)
    accents_per_scene: int = Field(strict=True, ge=0, le=2)
    max_blur_scenes: int = Field(strict=True, ge=0, le=2)


class SafeMargins(GalleryModel):
    top: int = Field(strict=True, ge=0)
    bottom: int = Field(strict=True, ge=0)
    side: int = Field(strict=True, ge=0)


class GalleryChrome(GalleryModel):
    mode: Literal["none", "soft-rule", "card", "split-band"]
    rule_color: str | None
    corner: int = Field(strict=True, ge=0)
    safe_margins_9_16: SafeMargins


class CreativeEnvelope(GalleryModel):
    identity_id: str = Field(min_length=1, max_length=100)
    chrome: GalleryChrome
    motion_intensity: Literal["low", "med", "high"]
    motion_dials: MotionDials
    headline_formula: Literal["calm-claim", "soft-invite", "curiosity-gap", "number-promise"]
    pacing: Literal["slow-balanced", "balanced", "rapid-fire"]
    hook_archetype: Literal["soft-pause", "warm-ritual", "soft-curiosity", "small-list"]
    subtitle_pack: Literal["kit-clean", "kit-kinetic-only", "off"]
    music_mood: Literal["warm-ambient", "light-friendly", "elegant-quiet"]
    broll_policy: Literal["kit-first"]
    stock_complement: Literal["gated"]


class GalleryPaletteRoles(GalleryModel):
    bg: str = Field(pattern=r"^#[0-9a-fA-F]{6}$")
    ink: str = Field(pattern=r"^#[0-9a-fA-F]{6}$")
    accent: str = Field(pattern=r"^#[0-9a-fA-F]{6}$")
    scrim: str = Field(pattern=r"^#[0-9a-fA-F]{8}$")


class GalleryPalette(GalleryModel):
    roles: GalleryPaletteRoles
    source: str = Field(min_length=1)


class GalleryTypography(GalleryModel):
    display: str = Field(min_length=1)
    body: str = Field(min_length=1)
    label: str = Field(min_length=1)
    min_readable_px: int = Field(strict=True, gt=0)
    source: str = Field(min_length=1)


class RetentionSpine(GalleryModel):
    version: Literal["short-retention-spine-v1"]
    plant_end_fraction: float = Field(gt=0, le=0.3)
    rehook_window: tuple[float, float]
    close_start_fraction: float = Field(ge=0.6, lt=1)
    rules: str = Field(min_length=1)


class MovementProfile(GalleryModel):
    status: Literal["measured"]
    amplitude: float | None = Field(ge=0)
    near_still_fraction: float = Field(ge=0, le=1)
    peak_times_s: list[float]


class MovementReference(GalleryModel):
    slug: str
    preview_sha256: str = Field(pattern=r"^[0-9a-f]{64}$")
    filmstrip_sha256: str = Field(pattern=r"^[0-9a-f]{64}$")
    video_sha256: str = Field(pattern=r"^[a-f0-9]{64}$")
    video: str
    sheet: str
    mechanism: str
    metrics: MovementProfile


class FrozenCreativeBrief(GalleryModel):
    motion_reference: MovementReference | None = None
    retention_spine: RetentionSpine | None = None
    version: Literal["motion-creative-gallery-v1"]
    run_id: str = Field(min_length=1)
    resolved_at: str = Field(min_length=1)
    registry_sha256: str = Field(pattern=r"^[0-9a-f]{64}$")
    kit_id: str = Field(min_length=1)
    kit_version: int = Field(strict=True, gt=0)
    kit_revision: int = Field(strict=True, gt=0)
    palette: GalleryPalette
    typography: GalleryTypography
    envelope: CreativeEnvelope
    warning: Literal["MOTION_CREATIVE_IDENTITY_FALLBACK"] | None
    rationale: str = Field(min_length=1)


class GalleryContract(GalleryModel):
    version: Literal["motion-creative-gallery-v1"]
    rules: str = Field(min_length=1)
