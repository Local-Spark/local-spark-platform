from types import SimpleNamespace

import pytest

from app.schemas.motion_production import HTMLMotionComposition
from app.services.auth import AuthError
from app.services.motion_progression import progression_scene_init, validate_progression
from app.tests.unit.test_motion_editorial import example


def progressive():
    ctx, data = example()
    for i, scene in enumerate(data["motion_plan"]["scenes"]):
        scene["video_layout"]["edit"]["crop_from"]["scale"] = 1 + i * 0.1
        scene["scene_record"]["concept"]["states"] += [dict(id="b", delta_from_prev="Reveal detail")]
        element = scene["elements"][0]
        beat = element["beats"][0]
        element["beats"] = [
            {**beat, "phase": "enter", "end_ms": beat["start_ms"] + 320, "start_state": "off", "end_state": "visible"},
            {**beat, "start_ms": beat["start_ms"] + 320},
        ]
    return ctx, data


def test_three_thirds_and_runtime_and_legacy():
    ctx, data = progressive()
    comp = HTMLMotionComposition.model_validate(data)
    validate_progression(comp, ctx)
    assert "executeProgressionV1" in progression_scene_init(comp, ctx, "window.seek=()=>{}")
    validate_progression(comp, {})
    assert progression_scene_init(comp, {}, "original") == "original"


def test_scene_init_strips_window_motionv1_shadow():
    ctx, data = progressive()
    comp = HTMLMotionComposition.model_validate(data)
    raw = "(()=>{const MotionV1=window.MotionV1;MotionV1.stagger([],40);window.seek=()=>{}})();"
    out = progression_scene_init(comp, ctx, raw)
    assert "window.MotionV1" not in out.split("function(MotionV1){", 1)[1]
    assert "const MotionV1=" not in out.split("function(MotionV1){", 1)[1]
    assert "MotionV1.stagger" in out


@pytest.mark.parametrize(
    "change,code",
    [
        ("contract", "CONTRACT_INVALID"),
        ("plan", "PROGRESSION_REQUIRED"),
        ("layout", "PROGRESSION_REQUIRED"),
        ("static", "PROGRESSION_REQUIRED"),
        ("states", "STATE_PROGRESSION_REQUIRED"),
        ("motion", "INTENTIONAL_MOTION_REQUIRED"),
    ],
)
def test_rejects_collage_and_cosmetic_states(change, code):
    ctx, data = progressive()
    if change == "contract":
        ctx["visual_progression_contract"] = {}
    elif change == "plan":
        data["motion_plan"] = None
    elif change == "layout":
        data["motion_plan"]["scenes"][0]["video_layout"] = None
    elif change == "static":
        for s in data["motion_plan"]["scenes"]:
            s["video_layout"]["edit"]["crop_from"]["scale"] = 1
    elif change == "states":
        data["motion_plan"]["scenes"][0]["scene_record"]["concept"]["states"].pop()
    else:
        e = data["motion_plan"]["scenes"][0]["elements"][0]
        e["beats"][0]["start_state"] = e["beats"][0]["end_state"]
    with pytest.raises(AuthError, match=code):
        validate_progression(HTMLMotionComposition.model_validate(data), ctx)


@pytest.mark.parametrize("broken", [False, True])
def test_runtime_integrity(monkeypatch, broken):
    from app.services import motion_progression

    def read():
        if broken:
            raise OSError
        return b"changed"

    monkeypatch.setattr(motion_progression, "SOURCE", SimpleNamespace(read_bytes=read))
    ctx, data = progressive()
    with pytest.raises(AuthError, match="RUNTIME_CHANGED"):
        progression_scene_init(HTMLMotionComposition.model_validate(data), ctx, "original")


def test_source_attention_is_versioned_and_feedback_covers_every_static_scene():
    from app.services.motion_plan_repair import repair_construction_plan, replan_feedback

    ctx, data = progressive()
    scenes = data["motion_plan"]["scenes"]
    for scene in scenes:
        scene["scene_record"]["concept"]["attention_driver"] = "source_action"
        for element in scene["elements"]:
            element["beats"] = [element["beats"][-1]]
    plan = HTMLMotionComposition.model_validate(data)
    validate_progression(plan, ctx)
    with pytest.raises(AuthError, match="INTENTIONAL_MOTION"):
        validate_progression(plan, {**ctx, "visual_progression_contract": {"version": "motion-progression-v2"}})
    scenes[0]["scene_record"]["concept"]["attention_driver"] = "reframe"
    scenes[-1]["scene_record"]["source"]["out_ms"] -= 1
    bad = HTMLMotionComposition.model_validate(data)
    with pytest.raises(AuthError, match="INTENTIONAL_MOTION"):
        validate_progression(bad, ctx)
    _, receipt = repair_construction_plan(bad, ctx, "MOTION_VIDEO_INTENTIONAL_MOTION_REQUIRED")
    feedback = replan_feedback([receipt])
    assert scenes[0]["id"] in feedback and scenes[-1]["id"] in feedback
    assert "crop imóvel" in feedback and "divergente" in feedback


def test_reframe_can_cut_to_a_fixed_closeup():
    from app.services.motion_progression import attention_gap

    ctx, data = progressive()
    scene = data["motion_plan"]["scenes"][1]
    edit = scene["video_layout"]["edit"]
    edit["crop_to"] = edit["crop_from"]
    scene["scene_record"]["concept"]["attention_driver"] = "reframe"
    before, after = HTMLMotionComposition.model_validate(data).motion_plan.scenes[:2]
    version = ctx["visual_progression_contract"]["version"]
    assert attention_gap(after, version, before) is None
    assert attention_gap(after, version, after)


@pytest.mark.parametrize("deferred", [False, True])
def test_video_boot_keeps_guard_after_media_initialization(monkeypatch, deferred):
    import subprocess

    from app.services import motion_video_reel

    ctx, data = progressive()
    code = """
        (async () => {
          window.READY = false;
          WAIT_FOR_MEDIA
          const timeline = MotionV1.timeline(MotionV1.stagger([], 40));
          window.seek = ms => timeline.seek(ms);
          window.READY = true;
        })();
    """.replace("WAIT_FOR_MEDIA", "await new Promise(setImmediate);" if deferred else "")
    comp = HTMLMotionComposition.model_validate({**data, "scene_init": code})

    # The wrapper observes both initial registration and later sampling.
    def install_guard(comp, context, source):
        return (
            source
            + """
            const previous = window.seek;
            window.seek = async ms => { await previous(ms); seen.push('guard'); };
        """
        )

    monkeypatch.setattr(motion_video_reel, "video_reel_rules", lambda _: "test")
    monkeypatch.setattr(motion_video_reel, "guarded_video_scene_init", install_guard)
    monkeypatch.setattr(
        "app.services.motion_video_scene_visibility.scoped_video_scene_init", lambda *args, **kwargs: ""
    )
    script = """
        const assert = require('node:assert/strict');
        const seen = [];
        const window = {MotionV1: {stagger: x => x, timeline: () => ({seek: () => seen.push('scene')})}};
        const requestAnimationFrame = setImmediate;
        const document = {getElementById: () => ({textContent: ''})};
    """
    import json

    if deferred:
        monkeypatch.setattr(
            "app.services.motion_approved_insert.insert_scene_init",
            lambda _: "\n;{const guard = window.seek; window.seek = async ms => "
            "{ await guard(ms); seen.push('insert'); };}",
        )
    script += "await eval(" + json.dumps(motion_video_reel.render_scene_init(comp, ctx)) + ");"
    script += """
        await window.seek(6400);
        await window.seek(0);
        assert.deepEqual(seen, EXPECTED_ORDER);
        assert.equal(Reflect.set(window, 'seek', () => {}), false);
    """
    order = ["scene", "guard", "insert"] if deferred else ["scene", "guard"]
    script = script.replace("EXPECTED_ORDER", json.dumps(order * 2))
    subprocess.run(["node", "-e", "(async () => {" + script + "})()"], check=True, timeout=10)
