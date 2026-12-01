"""Representative full scene frames, never evidence of temporal or audio quality."""

from typing import Any, NotRequired, TypedDict

from app.schemas.motion_production import HTMLMotionComposition, MotionConstructionPlan
from app.services.auth import AuthError
from app.services.motion_temporal import POLICY_V2, POLICY_V3, POLICY_V4, POLICY_V5, events, sample_times


class StoryboardMoment(TypedDict):
    scene_id: str
    message: str
    requested_ms: int
    frame_index: int
    event_id: NotRequired[str]
    kind: NotRequired[str]
    composition_card: NotRequired[bool]
    composition_scene: NotRequired[str]


def storyboard_upload_name(moment: StoryboardMoment) -> str:
    """Temporal/global samples need per-frame identities; retain legacy scene cards."""
    return f"{moment['scene_id']}:{moment['frame_index']}" if "kind" in moment else moment["scene_id"]


def storyboard_moments(
    composition: HTMLMotionComposition | MotionConstructionPlan, context: dict[str, Any] | None = None
) -> tuple[StoryboardMoment, ...]:
    plan = composition.motion_plan
    if plan is None or composition.scene_direction is None:
        raise AuthError("MOTION_STORYBOARD_PLAN_REQUIRED", 409)
    result: list[StoryboardMoment] = []
    indexes: set[int] = set()
    for scene in plan.scenes:
        ms = scene.keyframe_ms
        if ms is None or not scene.start_ms <= ms < scene.end_ms:
            raise AuthError("MOTION_STORYBOARD_MOMENT_REQUIRED", 409)
        index = ms * 30 // 1000
        if (indexes and index <= max(indexes)) or not scene.start_ms * 30 <= index * 1000 < scene.end_ms * 30:
            raise AuthError("MOTION_STORYBOARD_MOMENT_INVALID", 409)
        indexes.add(index)
        result.append({"scene_id": scene.id, "message": scene.message, "requested_ms": ms, "frame_index": index})
    cards = bool(((context or {}).get("creative_brief") or {}).get("motion_reference"))
    if cards:
        for moment in result:
            moment["composition_card"] = True
    policy = ((context or {}).get("creative_contract") or {}).get("temporal_review")
    if policy not in (POLICY_V2, POLICY_V3, POLICY_V4, POLICY_V5) or not isinstance(composition, HTMLMotionComposition):
        return tuple(result)
    selected, _ = events(composition, policy)
    by_index: dict[int, StoryboardMoment] = {}
    messages = {scene.id: scene.message for scene in plan.scenes}
    for event in selected:
        for index in event.indices:
            if (index * 1000 + 29) // 30 >= plan.duration_ms:
                continue
            by_index.setdefault(
                index,
                {
                    "scene_id": event.scene_id,
                    "message": messages[event.scene_id],
                    "requested_ms": (index * 1000 + 29) // 30,
                    "frame_index": index,
                    "event_id": event.id,
                    "kind": event.kind,
                },
            )
    if insert := (context or {}).get("approved_visual_insert"):
        end = insert["end_frame"]
        # After complete editorial events, reserve the return cut before optional samples.
        for index in (end - 1, end, end - insert["return_blend_frames"], end + 1, insert["start_frame"]):
            ms = (index * 1000 + 29) // 30
            if ms >= plan.duration_ms or len(by_index) >= policy["max_frames"]:
                continue
            scene = next(s for s in plan.scenes if s.start_ms <= ms < s.end_ms)
            by_index.setdefault(
                index,
                {
                    "scene_id": scene.id,
                    "message": scene.message,
                    "requested_ms": ms,
                    "frame_index": index,
                    "kind": "approved_insert",
                },
            )
    if measurement := (context or {}).get("measured_cta"):
        first = measurement["first_frame"]
        last = first + len(measurement["frame_hashes"]) - 1
        for index in (first, last, (first + last) // 2):
            ms = (index * 1000 + 29) // 30
            if len(by_index) >= policy["max_frames"] or ms >= plan.duration_ms:
                continue
            scene = next(s for s in plan.scenes if s.start_ms <= ms < s.end_ms)
            by_index.setdefault(
                index,
                {
                    "scene_id": scene.id,
                    "message": scene.message,
                    "frame_index": index,
                    "requested_ms": ms,
                    "kind": "reading_window",
                },
            )
    if (context or {}).get("code_motion_contract", {}).get("gesture_review") == "scene-gesture-v1":
        from app.services.motion_gesture_review import gesture_indices

        for indices in gesture_indices(composition):
            if len(set(by_index).union(indices)) > policy["max_frames"]:
                continue
            for index in indices:
                ms = (index * 1000 + 29) // 30
                scene = next(s for s in plan.scenes if s.start_ms <= ms < s.end_ms)
                by_index.setdefault(
                    index,
                    {
                        "scene_id": scene.id,
                        "message": scene.message,
                        "requested_ms": ms,
                        "frame_index": index,
                        "kind": "gesture",
                    },
                )
    if cards:
        # Preserve complete event sequences for the Gauntlet before filling optional samples.
        for moment in result:
            if len(by_index) < policy["max_frames"]:
                by_index.setdefault(moment["frame_index"], moment)
    if policy in (POLICY_V3, POLICY_V4, POLICY_V5):
        for ms in sample_times(composition, context or {}):
            if len(by_index) >= policy["max_frames"]:
                break
            index = ms * 30 // 1000
            scene = next((s for s in plan.scenes if s.start_ms <= ms < s.end_ms), plan.scenes[-1])
            by_index.setdefault(
                index,
                {
                    "scene_id": scene.id,
                    "message": scene.message,
                    "requested_ms": ms,
                    "frame_index": index,
                    "kind": "global",
                },
            )
    for moment in result:
        if len(by_index) >= policy["max_frames"]:
            break
        by_index.setdefault(moment["frame_index"], moment)
    ordered = tuple(by_index[index] for index in sorted(by_index))
    ordered = ordered[: int(policy["max_frames"])]
    if cards:
        for scene in plan.scenes:
            samples = [m for m in ordered if scene.start_ms <= round(m["frame_index"] * 1000 / 30) < scene.end_ms]
            for m in samples:
                m["composition_scene"] = scene.id
            if samples:
                closest = min(samples, key=lambda m: abs(m["requested_ms"] - scene.keyframe_ms))
                closest["composition_card"] = True
    return ordered
