"""Planning data consumed by validation, implementation and temporal evidence selection."""

from typing import TYPE_CHECKING, Any

from app.services.auth import AuthError

if TYPE_CHECKING:
    from app.schemas.motion_production import HTMLMotionComposition, MotionConstructionPlan
    from app.services.motion_protocols import MotionModelRequest

STAGING_CONTRACT = {
    "version": "motion-staging-v1",
    "rules": (
        "Planeje a peça inteira em staging.moments, um por cena, mesmos IDs/ordem. contribution diz qual "
        "informação/sensação nova a imagem desenvolve; development descreve a ação e sua consequência; "
        "sustained_value explica o que sustenta uma permanência, sem exigir movimento contínuo. "
        "Escolha protagonista existente e media_relation (recording_dominant, integrated ou graphic). "
        "material_element_ids enumera exatamente os elementos imagem/vídeo daquela cena. "
        "inspect_start_ms/inspect_end_ms delimitam a ação ou permanência de maior risco dentro da cena. "
        "Para cada passagem, transition liga next_scene_id, elementos existentes das duas cenas e intervalo "
        "que cruza sua fronteira. Descreva origin/crossing/destination como estados relacionados; última "
        "cena usa null. Esses intervalos serão renderizados e entregues à crítica. "
        "Se faltar material indispensável, liste unavailable_materials; implementação será bloqueada para "
        "revisar direção/obtenção, nunca substitua silenciosamente por desenho simples. Lista vazia exige "
        "direção realizável com os materiais fornecidos ou ilustrações explicitamente habilitadas/declaradas. "
        "Não existem vídeo gerado, tomadas novas, reconstrução 3D ou segmentação automática de pessoas. "
        "Uma fonte pode participar de tipografia, oclusão e camadas, preservando tempo/voz/ação relevante. "
        "Não imponha número de cenas, efeitos ou cortes. Conteúdo declarado não comprova qualidade: "
        "a crítica deve observar a peça e distinguir direção/material de implementação."
        " Na crítica, cada issue inclui repair_kind: implementation para defeito local corrigível sem mudar "
        "o plano; direction/material para insuficiência da direção ou material; uncertain sem evidência. "
        "Somente implementation pode ser actionable. Problema major/blocking de direction/material exige "
        "verdict reject: o fluxo preserva a candidata e encaminha revisão ao planejamento, sem remendar "
        "silenciosamente o plano aprovado. Omissões de inspeção impedem certificar cobertura integral."
    ),
}


PHOTO_STAGING_CONTRACT_V1 = {
    **STAGING_CONTRACT,
    "version": "motion-staging-photo-v1",
    "rules": STAGING_CONTRACT["rules"].replace(
        "recording_dominant, integrated ou graphic", "photo_dominant, integrated ou graphic"
    )
    + (
        " Nesta versão a fonte são fotografias: photo_dominant significa que uma foto autorizada "
        "é protagonista; integrated relaciona uma foto autorizada a texto/grafismos. Ambas exigem "
        "elemento image com asset_id de fotografia disponibilizada, não vídeo nem ilustração gerada. "
        "graphic descreve cena editorial realmente gráfica, não uma forma de disfarçar fotografia. "
        "recording_dominant não se aplica. Não invente movimento dentro da cena fotografada. "
        "O plano descreve enquadramento, relações, leitura e passagem, sem exigir zoom ou scale."
    ),
}


PHOTO_STAGING_CONTRACT = {
    **PHOTO_STAGING_CONTRACT_V1,
    "version": "motion-staging-photo-v2",
    "rules": PHOTO_STAGING_CONTRACT_V1["rules"]
    .replace(
        "sustained_value explica o que sustenta uma permanência, sem exigir movimento contínuo.",
        "sustained_value descreve a leitura e o percurso contínuo de Ken Burns durante todo hold da foto.",
    )
    .replace(
        "O plano descreve enquadramento, relações, leitura e passagem, sem exigir zoom ou scale.",
        "O plano descreve scale suave e pan leve contínuos da fotografia inteira durante a leitura, "
        "sem animar objetos internos nem simular filmagem; protege foco e bordas. "
        "Declare entrada/saída temporal do texto e scale na entrega à marca conforme photo_intent_contract. "
        "Essas são instruções de construção, não gates estéticos automáticos.",
    ),
}


def staging_enabled(context: dict[str, Any]) -> bool:
    contract = context.get("staging_contract")
    if contract is None:
        return False
    if contract not in (STAGING_CONTRACT, PHOTO_STAGING_CONTRACT_V1, PHOTO_STAGING_CONTRACT):
        raise AuthError("MOTION_STAGING_CONTRACT_CHANGED", 409)
    return True


def validate_staging(artifact: "MotionConstructionPlan | HTMLMotionComposition", context: dict[str, Any]) -> None:
    enabled = staging_enabled(context)
    staging, plan = artifact.staging, artifact.motion_plan
    if not enabled:
        if staging is not None:
            raise AuthError("MOTION_STAGING_UNEXPECTED", 409)
        return
    if staging is None or plan is None:
        raise AuthError("MOTION_STAGING_REQUIRED", 409)
    photo = context["staging_contract"] in (PHOTO_STAGING_CONTRACT_V1, PHOTO_STAGING_CONTRACT)
    if staging.version != context["staging_contract"]["version"]:
        raise AuthError("MOTION_STAGING_CONTRACT_CHANGED", 409)
    if [m.scene_id for m in staging.moments] != [s.id for s in plan.scenes]:
        raise AuthError("MOTION_STAGING_SCENES_INVALID", 409)
    for index, (moment, scene) in enumerate(zip(staging.moments, plan.scenes, strict=True)):
        elements = {e.id: e for e in scene.elements}
        materials = {e.id for e in scene.elements if e.role in {"image", "video"}}
        photographs = {
            e.id
            for e in scene.elements
            if e.role == "image"
            and e.asset_id
            in {
                item["asset_id"]
                for item in context.get("available_materials", [])
                if item["asset_id"].startswith("assets/photo-")
            }
        }
        relation_invalid = (
            (
                moment.media_relation == "recording_dominant"
                or (moment.media_relation in {"photo_dominant", "integrated"} and not photographs)
                or (moment.media_relation == "photo_dominant" and moment.protagonist_id not in photographs)
            )
            if photo
            else (
                moment.media_relation == "photo_dominant"
                or (moment.media_relation != "graphic" and not any(e.role == "video" for e in scene.elements))
            )
        )
        if (
            moment.protagonist_id not in elements
            or len(set(moment.material_element_ids)) != len(moment.material_element_ids)
            or set(moment.material_element_ids) != materials
            or not scene.start_ms <= moment.inspect_start_ms < moment.inspect_end_ms <= scene.end_ms
            or relation_invalid
        ):
            raise AuthError("MOTION_STAGING_MOMENT_INVALID", 409)
        transition = moment.transition
        if index == len(plan.scenes) - 1:
            if transition is not None:
                raise AuthError("MOTION_STAGING_TRANSITION_INVALID", 409)
            continue
        following = plan.scenes[index + 1]
        targets = set(elements) | {e.id for e in following.elements}
        # A swipe advances between two independently playable MP4s at an exact frame boundary.
        manual_cut = (
            transition is not None
            and context.get("request", {}).get("format") == "carousel_motion"
            and following.start_ms in context.get("carousel_sequence", {}).get("page_starts_ms", ())
            and scene.end_ms == following.start_ms == transition.start_ms == transition.end_ms
        )
        if (
            transition is None
            or transition.next_scene_id != following.id
            or len(set(transition.element_ids)) != len(transition.element_ids)
            or not set(transition.element_ids) <= targets
            or not (
                manual_cut
                or (
                    scene.start_ms <= transition.start_ms < transition.end_ms <= following.end_ms
                    and (
                        transition.start_ms < following.start_ms < transition.end_ms
                        or transition.start_ms <= following.start_ms < scene.end_ms <= transition.end_ms
                    )
                )
            )
        ):
            raise AuthError("MOTION_STAGING_TRANSITION_INVALID", 409)


def require_staging_materials(artifact: "MotionConstructionPlan", context: dict[str, Any]) -> None:
    validate_staging(artifact, context)
    if artifact.staging is not None and artifact.staging.unavailable_materials:
        raise AuthError("MOTION_STAGING_REQUIRES_PLAN_REVISION", 409)


def staging_input(job: "MotionModelRequest") -> dict[str, Any] | None:
    if not staging_enabled(job.context):
        return None
    return {
        "version": "motion-material-inventory-v1",
        "assets": [{"asset_id": a.id, "mime_type": a.mime_type, "sha256": a.sha256} for a in job.assets],
        "source_samples": [{"at_ms": f.ms, "sha256": f.sha256} for f in job.source_frames],
        "image_generation": job.context.get("illustration_generation"),
        "limits": (
            "Inventário de bytes disponíveis, não análise semântica automática. Observe os anexos e descreva "
            "somente ações/detalhes visíveis; quadros esparsos não provam continuidade. Ilustrações habilitadas "
            "são conceituais, não novas fotos documentais do negócio. Zoom não cria outra tomada. "
            "Para apresentar uma oferta, escolha a representação pelo significado da cena e pela referência: "
            "tipografia, objeto gráfico ou mídia pertinente. Se o briefing exige demonstrar uma ação real, "
            "é preciso material que a mostre. Nunca identifique uma ação filmada como outra. "
            "Campos de staging serão preservados no código e usados para escolher evidência da revisão."
        ),
    }
