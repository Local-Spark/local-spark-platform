from copy import deepcopy
from types import SimpleNamespace

import pytest

from app.schemas.motion_production import HTMLMotionComposition
from app.services.auth import AuthError
from app.services.motion_inspection import correction_windows, inspection_times, qcr_scene_init, verify_qcr, words
from app.tests.unit.test_motion_progression import progressive


def inspected():
    ctx, data = progressive()
    for scene in data["motion_plan"]["scenes"]:
        element = deepcopy(scene["elements"][0])
        element.update(id=scene["id"] + "-text", role="text", asset_id=None)
        scene["elements"].append(element)
        scene["scene_record"]["concept"]["text"] = [dict(string="Pausa suave", hold_s=1, element_id=element["id"])]
    return ctx, data


def test_sampling_bounds_windows_legacy_and_qcr_runtime():
    ctx, data = inspected()
    comp = HTMLMotionComposition.model_validate(data)
    assert inspection_times(comp, {}, (123,)) == (123,)
    ctx["inspection_windows"] = [1800, 5000, 8000]
    times = inspection_times(comp, ctx, tuple(range(0, 12000, 40)))
    assert len(times) == 64 and list(times) == sorted(set(times))
    assert {0, 1800, 3000, 6000, 9000, 11967} <= set(times)
    verify_qcr(comp, ctx)
    verify_qcr(comp, {})
    assert qcr_scene_init(comp, {}, "original") == "original"
    assert "installQCRV1" in qcr_scene_init(comp, ctx, "window.seek=()=>{}")
    assert words("CAFÉ 42!") == ["cafe", "42"]
    review = SimpleNamespace(
        issues=[
            SimpleNamespace(at_ms=t, severity=s)
            for t, s in [(1, "minor"), (2, "major"), (2, "major"), (3, "major"), (4, "major")]
        ]
    )
    assert correction_windows(review) == [2, 3]


@pytest.mark.parametrize(
    "change,code",
    [
        ("plan", "PLAN_REQUIRED"),
        ("binding", "BINDING_REQUIRED"),
        ("record", "BINDING_REQUIRED"),
        ("headline", "HEADLINE"),
        ("empty", "HEADLINE"),
        ("budget", "WORD_BUDGET"),
        ("complement", "COMPLEMENT"),
    ],
)
def test_qcr_rejects_invalid_text(change, code):
    ctx, data = inspected()
    scene = data["motion_plan"]["scenes"][0]
    labels = scene["scene_record"]["concept"]["text"]
    if change == "plan":
        data["motion_plan"] = None
    elif change == "binding":
        labels[0]["element_id"] = "missing"
    elif change == "record":
        scene["scene_record"] = None
    elif change == "headline":
        labels[0]["string"] = "um dois tres quatro cinco seis sete oito nove"
    elif change == "empty":
        labels.clear()
    elif change == "budget":
        for i in range(7):
            e = deepcopy(scene["elements"][-1])
            e["id"] = f"word-{i}"
            scene["elements"].append(e)
            labels.append(dict(string="Pausa suave", hold_s=1, element_id=e["id"]))
    else:
        labels[0]["string"] = "um dois tres quatro"
        ctx["creative_brief"]["envelope"]["subtitle_pack"] = "kit-complement"
        ctx["transcript"] = dict(cues=[dict(start_ms=0, end_ms=3000, text="um dois tres quatro")])
    with pytest.raises(AuthError, match=code):
        verify_qcr(HTMLMotionComposition.model_validate(data), ctx)


def test_kinetic_exception_requires_exact_single_line():
    ctx, data = inspected()
    ctx["creative_brief"]["envelope"]["subtitle_pack"] = "kit-kinetic-only"
    ctx["transcript"] = dict(cues=[dict(start_ms=0, end_ms=3000, text="um dois tres quatro cinco")])
    scene = data["motion_plan"]["scenes"][0]
    label = scene["scene_record"]["concept"]["text"][0]
    label["string"] = "um dois tres quatro"
    verify_qcr(HTMLMotionComposition.model_validate(data), ctx)
    label["string"] = "cinco quatro tres dois"
    with pytest.raises(AuthError, match="COMPLEMENT"):
        verify_qcr(HTMLMotionComposition.model_validate(data), ctx)
    label["string"] = "um dois tres quatro"
    scene["scene_record"]["concept"]["text"].append(dict(label))
    with pytest.raises(AuthError, match="COMPLEMENT"):
        verify_qcr(HTMLMotionComposition.model_validate(data), ctx)


@pytest.mark.parametrize("broken", [False, True])
def test_runtime_changed(monkeypatch, broken):
    from app.services import motion_inspection

    ctx, data = inspected()

    def read():
        if broken:
            raise OSError
        return b"changed"

    monkeypatch.setattr(motion_inspection, "QCR_SOURCE", SimpleNamespace(read_bytes=read))
    with pytest.raises(AuthError, match="RUNTIME_CHANGED"):
        qcr_scene_init(HTMLMotionComposition.model_validate(data), ctx, "original")


def test_invalid_sampling_contract_and_missing_plan():
    ctx, data = inspected()
    comp = HTMLMotionComposition.model_validate(data)
    with pytest.raises(AuthError, match="CONTRACT_INVALID"):
        inspection_times(comp, {"inspection_contract": {}}, ())
    with pytest.raises(AuthError, match="PLAN_REQUIRED"):
        inspection_times(comp.model_copy(update={"motion_plan": None}), ctx, ())
    label = comp.motion_plan.scenes[0].scene_record.concept.text[0]
    object.__setattr__(label, "string", "42")
    object.__setattr__(label, "hold_s", 0.2)
    with pytest.raises(AuthError, match="NUMBER_HOLD"):
        verify_qcr(comp, ctx)


def test_declared_reading_hold_must_exist_in_executed_plan():
    ctx, data = inspected()
    data["motion_plan"]["scenes"][0]["scene_record"]["concept"]["text"][0]["hold_s"] = 3
    with pytest.raises(AuthError, match="READING_HOLD"):
        verify_qcr(HTMLMotionComposition.model_validate(data), ctx)


@pytest.mark.parametrize("headline_ms", [960, 2000])
def test_title_can_follow_a_visual_opening_within_reading_window(headline_ms):
    ctx, data = inspected()
    opening, title, *_ = data["motion_plan"]["scenes"]
    opening["scene_record"]["concept"]["text"].clear()
    opening["video_layout"]["text_element_ids"] = []
    opening["elements"] = [e for e in opening["elements"] if e["role"] != "text"]
    original_end = opening["end_ms"]
    opening["end_ms"] = title["start_ms"] = headline_ms
    opening["keyframe_ms"] = headline_ms // 2
    for visual in opening["elements"]:
        for beat in visual["beats"]:
            for key in ("start_ms", "end_ms"):
                beat[key] = beat[key] * headline_ms // original_end
    element = next(e for e in title["elements"] if e["id"] == title["scene_record"]["concept"]["text"][0]["element_id"])
    element["beats"][0]["start_ms"] = headline_ms
    composition = HTMLMotionComposition.model_validate(data)
    if headline_ms == 2000:
        with pytest.raises(AuthError, match="MOTION_QCR_HEADLINE"):
            verify_qcr(composition, ctx)
    else:
        verify_qcr(composition, ctx)
