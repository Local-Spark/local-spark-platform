"""B2 meaningful composition changes and executed stagger, retaining existing video guards."""

import hashlib
import json
import re
from pathlib import Path
from typing import Any

from app.schemas.motion_production import HTMLMotionComposition, MotionConstructionPlan
from app.services.auth import AuthError

# movement-v3 freezes window.MotionV1 (non-writable). Café scene_init often does
# `const MotionV1 = window.MotionV1`, which shadows the instrumented closure API and
# makes PROGRESSION_NOT_EXECUTED fire even when stagger ran. Strip that alias only.
_SHADOW_MOTIONV1 = re.compile(r"(?:const|let|var)\s+MotionV1\s*=\s*window\.MotionV1\s*;?")

SOURCE = Path(__file__).resolve().parents[1] / "assets/motion_video/progression-v1.js"
SHA256 = "861569bed5d6e7e478e905eee059bfe7c2494f5540d9bfa4ea7845279d7bc07a"
CONTRACT = {
    "version": "motion-progression-v3",
    "sha256": SHA256,
    "rules": "Mude composição entre abertura, miolo e fechamento: viewport/crop/asset dominante. "
    "Cada cena descreve em concept.gain o foco e por que ele importa. Escolha attention_driver livremente: "
    "source_action descreve ação visível no intervalo da fonte; cut identifica o corte; reframe usa "
    "mudança de crop no corte ou dentro da cena; graphic usa o arco do elemento. "
    "Na revisão confronte o ganho com os quadros e tempos "
    "da cena e da fonte. Ação não observável nas amostras é incerta. Para animação gráfica, use o arco "
    "como enter→(transform opcional)→hold com mudança de estado no enter/transform. "
    "Frases com mais de uma palavra: divida em text_element_ids de palavras, cada qual "
    "com seu scrim exclusivo. Execute MotionV1.timeline(MotionV1.stagger(tracks, "
    "creative_brief.envelope.motion_dials.stagger_step_ms)); preferir o MotionV1 do "
    "closure de progressão (não rebindar só por hábito). Seek deve chamar "
    "timeline.seek(ms). Não basta chamar stagger sem usá-lo.",
}


PHRASE_CONTRACT = {
    **CONTRACT,
    "sha256": "e8cd1df7d06f4457cd26e396df69c9ecff8705bfe8279d72e35b19309f260bb9",
    "rules": CONTRACT["rules"].replace(
        "Frases com mais de uma palavra: divida em text_element_ids de palavras, cada qual com seu scrim exclusivo.",
        "Uma frase pode ocupar um único elemento e quebrar linha. Com vários elementos de texto, "
        "o stagger organiza as entradas previstas na direção.",
    ),
}


def editorial_images(scene: Any) -> frozenset[str]:
    return frozenset(
        e.asset_id for e in scene.elements if e.role == "image" and e.asset_id and e.asset_id != "assets/logo.png"
    )


def _screen_transition(scene: Any, *, outgoing: bool) -> dict[str, tuple[float, float]]:
    from app.services.motion_video_capabilities import state

    layout = scene.video_layout
    result = {}
    if layout.design is None:
        return result
    elements = {element.id: element for element in scene.elements}
    for layer in layout.design.layers:
        if layer.z_index <= 10 or layer.shape != "rectangle" or layer.box.model_dump() != {
            "x": 0, "y": 0, "width": 1, "height": 1
        }:
            continue
        element = elements[layer.element_id]
        beat = element.beats[-1 if outgoing else 0]
        a, b = state(beat.start_state), state(beat.end_state)
        if any(point["x"] or point["y"] or point.get("scale", 1) != 1 for point in (a, b)):
            continue
        if beat.end_ms - beat.start_ms >= 100:
            result[layer.color] = a["opacity"], b["opacity"]
    return result


def screen_handoff(before: Any, after: Any) -> bool:
    # The source can stay continuous beneath an editorial surface crossing the cut.
    preceding = _screen_transition(before, outgoing=True)
    following = _screen_transition(after, outgoing=False)
    for color in preceding.keys() & following.keys():
        start, left_edge = preceding[color]
        right_edge, end = following[color]
        if min(left_edge, right_edge) >= 0.95 and min(start, end) <= 0.05:
            return True
    return False


def signature(scene: Any) -> tuple[Any, ...]:
    layout = scene.video_layout
    if layout is None or layout.edit is None:
        raise AuthError("MOTION_VIDEO_PROGRESSION_REQUIRED", 409)
    crop = layout.edit.crop_from
    viewport = layout.design.viewport if layout.design else None
    return (
        layout.mode,
        tuple(getattr(viewport, k) for k in ("x", "y", "width", "height")) if viewport else (0, 0, 1, 1),
        (crop.scale, crop.x, crop.y),
        editorial_images(scene),
    )


def differs(a: tuple[Any, ...], b: tuple[Any, ...]) -> bool:
    return bool(
        a[0] != b[0]
        or a[3] != b[3]
        or any(abs(x - y) >= 0.08 for x, y in zip(a[1], b[1], strict=True))
        or any(abs(x - y) >= threshold for x, y, threshold in zip(a[2], b[2], (0.06, 0.04, 0.04), strict=True))
    )


def attention_gap(scene: Any, version: str, previous: Any = None) -> str | None:
    record = scene.scene_record
    driver = record.concept.attention_driver if record and version == "motion-progression-v3" else None
    if driver in {"source_action", "cut", "reframe"}:
        edit = scene.video_layout.edit if scene.video_layout else None
        if (
            not edit
            or not any(e.role == "video" for e in scene.elements)
            or edit.source_in_ms >= edit.source_out_ms
            or (record.source.in_ms, record.source.out_ms) != (edit.source_in_ms, edit.source_out_ms)
        ):
            return "intervalo da fonte ausente ou divergente da EDL"
        if driver == "reframe" and edit.crop_from == edit.crop_to:
            prior = previous.video_layout.edit if previous and previous.video_layout else None
            if not prior or not any(
                abs(getattr(prior.crop_to, key) - getattr(edit.crop_from, key)) + 1e-9 >= 0.04
                for key in ("scale", "x", "y")
            ):
                return "reenquadramento declarado com crop imóvel"
        if driver == "cut" and (record.concept.entry != "cut" or edit.transition != "cut"):
            return "corte declarado sem entrada por corte"
        return None
    for element in scene.elements:
        phases = {beat.phase for beat in element.beats}
        if (
            element.role != "text"
            and {"enter", "hold"} <= phases
            and any(
                beat.phase in {"enter", "transform"} and beat.start_state != beat.end_state for beat in element.beats
            )
        ):
            return None
    return "sem arco gráfico nem outra escolha editorial sustentada"


def validate_progression(artifact: HTMLMotionComposition | MotionConstructionPlan, context: dict[str, Any]) -> None:
    contract = context.get("visual_progression_contract")
    if contract is None:
        return
    if contract.get("version") not in {"motion-progression-v1", "motion-progression-v2", "motion-progression-v3"}:
        raise AuthError("MOTION_VIDEO_PROGRESSION_CONTRACT_INVALID", 409)
    # v2 adds prep/acento/repouso + stagger multi-palavra; v1 snapshots keep prior semantics.
    strict_arc = contract.get("version") != "motion-progression-v1"
    plan = artifact.motion_plan
    if plan is None:
        raise AuthError("MOTION_VIDEO_PROGRESSION_REQUIRED", 409)
    thirds = [next(s for s in plan.scenes if s.start_ms <= plan.duration_ms * n / 6 < s.end_ms) for n in (1, 3, 5)]
    if not all(
        differs(signature(a), signature(b)) or (a.end_ms == b.start_ms and screen_handoff(a, b))
        for a, b in zip(thirds, thirds[1:], strict=False)
    ):
        raise AuthError("MOTION_VIDEO_PROGRESSION_REQUIRED", 409)
    for index, scene in enumerate(plan.scenes):
        record = scene.scene_record
        if (
            record is None
            or len(record.concept.states) < 2
            or len({s.id for s in record.concept.states}) != len(record.concept.states)
            or record.concept.states[0].delta_from_prev is not None
            or any(not state.delta_from_prev for state in record.concept.states[1:])
        ):
            raise AuthError("MOTION_VIDEO_STATE_PROGRESSION_REQUIRED", 409)
        if attention_gap(scene, contract["version"], plan.scenes[index - 1] if index else None):
            raise AuthError("MOTION_VIDEO_INTENTIONAL_MOTION_REQUIRED", 409)
        if strict_arc:
            for element in scene.elements:
                if element.role == "text":
                    continue
                phases = [b.phase for b in element.beats]
                if "enter" in phases and "hold" not in phases:
                    raise AuthError("MOTION_VIDEO_MOTION_ARC_REQUIRED", 409)
            layout = scene.video_layout
            record = scene.scene_record
            if layout is not None and record is not None and contract != PHRASE_CONTRACT:
                for text in record.concept.text:
                    words = [w for w in text.string.split() if w]
                    if len(words) > 1 and len(layout.text_element_ids) < 2:
                        raise AuthError("MOTION_VIDEO_STAGGER_REQUIRED", 409)


def progression_scene_init(
    artifact: HTMLMotionComposition, context: dict[str, Any], original: str, *, await_scene: bool = False
) -> str:
    wait = (
        "\nwhile (window.READY === false || typeof window.seek !== 'function') "
        "await new Promise(resolve => requestAnimationFrame(resolve));\n"
    )
    if context.get("visual_progression_contract") is None:
        return original + wait if await_scene else original
    validate_progression(artifact, context)
    try:
        phrase = context["visual_progression_contract"] == PHRASE_CONTRACT
        source = (SOURCE.with_name("progression-v2.js") if phrase else SOURCE).read_bytes()
        if hashlib.sha256(source).hexdigest() != (PHRASE_CONTRACT["sha256"] if phrase else SHA256):
            raise ValueError
    except (OSError, ValueError):
        raise AuthError("MOTION_VIDEO_PROGRESSION_RUNTIME_CHANGED", 409) from None
    assert artifact.motion_plan is not None
    payload = {
        "step_ms": context["creative_brief"]["envelope"]["motion_dials"]["stagger_step_ms"],
        "scenes": [
            {"start_ms": s.start_ms, "end_ms": s.end_ms, "ids": list(s.video_layout.text_element_ids)}
            for s in artifact.motion_plan.scenes
            if s.video_layout
        ],
    }
    body = _SHADOW_MOTIONV1.sub("", original).replace("window.MotionV1", "MotionV1")
    if await_scene:
        # The pinned progression guard supplies the instrumented MotionV1 during
        # construction and captures a synchronous seek. Bind that seek to the
        # finished scene only after its asynchronous media/font setup completes.
        return (
            "let sceneSeek, sceneMotion;\n"
            "window.seek = ms => sceneSeek.call(window, ms);\n"
            + ";("
            + source.decode()
            + ")("
            + json.dumps(payload)
            + ", api => { sceneMotion = api; });\n"
            "const progressionSeek = window.seek; window.seek = undefined;\n"
            "{ const MotionV1 = sceneMotion;\n"
            + body
            + "\n}"
            + wait
            + "sceneSeek = window.seek; window.seek = progressionSeek;\n"
        )
    return ";(" + source.decode() + ")(" + json.dumps(payload) + ", function(MotionV1){\n" + body + "\n});"
