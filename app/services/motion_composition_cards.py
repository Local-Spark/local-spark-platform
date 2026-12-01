"""Static layout studies from the accepted plan and already verified material previews."""

import base64
from io import BytesIO
from typing import Any

from PIL import Image, ImageDraw, ImageOps

from app.adapters.motion_inputs import PreparedMotionInput
from app.schemas.motion_production import MotionConstructionPlan


def composition_cards(plan: MotionConstructionPlan, prepared: PreparedMotionInput) -> list[dict[str, Any]]:
    brief = prepared.context.get("creative_brief") or {}
    if not brief.get("motion_reference") or not plan.motion_plan:
        return []
    previews = dict(prepared.asset_previews)
    cards = []
    for scene in plan.motion_plan.scenes:
        layout = scene.video_layout
        if not layout or not layout.edit or not layout.design:
            continue
        card = Image.new("RGB", (270, 480), brief["palette"]["roles"]["bg"])
        target = layout.edit.source_in_ms + (scene.keyframe_ms or scene.start_ms) - scene.start_ms
        sample = min(prepared.source_frames, key=lambda f: abs(f.ms - target), default=None)
        elements = {element.id: element for element in scene.elements}
        surfaces = [(10, layout.design.viewport, sample, None, "rectangle")]
        for layer in layout.design.layers:
            element = elements[layer.element_id]
            surfaces.append(
                (
                    layer.z_index,
                    layer.box,
                    previews.get(element.asset_id or ""),
                    layer.color if element.role == "graphic" else None,
                    layer.shape,
                )
            )
        for _, box, frame, color, shape in sorted(surfaces, key=lambda item: item[0]):
            size = (max(1, round(box.width * card.width)), max(1, round(box.height * card.height)))
            origin = (round(box.x * card.width), round(box.y * card.height))
            if frame:
                with Image.open(BytesIO(frame.png)) as image:
                    tile = ImageOps.fit(image.convert("RGBA"), size)
            elif color:
                tile = Image.new("RGBA", size)
                draw = ImageDraw.Draw(tile)
                bounds = (0, 0, size[0] - 1, size[1] - 1)
                if shape == "ellipse":
                    draw.ellipse(bounds, fill=color)
                else:
                    draw.rectangle(bounds, fill=color)
            else:
                continue
            card.paste(tile, origin, tile)
        buffer = BytesIO()
        card.save(buffer, format="JPEG", quality=80)
        cards.append(
            {
                "scene_id": scene.id,
                "keyframe_ms": scene.keyframe_ms,
                "source_sample_ms": sample.ms if sample else None,
                "copy": [t.string for t in scene.scene_record.concept.text] if scene.scene_record else [scene.message],
                "jpeg": base64.b64encode(buffer.getvalue()).decode("ascii"),
            }
        )
    return cards
