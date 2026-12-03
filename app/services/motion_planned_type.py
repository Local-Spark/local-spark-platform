"""Check explicit typographic decisions against the pinned Reel contracts before implementation."""

import re
from functools import lru_cache
from typing import Any

from PIL import ImageFont

from app.adapters.motion_inputs import FONTS
from app.schemas.motion_production import HTMLMotionComposition, MotionConstructionPlan
from app.services.auth import AuthError

ERROR = "MOTION_PLANNED_TYPE_INVALID"
_FAMILIES = {"DejaVu Serif": "DejaVuSerif.ttf", "DejaVu Sans": "DejaVuSans.ttf"}
_COLOR = re.compile(r"#[0-9a-fA-F]{6}\b")
_SIZE = re.compile(r"(\d+(?:\.\d+)?)\s*px\b", re.IGNORECASE)


@lru_cache(maxsize=64)
def _font(family: str, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(str(FONTS / _FAMILIES[family]), size)


def text_width(appearance: str, word: str) -> float | None:
    sizes = _SIZE.findall(appearance)
    families = [family for family in _FAMILIES if family.casefold() in appearance.casefold()]
    if len(families) != 1 or len(sizes) != 1:
        return None
    size = float(sizes[0])
    if not 1 <= size <= 4096:
        return None
    # Pillow accepts integer sizes across supported versions. Scale fractional CSS pixels.
    font = _font(families[0], round(size))
    left, _, right, _ = font.getbbox(word)
    return max(font.getlength(word), right - min(left, 0)) * size / font.size


def _glyph_color(appearance: str) -> str | None:
    explicit = re.search(
        r"(?<![-\w])(?:glifos?|glyphs?|color|cor do texto)\s*[:=]?\s*(#[0-9a-f]{6})\b", appearance, re.I
    )
    if explicit:
        return explicit[1].upper()
    # Historical plans describe text and its plate in prose. Only interpret an
    # unambiguous text color, excluding colors explicitly attributed to a surface.
    text_style = re.sub(r"(?:fundo|background|placa|scrim)\s*[:=]?\s*#[0-9a-f]{6}\b", "", appearance, flags=re.I)
    colors = {c.upper() for c in _COLOR.findall(text_style)}
    return colors.pop() if len(colors) == 1 else None


def type_issues(plan: MotionConstructionPlan | HTMLMotionComposition, context: dict[str, Any]) -> list[str]:
    brief = context.get("creative_brief") or {}
    version = context.get("video_reel_contract", {}).get("version")
    if not (
        version in {"motion-video-reel-v4", "motion-video-reel-v5"}
        and context.get("creative_gallery_contract", {}).get("version") == "motion-creative-gallery-v1"
        and brief.get("motion_reference")
        and plan.motion_plan
        and plan.scene_direction
    ):
        return []
    split_words = context.get("visual_progression_contract", {}).get("version") == "motion-progression-v3"
    canvas = context.get("output", {}).get("width")
    directions = {s.scene_id: {e.element_id: e.appearance for e in s.elements} for s in plan.scene_direction.scenes}
    issues = []
    for scene in plan.motion_plan.scenes:
        layout = scene.video_layout
        if not scene.scene_record or not layout or not layout.design:
            continue
        elements = {e.id: e for e in scene.elements}
        for item in scene.scene_record.concept.text:
            key = item.element_id
            if key is None:
                continue
            where = f"{scene.id}/{key}"
            if version == "motion-video-reel-v4" and split_words and len(item.string.split()) > 1:
                issues.append(f"{where}: separar as palavras em elementos com placas exclusivas.")
            appearance = directions.get(scene.id, {}).get(key, "")
            if version == "motion-video-reel-v5" and key and key == getattr(layout, "cta_element_id", None):
                height = context.get("output", {}).get("height")
                top = re.search(r"\by\s*=\s*(\d+)\s*px", elements[key].coordination, re.I)
                sizes = _SIZE.findall(appearance)
                if height and top and len(sizes) == 1 and "duas linhas" in appearance.lower():
                    bottom = int(top[1]) + 2 * float(sizes[0])
                    if bottom > height * 0.78:
                        issues.append(
                            f"{where}: convite termina em {bottom:g}px e a área de leitura termina em "
                            f"{height * 0.78:g}px. Recompor o grupo de texto e assinatura antes da implementação."
                        )
            color = _glyph_color(appearance)
            bg = brief.get("palette", {}).get("roles", {}).get("bg", "").upper()
            if (
                version == "motion-video-reel-v4"
                and color
                and (color == bg and color != "#FFFFFF" or min(bytes.fromhex(color[1:])) < 240)
            ):
                issues.append(f"{where}: declarar #FFFFFF para os glifos.")
            if version == "motion-video-reel-v5" and color:
                palette = {v[:7].upper() for v in brief["palette"]["roles"].values()}
                if color not in palette and min(bytes.fromhex(color[1:])) < 240:
                    issues.append(f"{where}: escolher uma cor do kit para os glifos.")
            plates = [
                layer
                for layer in layout.design.layers
                if layer.shape == "rectangle"
                and elements[layer.element_id].role == "graphic"
                and elements[layer.element_id].related_element_ids == (key,)
            ]
            if canvas and len(plates) == 1:
                width = max((text_width(appearance, line) or 0 for line in item.string.splitlines()), default=0)
                available = plates[0].box.width * canvas
                if width is not None and width > available:
                    issues.append(f"{where}: texto mede {width:.1f}px para placa de {available:.1f}px.")
    return issues


def validate_planned_type(plan: MotionConstructionPlan | HTMLMotionComposition, context: dict[str, Any]) -> None:
    if type_issues(plan, context):
        raise AuthError(ERROR, 409)
