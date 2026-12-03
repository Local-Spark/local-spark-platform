"""Resolve and bind the gallery before generation; no network or workflow IO."""

import hashlib
import json
from collections.abc import Callable
from copy import deepcopy
from pathlib import Path
from typing import Any
from uuid import UUID, uuid5

from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

from app.schemas.motion_gallery import CreativeEnvelope, FrozenCreativeBrief, GalleryContract
from app.schemas.motion_production import HTMLMotionComposition, MotionConstructionPlan
from app.services.auth import AuthError

REFERENCE_ROOT = Path(__file__).resolve().parents[1] / "assets/motion_reference"
RUNTIME = Path(__file__).resolve().parents[1] / "assets/motion_video/gallery-v1.js"
RUNTIME_SHA256 = "ccac4a9ad1ac098905b0515278fd9b67aabb721dd79843f1e68d9a1c7b090303"

VERSION = "motion-creative-gallery-v1"
DIALS = {
    "low": dict(
        enter_ms=320,
        settle_overshoot=0.02,
        stagger_step_ms=56,
        parallax_layers=1,
        accents_per_scene=0,
        max_blur_scenes=0,
    ),
    "med": dict(
        enter_ms=240,
        settle_overshoot=0.04,
        stagger_step_ms=40,
        parallax_layers=2,
        accents_per_scene=1,
        max_blur_scenes=1,
    ),
    "high": dict(
        enter_ms=180,
        settle_overshoot=0.06,
        stagger_step_ms=30,
        parallax_layers=3,
        accents_per_scene=2,
        max_blur_scenes=2,
    ),
}
DEFAULT = "cafe-pausas-calm-v1"
PROMO = "cafe-pausas-promo-v1"
REGISTRY: dict[str, Any] = {
    "version": VERSION,
    "dials": DIALS,
    "runtime_sha256": RUNTIME_SHA256,
    "identities": {
        DEFAULT: {
            "status": "ACTIVE",
            "kit_id": "cafe-pausas",
            "kit_version": 1,
            "motion_intensity": "low",
            "headline_formula": "calm-claim",
            "pacing": "slow-balanced",
            "hook_archetype": "soft-pause",
            "subtitle_pack": "kit-kinetic-only",
            "music_mood": "warm-ambient",
            "chrome": {"mode": "none", "rule_color": None, "corner": 0},
        },
        PROMO: {
            "status": "ACTIVE",
            "kit_id": "cafe-pausas",
            "kit_version": 1,
            "motion_intensity": "med",
            "headline_formula": "soft-invite",
            "pacing": "balanced",
            "hook_archetype": "soft-curiosity",
            "subtitle_pack": "kit-kinetic-only",
            "music_mood": "light-friendly",
            "chrome": {"mode": "soft-rule", "rule_color": "accent", "corner": 0},
        },
    },
}
# Text-backing for video/photo overlays. Product DOM guard requires black alpha
# .75–.8 (≈#000000BF–#000000CC). Kit primary@55% taught branded plates that fail
# MOTION_VIDEO_READABLE_ACTION_OVERLAY_REQUIRED.
READABLE_TEXT_SCRIM = "#000000C7"

_BRIEF_RULES = (
    "creative_brief é obrigatório e congelado. Copie envelope para motion_plan.creative_direction e "
    "creative_brief_sha256 para motion_plan.creative_brief_sha256. Kit confirmado manda em bg/ink/accent e "
)
_LEGACY_PALETTE = "fontes; palette.roles.scrim é contrato de leitura (preto@~78%), não a primary do kit. "
_DIRECTION_RULES = (
    "Identity ACTIVE é escolhida pela instrução (calm vs promo/dinâmico); ambígua usa o default do kit. "
    "Use motion_dials: enter/exit de texto no tempo enter_ms, stagger no passo declarado, settle sem bounce "
    "contínuo. Chrome do envelope: none sem moldura; soft-rule usa rule_color do kit. Fundos só em "
    "design.layers. Abertura verdadeira pela headline_formula capturada e curta (até 8 palavras); "
    "pacing do envelope orienta duração média das telas, sem esticar fala. "
)
_LEGACY_TYPE = (
    "Overlay de texto sobre vídeo/foto: glifos #FFFFFF (RGB≥240), pai exclusivo com background "
    "palette.roles.scrim (ou rgba(0,0,0,.75–.8)) sobre imagens. No Reel v4 com motion_reference, "
    "use pai transparente sobre layer graphic retangular opaca e uniforme com contraste branco >=4.5:1 "
    "que cubra a palavra inteira. Preserve o foco entre planos conforme motion_reference.mechanism. "
    "Nunca ink/primary como scrim nem bg/creme como cor do "
    "texto. "
)
_DELIVERY_RULES = (
    "Copy entre 12–78% da altura; padding do scrim ≤16px. "
    "kit-kinetic-only não permite subtitle burn. Música segue music_mood, com os gates de orçamento existentes. "
    "Stock gated não autoriza buscar ou inventar material. M02 só com person_mask pronto. "
    "Review compara execução ao envelope; drift falha."
)

RULES = _BRIEF_RULES + _LEGACY_PALETTE + _DIRECTION_RULES + _LEGACY_TYPE + _DELIVERY_RULES


def choose_reference(instruction: str, *, promo: bool = False) -> dict[str, Any]:
    """Rank the brief against the gallery authors' intended uses, with stable ties."""
    import math
    import re
    import unicodedata
    from collections import Counter

    def words(value: str) -> set[str]:
        normalized = unicodedata.normalize("NFKD", value.casefold()).encode("ascii", "ignore").decode()
        return {w for w in re.findall(r"[a-z0-9]+", normalized) if len(w) > 2 and w not in
                {"para", "com", "uma", "que", "dos", "das", "por", "video", "reel", "story", "como"}}

    profiles = json.loads((REFERENCE_ROOT / "profiles.json").read_text())
    directions = json.loads((REFERENCE_ROOT / "directions.json").read_text())
    terms = words(instruction)
    documents = {slug: words(slug + " " + use) for slug, use in directions.items()}
    counts = Counter(term for document in documents.values() for term in document)
    fallback = "showreel" if promo else "barco-e-montanha"
    scores = {slug: sum(math.log(len(documents) / counts[t]) for t in sorted(terms & document))
              for slug, document in documents.items()}
    for slug in documents:
        if slug.replace("-", " ") in instruction.casefold().replace("-", " "):
            return profiles[slug]
    best = max(scores, key=lambda slug: (scores[slug], slug == fallback))
    return profiles[best if scores[best] >= 2.5 else fallback]


def reference_media(reference: dict[str, Any], *, video: bool = False) -> bytes:
    slug = reference["slug"]
    if slug not in json.loads((REFERENCE_ROOT / "profiles.json").read_text()):
        raise AuthError("MOTION_MOVEMENT_REFERENCE_CHANGED", 409)
    extension, field = ("mp4", "preview_sha256") if video else ("jpg", "filmstrip_sha256")
    data = (REFERENCE_ROOT / f"{slug}.{extension}").read_bytes()
    if hashlib.sha256(data).hexdigest() != reference[field]:
        raise AuthError("MOTION_MOVEMENT_REFERENCE_CHANGED", 409)
    return data


def resolve_identity(instruction: str) -> str:
    """Pick an ACTIVE kit identity from the customer message; ambiguous → DEFAULT."""
    import re
    import unicodedata

    text = "".join(c for c in unicodedata.normalize("NFKD", instruction.lower()) if not unicodedata.combining(c))
    if re.search(
        r"\b(dinamico|dinamica|cortes?|animado|animada|intenso|intensa|promo|promocao|lista|"
        r"rapido|rapida|energia|scroll|informacao|informacoes|bastante\s+texto)\b",
        text,
    ):
        return PROMO if REGISTRY["identities"].get(PROMO, {}).get("status") == "ACTIVE" else DEFAULT
    if re.search(r"\b(pausa|aconchegante|calmo|calma|suave|tranquilo|tranquila|relaxante)\b", text):
        return DEFAULT
    return DEFAULT


def digest(value: object) -> str:
    return hashlib.sha256(
        json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()
    ).hexdigest()


def resolve_brief(
    kit: dict[str, Any],
    run_id: str,
    resolved_at: str,
    identity_id: str = DEFAULT,
    *,
    instruction: str | None = None,
) -> dict[str, Any]:
    """Invalid creative selection falls back within the same kit, never to another brand."""
    if instruction is not None and identity_id == DEFAULT:
        identity_id = resolve_identity(instruction)
    identity = REGISTRY["identities"].get(identity_id, {})
    fallback = identity.get("status") != "ACTIVE"
    if fallback:
        identity_id, identity = DEFAULT, REGISTRY["identities"][DEFAULT]
    if (kit["kit_id"], kit["kit_version"]) != (identity["kit_id"], identity["kit_version"]):
        raise AuthError("MOTION_CREATIVE_BRIEF_KIT_UNSUPPORTED", 409)
    # Resolve the requested energy independently from the music mood. Freeze the
    # result in the brief, without mutating the shared identity registry.
    if identity_id == PROMO and instruction:
        import re
        import unicodedata

        normalized = "".join(
            c for c in unicodedata.normalize("NFKD", instruction.lower()) if not unicodedata.combining(c)
        )
        high = bool(re.search(r"\b(rapido|rapida|intenso|intensa|bem animad[oa]|energia de promocao)\b", normalized))
        identity = {
            **identity,
            "motion_intensity": "high" if high else "med",
            "pacing": "rapid-fire" if high else "balanced",
        }
    overrides = kit["overrides"]
    colors = overrides["palette"]
    chrome = dict(identity.get("chrome") or {"mode": "none", "rule_color": None, "corner": 0})
    if chrome.get("rule_color") == "accent":
        chrome["rule_color"] = colors["accent"]
    elif chrome.get("rule_color") == "primary":
        chrome["rule_color"] = colors["primary"]
    chrome["safe_margins_9_16"] = {"top": 264, "bottom": 360, "side": 96}
    envelope = CreativeEnvelope.model_validate(
        dict(
            identity_id=identity_id,
            chrome=chrome,
            motion_dials=DIALS[identity["motion_intensity"]],
            broll_policy="kit-first",
            stock_complement="gated",
            **{
                key: identity[key]
                for key in (
                    "motion_intensity",
                    "headline_formula",
                    "pacing",
                    "hook_archetype",
                    "subtitle_pack",
                    "music_mood",
                )
            },
        )
    ).model_dump(mode="json")
    return {
        "version": VERSION,
        "run_id": run_id,
        "resolved_at": resolved_at,
        "registry_sha256": digest(REGISTRY),
        "kit_id": kit["kit_id"],
        "kit_version": kit["kit_version"],
        "kit_revision": kit["version"],
        "palette": {
            "roles": {
                "bg": colors["background"],
                "ink": colors["primary"],
                "accent": colors["accent"],
                "scrim": READABLE_TEXT_SCRIM,
            },
            "source": "kit.overrides.palette; scrim=readable-black@~78% (not kit primary)",
        },
        "typography": {
            "display": overrides["heading_font"],
            "body": overrides["body_font"],
            "label": overrides["body_font"],
            "min_readable_px": 28,
            "source": "kit.overrides.fonts",
        },
        "envelope": envelope,
        "warning": "MOTION_CREATIVE_IDENTITY_FALLBACK" if fallback else None,
        "rationale": (
            f"Identity {identity_id} do kit confirmado; intensidade {identity['motion_intensity']}; "
            "sem geração de identidade."
        ),
    }


def capture_brief(
    snapshot: dict[str, Any],
    run_id: str,
    resolved_at: str,
    previous: dict[str, Any] | None = None,
    *,
    previous_archetype: str | None = None,
) -> dict[str, Any]:
    if previous is not None:
        validate_brief(previous)
        return {
            key: deepcopy(previous[key])
            for key in (
                "creative_brief",
                "creative_brief_sha256",
                "creative_gallery_contract",
                "design_system_contract",
                "editorial_process_contract",
                "direction_loop_contract",
                "visual_progression_contract",
                "stock_complement_contract",
                "editorial_sound_contract",
                "plan_repair_contract",
                "correction_contract",
                "veredito_contract",
                "learning_contract",
                "stage_chain_contract",
                "subtitle_contract",
                "preflight_contract",
                "process_hierarchy_contract",
                "code_motion_contract",
                "sound_phase_contract",
                "qc_graded_contract",
                "inspection_contract",
                "person_mask_contract",
            )
            if key in previous
        }
    if snapshot["request"]["source_asset_id"] is None:
        return {}
    from app.services.motion_archetypes import ARCHETYPES, SPINE, resolve_archetype
    from app.services.motion_code_motion import CODE_MOTION_CONTRACT
    from app.services.motion_corrections import CORRECTION_POLICY
    from app.services.motion_design_review import DESIGN_SYSTEM_CONTRACT
    from app.services.motion_direction_loop import DIRECTION_LOOP_CONTRACT
    from app.services.motion_editorial import EDITORIAL_CONTRACT
    from app.services.motion_editorial_sound import SOUND_CONTRACT
    from app.services.motion_inspection import INSPECTION_CONTRACT
    from app.services.motion_learning import LEARNING_CONTRACT
    from app.services.motion_person_mask import PERSON_MASK_CONTRACT
    from app.services.motion_plan_repair import PLAN_REPAIR_CONTRACT
    from app.services.motion_preflight import PREFLIGHT_CONTRACT
    from app.services.motion_process_hierarchy import PROCESS_HIERARCHY_CONTRACT
    from app.services.motion_progression import CONTRACT as PROGRESSION_CONTRACT
    from app.services.motion_progression import PHRASE_CONTRACT
    from app.services.motion_qc_graded import QC_GRADED_CONTRACT
    from app.services.motion_sound_phases import SOUND_PHASE_CONTRACT
    from app.services.motion_stages import STAGE_CONTRACT
    from app.services.motion_stock import STOCK_CONTRACT
    from app.services.motion_subtitles import SUBTITLE_CONTRACT
    from app.services.motion_veredito import VEREDITO_CONTRACT
    from app.services.motion_video_reel import EDITORIAL_TYPE_RULES

    instruction = snapshot["request"].get("instruction", "")
    brief = resolve_brief(snapshot["kit"], run_id, resolved_at, instruction=instruction)
    brief["envelope"].update(
        resolve_archetype(instruction, previous_archetype, promo=brief["envelope"]["identity_id"] == PROMO)
    )
    brief["motion_reference"] = choose_reference(instruction, promo=brief["envelope"]["identity_id"] == PROMO)
    brief["retention_spine"] = deepcopy(SPINE)
    brief["registry_sha256"] = digest({"gallery": REGISTRY, "archetypes": ARCHETYPES, "spine": SPINE})
    editorial = snapshot.get("video_reel_contract", {}).get("version") == "motion-video-reel-v5"
    gallery_rules = RULES
    design = deepcopy(DESIGN_SYSTEM_CONTRACT)
    if editorial:
        brief["palette"]["roles"]["scrim"] = brief["palette"]["roles"]["ink"] + "FF"
        brief["palette"]["source"] = "kit.overrides.palette; scrim opcional derivado da tinta do kit"
        gallery_rules = _BRIEF_RULES + "fontes. " + _DIRECTION_RULES + EDITORIAL_TYPE_RULES + " " + _DELIVERY_RULES
        design["rules"] += (
            " Em typography, observe as frases no início, repouso e saída. Confira o contraste sobre a mídia, "
            "a hierarquia entre título e apoio e a relação com o kit. Sinalize placas repetidas por palavra "
            "quando disputarem atenção com a imagem. Localize o problema no quadro."
        )
    return {
        "design_system_contract": design,
        "editorial_process_contract": deepcopy(EDITORIAL_CONTRACT),
        "direction_loop_contract": deepcopy(DIRECTION_LOOP_CONTRACT),
        "visual_progression_contract": deepcopy(PHRASE_CONTRACT if editorial else PROGRESSION_CONTRACT),
        "stock_complement_contract": deepcopy(STOCK_CONTRACT),
        "editorial_sound_contract": deepcopy(SOUND_CONTRACT),
        "plan_repair_contract": deepcopy(PLAN_REPAIR_CONTRACT),
        "correction_contract": deepcopy(CORRECTION_POLICY),
        "veredito_contract": deepcopy(VEREDITO_CONTRACT),
        "learning_contract": deepcopy(LEARNING_CONTRACT),
        "stage_chain_contract": deepcopy(STAGE_CONTRACT),
        "subtitle_contract": deepcopy(SUBTITLE_CONTRACT),
        "preflight_contract": deepcopy(PREFLIGHT_CONTRACT),
        "process_hierarchy_contract": deepcopy(PROCESS_HIERARCHY_CONTRACT),
        "code_motion_contract": {**deepcopy(CODE_MOTION_CONTRACT), "gesture_review": "scene-gesture-v1"},
        "sound_phase_contract": deepcopy(SOUND_PHASE_CONTRACT),
        "qc_graded_contract": deepcopy(QC_GRADED_CONTRACT),
        "inspection_contract": deepcopy(INSPECTION_CONTRACT),
        "person_mask_contract": deepcopy(PERSON_MASK_CONTRACT),
        "creative_brief": brief,
        "creative_brief_sha256": digest(brief),
        "creative_gallery_contract": {"version": VERSION, "rules": gallery_rules},
    }


def validate_brief(context: dict[str, Any]) -> dict[str, Any] | None:
    brief = context.get("creative_brief")
    contract = context.get("creative_gallery_contract")
    if brief is None and contract is None and "creative_brief_sha256" not in context:
        return None  # Historical snapshots retain their original semantics.
    try:
        if not isinstance(brief, dict):
            raise ValueError
        FrozenCreativeBrief.model_validate(brief)
        GalleryContract.model_validate(contract)
        if digest(brief) != context["creative_brief_sha256"]:
            raise ValueError
    except (KeyError, TypeError, ValueError):
        raise AuthError("MOTION_CREATIVE_BRIEF_INVALID", 409) from None
    return brief


def validate_gallery_plan(artifact: HTMLMotionComposition | MotionConstructionPlan, context: dict[str, Any]) -> None:
    brief = validate_brief(context)
    if brief is None:
        return
    # One ACTIVE identity per piece (Maestros fase 2.5); envelope must carry it.
    if not (brief.get("envelope") or {}).get("identity_id"):
        raise AuthError("MOTION_CREATIVE_IDENTITY_REQUIRED", 409)
    plan = artifact.motion_plan
    if (
        plan is None
        or plan.creative_direction is None
        or plan.creative_brief_sha256 != context["creative_brief_sha256"]
        or plan.creative_direction.model_dump(mode="json") != brief["envelope"]
    ):
        raise AuthError("MOTION_CREATIVE_BRIEF_DRIFT", 409)
    envelope = brief["envelope"]
    enter_ms = envelope["motion_dials"]["enter_ms"]
    # Frozen v1 table: tolerance around the captured dial, bounded by its intensity band.
    band_min, band_max = {"low": (280, 360), "med": (200, 280), "high": (140, 200)}[envelope["motion_intensity"]]
    tolerance = (band_max - band_min) / 2
    enter_min, enter_max = max(band_min, enter_ms - tolerance), min(band_max, enter_ms + tolerance)
    colors = {value[:7].lower() for value in brief["palette"]["roles"].values()}
    for scene in plan.scenes:
        if scene.video_layout and scene.video_layout.design:
            if any(layer.color[:7].lower() not in colors for layer in scene.video_layout.design.layers):
                raise AuthError("MOTION_CREATIVE_BRIEF_DRIFT", 409)
        for element in scene.elements:
            if element.role == "text":
                for beat in element.beats:
                    if beat.phase in {"enter", "exit"} and not (enter_min <= beat.end_ms - beat.start_ms <= enter_max):
                        raise AuthError("MOTION_CREATIVE_BRIEF_DRIFT", 409)


def guarded_gallery_scene_init(artifact: HTMLMotionComposition, context: dict[str, Any], original: str) -> str:
    brief = validate_brief(context)
    if brief is None:
        return original
    validate_gallery_plan(artifact, context)
    try:
        source = RUNTIME.read_bytes()
        if hashlib.sha256(source).hexdigest() != RUNTIME_SHA256:
            raise ValueError
    except (OSError, ValueError):
        raise AuthError("MOTION_CREATIVE_RUNTIME_CHANGED", 409) from None
    assert artifact.motion_plan is not None
    payload = json.dumps([brief, artifact.motion_plan.model_dump(mode="json")], ensure_ascii=True)
    return original + "\n;(" + source.decode() + ")(..." + payload + ");"


async def persist_brief(
    session: AsyncSession, run: UUID, snapshot: dict[str, Any], seal: Callable[[object], str]
) -> None:
    """Use the caller's snapshot/audit/outbox transaction; no independent commit."""
    brief = validate_brief(snapshot)
    if brief is None:
        return
    if brief["run_id"] != str(run):
        raise AuthError("MOTION_CREATIVE_BRIEF_INVALID", 409)
    await session.execute(
        text("""INSERT INTO creation_lab_trace(id,run_id,stage,slot,payload_ciphertext)
          VALUES(:id,:run,'creative_brief','evidence',:payload)"""),
        {
            "id": uuid5(run, "creative_brief"),
            "run": run,
            "payload": seal({"value": brief, "sha256": snapshot["creative_brief_sha256"]}),
        },
    )
