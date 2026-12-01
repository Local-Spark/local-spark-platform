"""Stock eligibility/provenance gate. Stock is never evidence of a customer's business."""

from typing import Any

from app.schemas.motion_production import HTMLMotionComposition, MotionConstructionPlan
from app.services.auth import AuthError

STOCK_CONTRACT = {
    "version": "motion-stock-complement-v1",
    "minimum_kit_photos": 3,
    "queries": {
        "warm-ambient": "warm sunlight shadows abstract texture no people no faces no logos",
        "light-friendly": "bright sunlight abstract texture no people no faces no logos",
        "elegant-quiet": "soft evening light abstract texture no people no faces no logos",
    },
    "rules": "Kit e gravação primeiro. Stock somente atmosférico/metáfora em M01/M03 quando houver menos "
    "de 3 fotos úteis; nunca produto, equipe, espaço ou evidência do negócio. Exigir provider/id/licença/query "
    "e sha256 de cada asset, credencial, budget explícito e efeito durável antes de buscar. "
    "Não inventar stock disponível. Sem adapter autorizado, usar somente inventário atual. "
    "Antes de usar, examine asset_previews: rejeite rosto humano, texto visível e imagem fora do tema. "
    "No review, factuality falha se stock parecer produto/espaço/equipe do negócio; composition "
    "falha com rostos/textos indesejados ou relação atmosférica sem fundamento nos frames.",
}


def stock_eligibility(context: dict[str, Any], *, configured: bool, budget: int) -> str:
    if not configured or budget <= 0:
        return "stock_not_configured"
    photos = [
        m
        for m in context.get("available_materials", [])
        if m.get("role") in {"product", "business_space", "submitted_material"} and m.get("kind", "image") == "image"
    ]
    return "kit_sufficient" if len(photos) >= 3 else "stock_candidate"


def validate_stock(artifact: HTMLMotionComposition | MotionConstructionPlan, context: dict[str, Any]) -> None:
    items = {m["asset_id"]: m for m in context.get("available_materials", []) if m.get("kind") == "stock_complement"}
    plan = artifact.motion_plan
    if not items or plan is None:
        return
    if context.get("stock_complement_contract", {}).get("version") != "motion-stock-complement-v1":
        raise AuthError("MOTION_STOCK_POLICY_REQUIRED", 409)
    for scene in plan.scenes:
        used = {e.asset_id for e in scene.elements} & items.keys()
        if not used:
            continue
        record = scene.scene_record
        if (
            record is None
            or "assets/logo.png" in used
            or "assets/source.mp4" in used
            or record.concept.format not in {"M01", "M03"}
            or record.concept.relation not in {"atmosphere", "metaphor"}
            or any(b.scene_id == scene.id and b.edit_style == "evidence" for b in plan.edit_plan or ())
        ):
            raise AuthError("MOTION_STOCK_IDENTITY_FORBIDDEN", 409)
        for identifier in used:
            item = items[identifier]
            if not all(item.get(key) for key in ("provider", "provider_id", "license", "query", "sha256")) or not any(
                a.id == identifier and a.role == "stock_complement" for a in record.assets
            ):
                raise AuthError("MOTION_STOCK_PROVENANCE_REQUIRED", 409)
