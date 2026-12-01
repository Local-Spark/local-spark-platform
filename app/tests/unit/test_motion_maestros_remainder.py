"""R1–R10 inventory remainder — synthetic fixtures only."""

from types import SimpleNamespace
from unittest.mock import patch

import pytest

from app.schemas.motion_production import HTMLMotionComposition
from app.services.auth import AuthError
from app.services.motion_code_motion import CODE_MOTION_CONTRACT, validate_code_motion
from app.services.motion_learning import authorize_lesson, propose_lesson, scope_for_code
from app.services.motion_preflight import PREFLIGHT_CONTRACT, run_preflight
from app.services.motion_process_hierarchy import PROCESS_HIERARCHY_CONTRACT, hierarchy_prompt
from app.services.motion_progression import validate_progression
from app.services.motion_qc_graded import QC_GRADED_CONTRACT, require_grade
from app.services.motion_sound_phases import SOUND_PHASE_CONTRACT, validate_sound_phases
from app.services.motion_veredito import assert_ready_for_veredito
from app.tests.unit.test_motion_gallery import context
from app.tests.unit.test_motion_progression import progressive


def test_gallery_freezes_remainder_contracts():
    ctx = context()
    for key, version in (
        ("preflight_contract", PREFLIGHT_CONTRACT["version"]),
        ("process_hierarchy_contract", PROCESS_HIERARCHY_CONTRACT["version"]),
        ("code_motion_contract", CODE_MOTION_CONTRACT["version"]),
        ("sound_phase_contract", SOUND_PHASE_CONTRACT["version"]),
        ("qc_graded_contract", QC_GRADED_CONTRACT["version"]),
        ("visual_progression_contract", "motion-progression-v3"),
    ):
        assert ctx[key]["version"] == version
    assert ctx["qc_graded_contract"]["enabled"] is False


def test_preflight_ok_blank_image_and_scratch(tmp_path, monkeypatch):
    settings = SimpleNamespace(motion_renderer_image="img", motion_renderer_scratch_directory=str(tmp_path / "ok"))
    assert run_preflight(settings, {"preflight_contract": PREFLIGHT_CONTRACT})["status"] == "ok"
    assert run_preflight(settings, {})["status"] == "skipped"
    blank = SimpleNamespace(motion_renderer_image="   ", motion_renderer_scratch_directory=None)
    with pytest.raises(AuthError, match="PREFLIGHT_FAILED"):
        run_preflight(blank, {"preflight_contract": PREFLIGHT_CONTRACT})
    blocked = tmp_path / "blocked"
    blocked.mkdir()
    blocked.chmod(0o500)
    bad = SimpleNamespace(motion_renderer_image="img", motion_renderer_scratch_directory=str(blocked / "nested"))
    try:
        with pytest.raises(AuthError, match="PREFLIGHT_FAILED"):
            run_preflight(bad, {"preflight_contract": PREFLIGHT_CONTRACT})
    finally:
        blocked.chmod(0o700)
    monkeypatch.setattr("app.services.motion_preflight.shutil.which", lambda _: None)
    with pytest.raises(AuthError, match="PREFLIGHT_FAILED"):
        run_preflight(settings, {"preflight_contract": PREFLIGHT_CONTRACT})


def test_hierarchy_prompt_pin():
    ctx = context()
    text = hierarchy_prompt(ctx).lower()
    assert "autoridade" in text or "processo" in text
    assert hierarchy_prompt({}) == ""
    with patch.dict(PROCESS_HIERARCHY_CONTRACT, {"rules": ("a", "b")}):
        assert hierarchy_prompt(ctx).strip() == "a b"


def test_progression_arc_and_stagger():
    ctx, data = progressive()
    # Text elements are skipped by the arc gate.
    scene0 = data["motion_plan"]["scenes"][0]
    hold = scene0["elements"][0]["beats"][-1]
    scene0["elements"].append(
        dict(
            id="s0-text",
            role="text",
            asset_id=None,
            purpose="Synthetic",
            related_element_ids=[],
            coordination="Synthetic",
            beats=[hold],
        )
    )
    validate_progression(HTMLMotionComposition.model_validate(data), ctx)
    # Image gets enter without hold while video still satisfies intentional motion.
    image = next(e for e in scene0["elements"] if e["role"] == "image")
    enter = {**scene0["elements"][0]["beats"][0], "phase": "enter"}
    image["beats"] = [enter]
    with pytest.raises(AuthError, match="MOTION_ARC_REQUIRED"):
        validate_progression(HTMLMotionComposition.model_validate(data), ctx)
    ctx2, data2 = progressive()
    data2["motion_plan"]["scenes"][0]["video_layout"]["text_element_ids"] = ["only-one"]
    with pytest.raises(AuthError, match="STAGGER_REQUIRED"):
        validate_progression(HTMLMotionComposition.model_validate(data2), ctx2)
    ctx3, data3 = progressive()
    data3["motion_plan"]["scenes"][0]["scene_record"]["concept"]["text"] = [dict(string="Só", hold_s=1)]
    data3["motion_plan"]["scenes"][0]["video_layout"]["text_element_ids"] = ["one"]
    # Scene 1 is outside the thirds sample points → layout can be absent for stagger skip.
    data3["motion_plan"]["scenes"][1]["video_layout"] = None
    validate_progression(HTMLMotionComposition.model_validate(data3), ctx3)
    ctx_v1 = {
        **ctx2,
        "visual_progression_contract": {**ctx2["visual_progression_contract"], "version": "motion-progression-v1"},
    }
    data2b = progressive()[1]
    data2b["motion_plan"]["scenes"][0]["video_layout"]["text_element_ids"] = ["only-one"]
    validate_progression(HTMLMotionComposition.model_validate(data2b), ctx_v1)


def test_evidence_real_only():
    from app.services.motion_editorial import verify_editorial
    from app.tests.unit.test_motion_editorial import ASSETS, example

    ctx, data = example()
    data["motion_plan"]["edit_plan"][1]["edit_style"] = "evidence"
    scene = data["motion_plan"]["scenes"][1]
    verify_editorial(HTMLMotionComposition.model_validate(data), ctx, ASSETS)
    stock = "assets/stock/x.jpg"
    scene["scene_record"]["assets"].append(dict(id=stock, kind="image", role="stock_complement"))
    with pytest.raises(AuthError, match="EVIDENCE_REAL"):
        verify_editorial(HTMLMotionComposition.model_validate(data), ctx, ASSETS | {stock})
    # Kit plate exists but is not used on the scene → evidence fails.
    ctx4, data4 = example()
    data4["motion_plan"]["edit_plan"][1]["edit_style"] = "evidence"
    scene4 = data4["motion_plan"]["scenes"][1]
    unused = "assets/unused-plate.jpg"
    scene4["scene_record"]["assets"] = [
        dict(id="assets/source.mp4", kind="video", role="support"),
        dict(id="assets/logo.png", kind="image", role="support"),
        dict(id=unused, kind="image", role="plate"),
    ]
    with pytest.raises(AuthError, match="EVIDENCE_REAL"):
        verify_editorial(HTMLMotionComposition.model_validate(data4), ctx4, ASSETS | {unused})


def test_code_motion_and_sound_phases():
    ctx, data = progressive()
    comp = HTMLMotionComposition.model_validate(data)
    validate_code_motion(comp, ctx)
    validate_sound_phases(comp, ctx)
    validate_code_motion(comp, {})
    validate_sound_phases(comp, {})
    # Construction-shaped artifact has no html attribute → seek rule skipped.
    validate_code_motion(SimpleNamespace(motion_plan=comp.motion_plan), ctx)
    with pytest.raises(AuthError, match="CODE_MOTION_PLAN"):
        validate_code_motion(SimpleNamespace(motion_plan=None, html="<main/>"), ctx)
    bad = comp.model_copy(update={"scene_init": "window.ready=()=>{}", "html": "<main/>"})
    with pytest.raises(AuthError, match="SEEK_REQUIRED"):
        validate_code_motion(bad, ctx)
    # Empty scene_init with html without seek is tolerated for synthetic fixtures.
    validate_code_motion(comp.model_copy(update={"scene_init": "", "html": "<main/>"}), ctx)
    with patch("app.services.motion_sound_phases.sound_status", return_value={"sound_design": {"music_mood": "x"}}):
        with pytest.raises(AuthError, match="SOUND_PHASES_INCOMPLETE"):
            validate_sound_phases(comp, ctx)
    with patch(
        "app.services.motion_sound_phases.sound_status",
        return_value={
            "sound_design": {
                "music_mood": "x",
                "drop_ms": 1,
                "riser": "skipped_no_licensed_pin",
                "click": "skipped_no_licensed_pin",
                "listening": "weird",
            }
        },
    ):
        with pytest.raises(AuthError, match="SOUND_PHASES_INCOMPLETE"):
            validate_sound_phases(comp, ctx)
    del ctx["editorial_sound_contract"]
    with pytest.raises(AuthError, match="REQUIRE_EDITORIAL"):
        validate_sound_phases(comp, ctx)


def test_learning_authorize_and_qc_graded():
    with pytest.raises(AuthError, match="PROPOSAL_INVALID"):
        propose_lesson(source="", code="X", evidence={})
    assert scope_for_code("MOTION_QCR_X") == "qcr-local"
    assert scope_for_code("MOTION_DIRECTION_LIMIT") == "skill"
    assert scope_for_code("MOTION_PLAN_REVISION") == "skill"
    assert scope_for_code("MOTION_CREATIVE_BRIEF_DRIFT") == "gallery-identity"
    assert scope_for_code("GALLERY_X") == "gallery-identity"
    assert scope_for_code("REPERTOIRE_MISS") == "repertoire"
    assert scope_for_code("MOTION_OTHER") == "plan-repair"
    lesson = propose_lesson(source="gate", code="MOTION_X", evidence={})
    with pytest.raises(AuthError, match="UNAUTHORIZED"):
        authorize_lesson(lesson, authorized=False)
    accepted = authorize_lesson(lesson, authorized=True)
    assert accepted["apply"] is True and accepted["actor_note"] == "authorized"
    with pytest.raises(AuthError, match="PROPOSAL_INVALID"):
        authorize_lesson(accepted, authorized=True)
    require_grade({}, None)
    ctx = {"qc_graded_contract": {**QC_GRADED_CONTRACT, "enabled": True, "min_grade": 0.7}}
    with pytest.raises(AuthError, match="GRADE_REQUIRED"):
        require_grade(ctx, 0.5)
    require_grade(ctx, 0.8)
    assert_ready_for_veredito({})
    with pytest.raises(AuthError, match="GRADE_REQUIRED"):
        assert_ready_for_veredito(ctx)
    assert_ready_for_veredito({**ctx, "qc_grade": 0.9})
