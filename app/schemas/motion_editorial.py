"""D5/D6 editorial beats and scene records, independent of renderer implementation."""

from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class EditorialModel(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True, allow_inf_nan=False)


class EditorialBeat(EditorialModel):
    scene_id: str = Field(min_length=1, max_length=64)
    t0_ms: int = Field(strict=True, ge=0, le=60000)
    t1_ms: int = Field(strict=True, gt=0, le=60000)
    edit_style: Literal[
        "opening", "source_full", "phrase", "source_caption", "hero", "split", "full_gfx", "evidence", "flow", "stat"
    ]
    format: Literal["M01", "M02", "M03", "M04", "M05"]
    hook_role: Literal["plant", "develop", "rehook", "close"]


class SceneAnchor(EditorialModel):
    kind: Literal["word", "segment"]
    text: str = Field(min_length=1, max_length=400)
    t_ms: int = Field(strict=True, ge=0, le=60000)
    confidence: Literal["estimated", "verified"]


class SceneSource(EditorialModel):
    phrase: str = Field(max_length=1000)
    in_ms: int = Field(strict=True, ge=0, le=60000)
    out_ms: int = Field(strict=True, gt=0, le=60000)
    anchors: tuple[SceneAnchor, ...] = Field(max_length=64)


class SceneState(EditorialModel):
    id: str = Field(min_length=1, max_length=64)
    delta_from_prev: str | None = Field(max_length=400)


class SceneText(EditorialModel):
    element_id: str | None = None
    string: str = Field(min_length=1, max_length=400)
    hold_s: float = Field(ge=0.3, le=60)


class ProtectedRegion(EditorialModel):
    x: float = Field(ge=0, le=1)
    y: float = Field(ge=0, le=1)
    width: float = Field(gt=0, le=1)
    height: float = Field(gt=0, le=1)


class SceneConcept(EditorialModel):
    attention_driver: Literal["source_action", "cut", "reframe", "graphic"] | None = Field(
        default=None,
        exclude_if=lambda value: value is None,
        description="Como a cena conduz a atenção. Descreva o efeito em gain e localize-o na EDL e nos estados.",
    )
    relation: Literal["business_evidence", "atmosphere", "metaphor"] | None = None
    gain: str = Field(min_length=1, max_length=400)
    format: Literal["M01", "M02", "M03", "M04", "M05"]
    operation: Literal["reveal", "compare", "transform", "detail", "sequence", "invite"]
    entry: Literal["cut", "dissolve", "fade", "settle"]
    exit: Literal["cut", "dissolve", "fade", "settle"]
    protected_region: ProtectedRegion | None
    states: tuple[SceneState, ...] = Field(min_length=1, max_length=12)
    text: tuple[SceneText, ...] = Field(max_length=16)


class SceneAsset(EditorialModel):
    id: str = Field(min_length=1, max_length=100)
    kind: Literal["video", "image", "audio"]
    role: Literal["plate", "brand", "support", "sound", "stock_complement", "person_matte"]


class SceneChecks(EditorialModel):
    progression: Literal["pass", "fail", "not_checked", "not_applicable"]
    readable: Literal["pass", "fail", "not_checked", "not_applicable"]
    occupancy: Literal["pass", "fail", "not_checked", "not_applicable"]
    audio: Literal["pass", "fail", "not_checked", "not_applicable"]


class SceneRecord(EditorialModel):
    scene_id: str = Field(min_length=1, max_length=64)
    revision: int = Field(strict=True, ge=1)
    source: SceneSource
    concept: SceneConcept
    assets: tuple[SceneAsset, ...] = Field(min_length=1, max_length=32)
    checks: SceneChecks
