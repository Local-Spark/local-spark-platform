"""Server-owned EDL audio and local licensed additions; never dispatch a music provider."""

from dataclasses import replace
from typing import TYPE_CHECKING, Any

from app.services.auth import AuthError
from app.services.motion_video_capabilities import validate_edl

if TYPE_CHECKING:
    from app.adapters.motion_inputs import PreparedMotionInput
    from app.schemas.motion_production import HTMLMotionComposition, MotionConstructionPlan

DUCK = {"threshold": 0.02, "ratio": 6, "attack_ms": 15, "release_ms": 250}


def edited_original(artifact: Any) -> list[dict[str, Any]]:
    if artifact.audio.mode == "silent":
        return []
    return [
        dict(
            asset_id="assets/source.mp4",
            role="original",
            offset_ms=s.start_ms,
            trim_start_ms=s.video_layout.edit.source_in_ms,
            trim_end_ms=s.video_layout.edit.source_out_ms,
            volume=1,
            fade_in_ms=0,
            fade_out_ms=0,
        )
        for s in artifact.motion_plan.scenes
    ]


def speech_mix(
    tracks: list[dict[str, Any]], context: dict[str, Any]
) -> tuple[list[dict[str, Any]], dict[str, Any] | None]:
    """Lift the bed smoothly between mapped ASR cues using the existing renderer format."""
    music = next((t for t in tracks if t["role"] == "music"), None)
    if not music or not any(t["role"] == "original" for t in tracks):
        return tracks, None
    if not (context.get("creative_brief") or {}).get("motion_reference"):
        return tracks, dict(DUCK)
    # Partial owner annotations cannot classify the rest of the recording.
    transcript = context.get("transcript") or {}
    mild_duck = {**DUCK, "ratio": 1.5, "threshold": 0.12}
    if (
        transcript.get("provenance") != "local_asr_unreviewed"
        or not transcript.get("cues")
        or sum(t["role"] == "music" for t in tracks) > 1
    ):
        return tracks, mild_duck
    start = music["offset_ms"] + music["fade_in_ms"]
    end = music["offset_ms"] + music["trim_end_ms"] - music["trim_start_ms"] - music["fade_out_ms"]
    speech = []
    for track in tracks:
        if track["role"] != "original":
            continue
        shift = track["offset_ms"] - track["trim_start_ms"]
        for cue in transcript["cues"]:
            left = max(cue["start_ms"], track["trim_start_ms"])
            right = min(cue["end_ms"], track["trim_end_ms"])
            if left < right:
                begin, finish = max(start, left + shift - 100), min(end, right + shift + 140)
                if begin < finish:
                    speech.append((begin, finish))
    cursor, gaps = start, []
    for left, right in sorted([*speech, (end, end)]):
        if left - cursor >= 350:
            gaps.append((cursor, left))
        cursor = max(cursor, right)
    # The low bed continues over all cuts. A synchronous copy restores the original
    # gain in the longest pauses that fit the renderer's sixteen-track limit.
    if gaps and len(tracks) >= 16:
        return tracks, mild_duck
    quiet = round(music["volume"] * 0.55, 5)
    result = [{**t, "volume": quiet} if t is music else t for t in tracks]
    for left, right in sorted(gaps, key=lambda gap: gap[0] - gap[1])[: max(0, 16 - len(tracks))]:
        trim = music["trim_start_ms"] + left - music["offset_ms"]
        result.append(
            {
                **music,
                "volume": round(music["volume"] - quiet, 5),
                "offset_ms": left,
                "trim_start_ms": trim,
                "trim_end_ms": trim + right - left,
                "fade_in_ms": 150,
                "fade_out_ms": 150,
            }
        )
    return result, None


def compile_video_audio(
    prepared: "PreparedMotionInput", artifact: "HTMLMotionComposition | MotionConstructionPlan"
) -> dict[str, Any] | None:
    from app.services.motion_editorial_sound import verify_editorial_sound

    verify_editorial_sound(artifact, prepared.context)
    validate_edl(artifact, prepared.context)
    tracks = edited_original(artifact)
    # Base additions were authorized before planning, and are not supplied by model output.
    base = prepared.context.get("video_audio_base", prepared.context.get("authorized_soundtrack")) or {}
    assert artifact.motion_plan is not None
    duration = artifact.motion_plan.duration_ms
    for track in base.get("tracks", []):
        if (
            track["role"] == "music"
            and prepared.context.get("sound_design")
            and prepared.context.get("video_music_status") != "authorized_selection"
        ):
            track = {**track, "offset_ms": prepared.context["sound_design"]["drop_ms"]}
            if (prepared.context.get("creative_brief") or {}).get("motion_reference"):
                # Internal library bed only. Preserve a customer-selected soundtrack's gain.
                track["volume"] = min(1.0, round(track["volume"] * 1.8, 4))
        if track["role"] == "original" or track["offset_ms"] >= duration:
            continue
        length = min(track["trim_end_ms"] - track["trim_start_ms"], duration - track["offset_ms"])
        fade_in = min(track["fade_in_ms"], length)
        tracks.append(
            {
                **track,
                "trim_end_ms": track["trim_start_ms"] + length,
                "fade_in_ms": fade_in,
                "fade_out_ms": min(track["fade_out_ms"], length - fade_in),
            }
        )
    catalog = {item["id"]: item for item in prepared.context.get("sound_library", {}).get("items", [])}
    if artifact.audiovisual:
        for sound in artifact.audiovisual.sounds:
            if catalog[sound.candidate_id].get("license") != "CC0-1.0":
                raise AuthError("MOTION_VIDEO_SOUND_LICENSE_REQUIRED", 409)
            tracks.append(
                {
                    "asset_id": f"assets/sfx-{sound.candidate_id}.mp3",
                    "role": "effect",
                    **sound.model_dump(
                        include={"offset_ms", "trim_start_ms", "trim_end_ms", "volume", "fade_in_ms", "fade_out_ms"}
                    ),
                }
            )
    if not tracks:
        return None
    if len(tracks) > 16:
        raise AuthError("MOTION_VIDEO_AUDIO_TRACK_LIMIT", 409)
    tracks, ducking = speech_mix(tracks, prepared.context)
    return {
        "version": "motion-audio-v3",
        "mode": "mix",
        "tracks": tracks,
        "ducking": ducking,
    }


def apply_video_audio(
    prepared: "PreparedMotionInput", artifact: "HTMLMotionComposition | MotionConstructionPlan"
) -> "PreparedMotionInput":
    context = dict(prepared.context)
    from app.services.motion_editorial_sound import sound_status

    context.setdefault("video_audio_base", context.get("authorized_soundtrack"))
    context.update(sound_status(artifact, context))
    assert artifact.motion_plan is not None
    duration = artifact.motion_plan.duration_ms
    context["output"] = {**context.get("output", {}), "duration_ms": duration}
    prepared = replace(prepared, context=context, duration_ms=duration)
    soundtrack = compile_video_audio(prepared, artifact)
    return replace(
        prepared,
        soundtrack=soundtrack,
        context={
            **context,
            "authorized_soundtrack": soundtrack,
            "video_audio_edl": edited_original(artifact),
            "video_mix_status": "music_duck_ready"
            if soundtrack and soundtrack["ducking"]
            else "music_ready"
            if soundtrack and any(t["role"] == "music" for t in soundtrack["tracks"])
            else context.get("video_music_status", "no_eligible_music"),
            "sound_listening_status": "requires_human_listening",
        },
    )
