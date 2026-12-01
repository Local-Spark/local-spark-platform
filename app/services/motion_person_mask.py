"""B5 M02 person matte contract and Chromium occlusion guard (no Remotion)."""

import hashlib
import json
from pathlib import Path
from typing import Any

from app.schemas.motion_production import HTMLMotionComposition, MotionConstructionPlan
from app.services.auth import AuthError

RUNTIME = Path(__file__).resolve().parents[1] / "assets/motion_video/person-mask-v1.js"
RUNTIME_SHA256 = "5cff0d1d411c7dff05022aa0133986b6439f6d60645f713f93a095d2c6641658"
MATTE_ASSET = "assets/person-matte.png"
PERSON_MASK_CONTRACT = {
    "version": "motion-person-mask-v1",
    "adapter": "rvm-onnx-v1",
    "matte_asset": MATTE_ASSET,
    "rules": (
        "M02: sujeito = gravação do cliente com matte alpha na frente; mundo/plate atrás "
        "(layer full-bleed z_index < 10). Texto de oclusão fica atrás do vídeo na região "
        "protegida ou ao lado dela. Matte só da gravação autorizada (assets/person-matte.png), "
        "RVM temporal local com pesos verificados, folhas alpha internas sincronizadas por source.currentTime. "
        "Ausência ou cobertura insuficiente impede M02; mantenha a gravação inteira em outro layout. "
        "adapter versionado, claim antes de IO. Sem avatar/HeyGen/TTS. Crop não empurra o "
        "sujeito para fora. A guarda aplica a máscara depois do video-reel (seek externo)."
    ),
}


def person_mask_ready(context: dict[str, Any]) -> bool:
    return (
        context.get("person_mask_contract", {}).get("version") == PERSON_MASK_CONTRACT["version"]
        and context.get("person_mask_status") == "ready"
        and any(m.get("asset_id") == MATTE_ASSET for m in context.get("available_materials", []))
    )


def validate_person_mask(artifact: HTMLMotionComposition | MotionConstructionPlan, context: dict[str, Any]) -> None:
    contract = context.get("person_mask_contract")
    if contract is None:
        return
    if contract.get("version") != PERSON_MASK_CONTRACT["version"]:
        raise AuthError("MOTION_PERSON_MASK_CONTRACT_INVALID", 409)
    plan = artifact.motion_plan
    if plan is None or not plan.edit_plan:
        return
    ready = person_mask_ready(context)
    for beat, scene in zip(plan.edit_plan, plan.scenes, strict=True):
        if beat.format != "M02":
            continue
        if not ready:
            raise AuthError("MOTION_PERSON_MASK_REQUIRED", 409)
        layout, record = scene.video_layout, scene.scene_record
        if layout is None or layout.mode != "cover" or layout.design is None:
            raise AuthError("MOTION_PERSON_MASK_LAYOUT_INVALID", 409)
        if not any(
            layer.box.model_dump() == {"x": 0, "y": 0, "width": 1, "height": 1} and layer.z_index < 10
            for layer in layout.design.layers
        ):
            raise AuthError("MOTION_PERSON_MASK_WORLD_REQUIRED", 409)
        region = None if record is None else record.concept.protected_region
        if region is None or region.x + region.width > 1 or region.y + region.height > 1:
            raise AuthError("MOTION_PERSON_MASK_REGION_REQUIRED", 409)
        if record is None or not any(a.id == MATTE_ASSET and a.role == "person_matte" for a in record.assets):
            raise AuthError("MOTION_PERSON_MASK_ASSET_REQUIRED", 409)
        edit = layout.edit
        if edit is not None:
            sx = region.x + region.width / 2
            sy = region.y + region.height / 2
            for crop in (edit.crop_from, edit.crop_to):
                if max(abs(crop.x), abs(crop.y)) > (crop.scale - 1) / 2 + 1e-9:
                    raise AuthError("MOTION_VIDEO_CROP_UNSAFE", 409)
                half = 0.5 / crop.scale
                vx, vy = 0.5 + crop.x, 0.5 + crop.y
                if not (vx - half < sx < vx + half and vy - half < sy < vy + half):
                    raise AuthError("MOTION_VIDEO_CROP_UNSAFE", 409)


def person_mask_scene_init(artifact: HTMLMotionComposition, context: dict[str, Any], original: str) -> str:
    """Outermost seek wrapper: clear matte → prior guards → reapply matte → occlusion proof."""
    if not person_mask_ready(context):
        return original
    validate_person_mask(artifact, context)
    try:
        temporal = context.get("person_mask_timeline")
        source = (RUNTIME.with_name("person-mask-v2.js") if temporal else RUNTIME).read_bytes()
        expected = "064de87588055ffca9f377d27c6f09d0b948f0dea470e1c2fb6dcb7d5db2c697" if temporal else RUNTIME_SHA256
        if hashlib.sha256(source).hexdigest() != expected:
            raise ValueError
    except (OSError, ValueError):
        raise AuthError("MOTION_PERSON_MASK_RUNTIME_CHANGED", 409) from None
    assert artifact.motion_plan is not None
    formats = {b.scene_id: b.format for b in artifact.motion_plan.edit_plan or ()}
    payload = {
        "matte": MATTE_ASSET,
        **({"timeline": temporal} if temporal else {}),
        "scenes": [
            {
                "id": scene.id,
                "start_ms": scene.start_ms,
                "end_ms": scene.end_ms,
                "format": formats.get(scene.id),
                "video_element_id": scene.video_layout.video_element_id if scene.video_layout else None,
                "text_element_ids": list(scene.video_layout.text_element_ids) if scene.video_layout else [],
                "protected_region": (
                    scene.scene_record.concept.protected_region.model_dump(mode="json")
                    if scene.scene_record and scene.scene_record.concept.protected_region
                    else None
                ),
            }
            for scene in artifact.motion_plan.scenes
        ],
    }
    return ";(" + source.decode() + ")(" + json.dumps(payload) + ", function(){\n" + original + "\n});"
