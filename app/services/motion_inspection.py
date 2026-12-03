"""B4 bounded adaptive sampling plus D4 text rules on explicit editorial intervals."""

import hashlib
import json
import re
import unicodedata
from pathlib import Path
from typing import Any

from app.schemas.motion_production import HTMLMotionComposition, MotionConstructionPlan, MotionReview
from app.services.auth import AuthError

QCR_SOURCE = Path(__file__).resolve().parents[1] / "assets/motion_video/qcr-v1.js"
QCR_SHA256 = "327ba6441b776ba7f6549692bfb1427db04c19f9f75c3f69af31f9635ae42e8f"

INSPECTION_CONTRACT = {
    "runtime_sha256": QCR_SHA256,
    "version": "motion-inspection-v1",
    "max_frames": 64,
    "rules": "Amostras incluem três terços e bordas; correções densificam até duas janelas sem exceder 64. "
    "Scene-record concept.text inclui element_id real, string exata e hold_s. QCR verifica "
    "complement com ASR e EDL, teto de leitura simultânea, headline e hold numérico. "
    "Toda issue major tem at_ms e hash de frame real. Falha de código corrige trecho com "
    "plano intacto; direção vai ao replano. Não usar score como aceite humano.",
}


def inspection_times(
    artifact: HTMLMotionComposition, context: dict[str, Any], base: tuple[int, ...]
) -> tuple[int, ...]:
    if context.get("inspection_contract") is None:
        return base
    if context["inspection_contract"].get("version") != "motion-inspection-v1":
        raise AuthError("MOTION_INSPECTION_CONTRACT_INVALID", 409)
    plan = artifact.motion_plan
    if plan is None:
        raise AuthError("MOTION_INSPECTION_PLAN_REQUIRED", 409)
    last = max(0, (plan.duration_ms * 30 - 1) // 1000)

    def snap(t: int) -> int:
        return (max(0, min(last, t * 30 // 1000)) * 1000 + 29) // 30

    mandatory = [snap(0), snap(plan.duration_ms // 2), snap(plan.duration_ms - 1)]
    for scene in plan.scenes:
        mandatory.extend([snap(scene.start_ms), snap(max(0, scene.start_ms - 34)), snap(scene.end_ms - 1)])
    adaptive: list[int] = []
    for center in context.get("inspection_windows", [])[:2]:
        adaptive.extend(snap(center + offset) for offset in (-200, -100, -34, 0, 34, 100, 200))
    if context.get("code_motion_contract", {}).get("gesture_review") == "scene-gesture-v1":
        from app.services.motion_gesture_review import gesture_indices
        from app.services.motion_temporal import events, temporal_enabled

        if temporal_enabled(context):
            policy = context["creative_contract"]["temporal_review"]
            selected, _ = events(artifact, policy)
            limit = min(64, policy["max_frames"])
            required = {(i * 1000 + 29) // 30 for event in selected for i in event.indices}
            for indices in gesture_indices(artifact):
                group = {(i * 1000 + 29) // 30 for i in indices}
                if len(required | group) <= limit:
                    required.update(group)
            chosen = list(dict.fromkeys([*sorted(required), *mandatory, *adaptive, *base]))[:limit]
            return tuple(sorted(chosen))
    chosen = list(dict.fromkeys([*mandatory, *adaptive, *base]))[:64]
    return tuple(sorted(chosen))


def correction_windows(review: MotionReview) -> list[int]:
    return list(dict.fromkeys(i.at_ms for i in review.issues if i.severity != "minor"))[:2]


def words(text: str) -> list[str]:
    normalized = "".join(c for c in unicodedata.normalize("NFKD", text.lower()) if not unicodedata.combining(c))
    return re.findall(r"\w+", normalized)


def verify_qcr(artifact: HTMLMotionComposition | MotionConstructionPlan, context: dict[str, Any]) -> None:
    if context.get("inspection_contract") is None:
        return
    plan = artifact.motion_plan
    if plan is None:
        raise AuthError("MOTION_QCR_PLAN_REQUIRED", 409)
    cues = (context.get("transcript") or {}).get("cues", [])
    pack = context["creative_brief"]["envelope"]["subtitle_pack"]
    headline = None
    for scene in plan.scenes:
        record = scene.scene_record
        if record is None or scene.video_layout is None or scene.video_layout.edit is None:
            raise AuthError("MOTION_QCR_TEXT_BINDING_REQUIRED", 409)
        elements = {e.id: e for e in scene.elements}
        text_windows = []
        captions: list[tuple[int, int]] = []
        for label in record.concept.text:
            e = elements.get(label.element_id or "")
            if e is None or e.role != "text":
                raise AuthError("MOTION_QCR_TEXT_BINDING_REQUIRED", 409)
            start, end = min(b.start_ms for b in e.beats), max(b.end_ms for b in e.beats)
            tokens = words(label.string)
            text_windows.append((start, end, len(tokens)))
            source_start = start - scene.start_ms + scene.video_layout.edit.source_in_ms
            source_end = end - scene.start_ms + scene.video_layout.edit.source_in_ms
            spoken = words(
                " ".join(c["text"] for c in cues if c["start_ms"] < source_end and c["end_ms"] > source_start)
            )
            shared = len(set(tokens) & set(spoken))
            consecutive = any(
                tokens[i : i + 4] == spoken[j : j + 4] for i in range(len(tokens) - 3) for j in range(len(spoken) - 3)
            )
            if shared > 3 or consecutive:
                exact = bool(tokens) and any(
                    tokens == spoken[j : j + len(tokens)] for j in range(len(spoken) - len(tokens) + 1)
                )
                if pack != "kit-kinetic-only" or not exact or any(a < end and start < b for a, b in captions):
                    raise AuthError("MOTION_QCR_COMPLEMENT", 409)
                captions.append((start, end))
            if re.search(r"\d", label.string) and label.hold_s < 0.3:
                raise AuthError("MOTION_QCR_NUMBER_HOLD", 409)
            actual_hold = max((b.end_ms - b.start_ms for b in e.beats if b.phase == "hold"), default=0)
            if actual_hold < label.hold_s * 1000:
                raise AuthError("MOTION_QCR_READING_HOLD", 409)
        if headline is None and text_windows:
            headline = min(text_windows, key=lambda window: window[0])
        for t in {time for a, b, _ in text_windows for time in (a, b)}:
            if sum(count for a, b, count in text_windows if a <= t < b) > 15:
                raise AuthError("MOTION_QCR_WORD_BUDGET", 409)

    if headline is None or headline[0] >= 2000 or not 1 <= headline[2] <= 8:
        raise AuthError("MOTION_QCR_HEADLINE", 409)


def qcr_scene_init(artifact: HTMLMotionComposition, context: dict[str, Any], original: str) -> str:
    if context.get("inspection_contract") is None:
        return original
    verify_qcr(artifact, context)
    try:
        source = QCR_SOURCE.read_bytes()
        if hashlib.sha256(source).hexdigest() != context["inspection_contract"]["runtime_sha256"]:
            raise ValueError
    except (OSError, KeyError, ValueError):
        raise AuthError("MOTION_QCR_RUNTIME_CHANGED", 409) from None
    assert artifact.motion_plan is not None
    rows = []
    for scene in artifact.motion_plan.scenes:
        assert scene.scene_record is not None
        for label in scene.scene_record.concept.text:
            element = next(e for e in scene.elements if e.id == label.element_id)
            rows.append(
                {
                    "id": element.id,
                    "text": label.string,
                    "holds": [[b.start_ms, b.end_ms] for b in element.beats if b.phase == "hold"],
                }
            )
    payload = {"text": rows, "margins": context["creative_brief"]["envelope"]["chrome"]["safe_margins_9_16"]}
    return original + "\n;(" + source.decode() + ")(" + json.dumps(payload) + ");"
