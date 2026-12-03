import json
from types import SimpleNamespace

import pytest

from app.schemas.motion_production import HTMLMotionComposition
from app.services.auth import AuthError
from app.services.motion_editorial_sound import sound_status, verify_editorial_sound
from app.tests.unit.test_motion_progression import progressive


def test_sound_status_without_unlicensed_riser_and_legacy():
    ctx, data = progressive()
    comp = HTMLMotionComposition.model_validate(data)
    verify_editorial_sound(comp, ctx)
    verify_editorial_sound(comp, {})
    assert sound_status(comp, {}) == {}
    status = sound_status(comp, ctx)["sound_design"]
    assert status["drop_ms"] == 3000 and status["riser"] == "skipped_no_licensed_pin"
    assert status["music_mood"] == ctx["creative_brief"]["envelope"]["music_mood"]
    ctx["sound_library"] = dict(
        items=[dict(id="hook-riser", license="CC0-1.0"), dict(id="transition-click", license="CC0-1.0")]
    )
    assert sound_status(comp, ctx)["sound_design"]["click"] == "available_if_planned"
    sound = SimpleNamespace(candidate_id="transition-click", offset_ms=0)
    comp = comp.model_copy(update={"audiovisual": SimpleNamespace(sounds=(sound,))})
    verify_editorial_sound(comp, ctx)
    sound.offset_ms = 1000
    with pytest.raises(AuthError, match="ACTION_REQUIRED"):
        verify_editorial_sound(comp, ctx)
    ctx["sound_library"]["items"][1]["license"] = "unknown"
    with pytest.raises(AuthError, match="PIN_REQUIRED"):
        verify_editorial_sound(comp, ctx)


@pytest.mark.parametrize(
    "change,code",
    [("contract", "INVALID"), ("plan", "EDL_REQUIRED"), ("layout", "EDL_REQUIRED"), ("cosmetic", "COSMETIC")],
)
def test_editorial_cuts_are_real(change, code):
    ctx, data = progressive()
    if change == "contract":
        ctx["editorial_sound_contract"] = {}
    elif change == "plan":
        data["motion_plan"] = None
    elif change == "layout":
        data["motion_plan"]["scenes"][0]["video_layout"] = None
    else:
        data["motion_plan"]["scenes"][1]["video_layout"]["edit"]["crop_from"]["scale"] = 1
    with pytest.raises(AuthError, match=code):
        verify_editorial_sound(HTMLMotionComposition.model_validate(data), ctx)


def test_drop_moves_only_automatic_music_and_preserves_owner_timing():
    from app.services.motion_video_audio import compile_video_audio
    from app.tests.unit.test_motion_video_capabilities import CTX, artifact, prepared

    ctx = dict(
        **CTX,
        sound_design={"drop_ms": 1000},
        authorized_soundtrack={
            "tracks": [
                dict(
                    asset_id="assets/music.mp3",
                    role="music",
                    offset_ms=0,
                    trim_start_ms=0,
                    trim_end_ms=6000,
                    volume=0.2,
                    fade_in_ms=200,
                    fade_out_ms=200,
                )
            ]
        },
    )
    mixed = compile_video_audio(prepared(ctx), artifact())
    assert mixed["tracks"][0]["offset_ms"] == 1000
    ctx["video_music_status"] = "authorized_selection"
    assert compile_video_audio(prepared(ctx), artifact())["tracks"][0]["offset_ms"] == 0


def test_continuous_source_with_repositioned_pip_is_an_editorial_cut():
    ctx, data = progressive()
    plan = HTMLMotionComposition.model_validate(data)
    left, right = plan.motion_plan.scenes[:2]

    def pip(scene, x, y, size):
        layout = scene.video_layout
        box = SimpleNamespace(x=x, y=y, width=size, height=size)
        design = SimpleNamespace(viewport=box, layers=[])
        edit = layout.edit.model_copy(update={"crop_from": left.video_layout.edit.crop_to})
        return scene.model_copy(
            update={"video_layout": layout.model_copy(update=dict(mode="pip", design=design, edit=edit))}
        )

    before = pip(left, 0.42, 0.38, 0.58)
    for after, accepted in [(pip(right, 0.34, 0.15, 0.66), True), (pip(right, 0.42, 0.38, 0.58), False)]:
        piece = plan.model_copy(update={"motion_plan": plan.motion_plan.model_copy(update={"scenes": (before, after)})})
        if accepted:
            verify_editorial_sound(piece, ctx)
        else:
            with pytest.raises(AuthError, match="EDL_COSMETIC"):
                verify_editorial_sound(piece, ctx)


def test_continuous_shot_with_an_editorial_photo():
    from app.services.motion_editorial_sound import perceptible_handoff

    _, data = progressive()
    scene = HTMLMotionComposition.model_validate(data).motion_plan.scenes[0]
    edit = scene.video_layout.edit
    following = scene.model_copy(
        update={
            "video_layout": scene.video_layout.model_copy(
                update={"edit": edit.model_copy(update={"source_in_ms": edit.source_out_ms, "crop_from": edit.crop_to})}
            )
        }
    )
    image = scene.elements[0].model_copy(update={"role": "image", "asset_id": "assets/photo-espresso.png"})

    def insert(asset):
        return following.model_copy(update={"elements": (*following.elements, asset)})

    assert perceptible_handoff(scene, insert(image))
    assert not perceptible_handoff(scene, insert(image.model_copy(update={"asset_id": "assets/logo.png"})))
    assert not perceptible_handoff(scene, following)


@pytest.mark.parametrize("initial,visible,expected", [(0, 1, True), (1, 1, False), (0, 0.4, False)])
def test_continuous_camera_with_full_frame_surface_transition(initial, visible, expected):
    from app.services.motion_progression import screen_handoff
    from app.tests.unit.test_motion_video_capabilities import artifact

    scene = artifact().motion_plan.scenes[1]
    design = scene.video_layout.design
    surface = design.layers[0].model_copy(update={"z_index": 11})
    layout = scene.video_layout.model_copy(update={"design": design.model_copy(update={"layers": (surface,)})})
    target = next(e for e in scene.elements if e.id == surface.element_id)

    def segment(start, end):
        beat = target.beats[0].model_copy(
            update={
                "start_state": json.dumps({"x": 0, "y": 0, "opacity": start}),
                "end_state": json.dumps({"x": 0, "y": 0, "opacity": end}),
            }
        )
        return scene.model_copy(
            update={"video_layout": layout, "elements": (target.model_copy(update={"beats": (beat,)}),)}
        )

    assert screen_handoff(segment(initial, visible), segment(visible, visible)) is expected
