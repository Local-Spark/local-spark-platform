"""Synthetic gallery binding, replay and execution evidence (no customer media)."""

from copy import deepcopy
from dataclasses import replace
from types import SimpleNamespace

import pytest

from app.adapters.motion_ai import _format
from app.schemas.motion_production import HTMLMotionComposition
from app.services.auth import AuthError
from app.services.motion_gallery import (
    DEFAULT,
    PROMO,
    REGISTRY,
    capture_brief,
    digest,
    guarded_gallery_scene_init,
    resolve_brief,
    resolve_identity,
    validate_brief,
    validate_gallery_plan,
)
from app.tests.unit.test_motion_music import case as music_case  # noqa: F401
from app.tests.unit.test_motion_video_capabilities import artifact, case, prepared


def context():
    kit = {
        "kit_id": "cafe-pausas",
        "kit_version": 1,
        "version": 3,
        "overrides": {
            "palette": {"primary": "#244739", "background": "#F5F0E7", "accent": "#BB7A48"},
            "heading_font": "DejaVu Serif",
            "body_font": "DejaVu Sans",
        },
    }
    snapshot = {"kit": kit, "request": {"source_asset_id": "synthetic", "instruction": "pausa aconchegante"}}
    return {**snapshot, **capture_brief(snapshot, "synthetic-run", "2026-11-25T12:00:00+00:00")}


def composition(ctx):
    data = case()
    data["motion_plan"]["creative_direction"] = ctx["creative_brief"]["envelope"]
    data["motion_plan"]["creative_brief_sha256"] = ctx["creative_brief_sha256"]
    for scene in data["motion_plan"]["scenes"]:
        for layer in scene["video_layout"]["design"]["layers"]:
            layer["color"] = "#244739"
        for element in scene["elements"]:
            if element["role"] == "text":
                template = element["beats"][0]
                start, end = scene["start_ms"], scene["end_ms"]
                element["beats"] = [
                    {**template, "phase": "enter", "start_ms": start, "end_ms": start + 320},
                    {**template, "phase": "hold", "start_ms": start + 320, "end_ms": end - 320},
                    {**template, "phase": "exit", "start_ms": end - 320, "end_ms": end},
                ]
    return HTMLMotionComposition.model_validate(data)


def test_resolves_confirmed_overrides_and_reuses_exact_snapshot():
    ctx = context()
    assert validate_brief(ctx) == ctx["creative_brief"]
    assert ctx["creative_brief"]["kit_revision"] == 3
    assert ctx["creative_brief"]["envelope"]["motion_dials"]["stagger_step_ms"] == 56
    # Readable overlay contract: scrim is black@~78%, not kit primary@55%.
    from app.services.motion_gallery import READABLE_TEXT_SCRIM, RULES

    assert ctx["creative_brief"]["palette"]["roles"]["scrim"] == READABLE_TEXT_SCRIM
    assert ctx["creative_brief"]["palette"]["roles"]["ink"] == "#244739"
    assert ctx["creative_brief"]["palette"]["roles"]["bg"] == "#F5F0E7"
    assert "scrim=readable-black" in ctx["creative_brief"]["palette"]["source"]
    assert "#FFFFFF" in RULES and "12–78%" in RULES
    snapshot = deepcopy(ctx)
    snapshot["kit"]["overrides"]["palette"]["accent"] = "#123456"
    resolved = capture_brief(snapshot, "other", "tomorrow", ctx)
    assert resolved["creative_brief"] == ctx["creative_brief"]
    assert resolved["creative_brief"] is not ctx["creative_brief"]
    assert capture_brief(ctx, "other", "tomorrow", {}) == {}
    assert capture_brief({"request": {"source_asset_id": None}}, "run", "date") == {}
    assert validate_brief({}) is None
    validate_gallery_plan(artifact(), {})
    assert guarded_gallery_scene_init(artifact(), {}, "original") == "original"


def test_invalid_selection_falls_back_with_warning():
    ctx = context()
    brief = resolve_brief(ctx["kit"], "run", "date", "unknown")
    assert brief["envelope"]["identity_id"] == DEFAULT
    assert brief["warning"] == "MOTION_CREATIVE_IDENTITY_FALLBACK"
    assert brief["registry_sha256"] == digest(REGISTRY)
    ctx.update(creative_brief=brief, creative_brief_sha256=digest(brief))
    validate_brief(ctx)


@pytest.mark.parametrize(
    ("instruction", "identity", "intensity"),
    [
        ("pausa aconchegante no dia", DEFAULT, "low"),
        ("reel dinamico com cortes e lista", PROMO, "med"),
        ("divulgar o cafe", DEFAULT, "low"),
    ],
)
def test_instruction_selects_active_identity(instruction, identity, intensity):
    assert resolve_identity(instruction) == identity
    kit = context()["kit"]
    brief = resolve_brief(kit, "run", "date", instruction=instruction)
    assert brief["envelope"]["identity_id"] == identity
    assert brief["envelope"]["motion_intensity"] == intensity
    assert brief["warning"] is None
    if identity == PROMO:
        assert brief["envelope"]["chrome"]["mode"] == "soft-rule"
        assert brief["envelope"]["chrome"]["rule_color"] == "#BB7A48"
        assert brief["envelope"]["music_mood"] == "light-friendly"
    else:
        assert brief["envelope"]["chrome"]["mode"] == "none"
        assert brief["envelope"]["music_mood"] == "warm-ambient"


def test_inactive_promo_falls_back_to_default(monkeypatch):
    from app.services import motion_gallery

    monkeypatch.setitem(motion_gallery.REGISTRY["identities"][PROMO], "status", "candidate")
    assert resolve_identity("reel dinamico com cortes") == DEFAULT
    brief = resolve_brief(context()["kit"], "run", "date", PROMO)
    assert brief["envelope"]["identity_id"] == DEFAULT
    assert brief["warning"] == "MOTION_CREATIVE_IDENTITY_FALLBACK"


def test_primary_rule_color_resolves_from_kit_palette(monkeypatch):
    from app.services import motion_gallery

    monkeypatch.setitem(motion_gallery.REGISTRY["identities"][PROMO]["chrome"], "rule_color", "primary")
    brief = resolve_brief(context()["kit"], "run", "date", PROMO)
    assert brief["envelope"]["chrome"]["rule_color"] == "#244739"


def test_missing_kit_cannot_fall_back_to_somebody_elses_brand():
    ctx = context()
    ctx["kit"]["kit_id"] = "another-business"
    with pytest.raises(AuthError, match="KIT_UNSUPPORTED"):
        resolve_brief(ctx["kit"], "run", "date")


@pytest.mark.parametrize("change", ["missing", "hash", "palette", "envelope", "contract", "null"])
def test_captured_brief_corruption_is_not_silently_rederived(change):
    ctx = context()
    if change == "missing":
        del ctx["creative_brief"]
    elif change == "null":
        ctx["creative_brief"] = None
    elif change == "hash":
        ctx["creative_brief_sha256"] = "a" * 64
    elif change == "palette":
        ctx["creative_brief"]["palette"]["roles"]["bg"] = "#ffffff"
    elif change == "envelope":
        ctx["creative_brief"]["envelope"]["music_mood"] = "epic"
    else:
        ctx["creative_gallery_contract"]["version"] = "unknown"
    with pytest.raises(AuthError, match="BRIEF_INVALID"):
        validate_brief(ctx)


def test_gallery_plan_requires_envelope_identity(monkeypatch):
    from app.services import motion_gallery

    ctx = context()
    bare = deepcopy(ctx["creative_brief"])
    bare["envelope"] = {**bare["envelope"], "identity_id": ""}
    monkeypatch.setattr(motion_gallery, "validate_brief", lambda _ctx: bare)
    with pytest.raises(AuthError, match="MOTION_CREATIVE_IDENTITY_REQUIRED"):
        validate_gallery_plan(composition(ctx), ctx)


def test_plan_and_runtime_bind_same_brief_and_legacy_schema_is_unchanged():
    ctx = context()
    comp = composition(ctx)
    validate_gallery_plan(comp, ctx)
    code = guarded_gallery_scene_init(comp, ctx, "window.seek = t => {};")
    assert "installCreativeGalleryV1" in code and ctx["creative_brief_sha256"] in code
    old = _format(HTMLMotionComposition, allow_staging=False)
    new = _format(HTMLMotionComposition, allow_staging=False, allow_gallery=True)
    assert "CreativeEnvelope" not in old["schema"]["$defs"]
    assert "CreativeEnvelope" in new["schema"]["$defs"]


@pytest.mark.parametrize("change", ["plan", "direction", "hash", "mood", "layer", "enter"])
def test_drift_rejected_instead_of_accepting_declared_identity_only(change):
    ctx = context()
    data = composition(ctx).model_dump(mode="json")
    plan = data["motion_plan"]
    if change == "plan":
        data["motion_plan"] = None
    elif change == "direction":
        plan["creative_direction"] = None
    elif change == "hash":
        plan["creative_brief_sha256"] = "a" * 64
    elif change == "mood":
        plan["creative_direction"]["music_mood"] = "light-friendly"
    elif change == "layer":
        plan["scenes"][1]["video_layout"]["design"]["layers"][0]["color"] = "#ffffff"
    else:
        element = next(e for e in plan["scenes"][0]["elements"] if e["role"] == "text")
        element["beats"][0]["end_ms"] = element["beats"][0]["start_ms"] + 100
    with pytest.raises(AuthError, match="BRIEF_DRIFT"):
        validate_gallery_plan(HTMLMotionComposition.model_validate(data), ctx)


@pytest.mark.parametrize("source", [b"changed", None])
def test_runtime_bytes_are_pinned(monkeypatch, source):
    from app.services import motion_gallery

    reader = SimpleNamespace(read_bytes=lambda: source)
    if source is None:

        def read():
            raise OSError

        reader.read_bytes = read
    monkeypatch.setattr(motion_gallery, "RUNTIME", reader)
    ctx = context()
    with pytest.raises(AuthError, match="RUNTIME_CHANGED"):
        guarded_gallery_scene_init(composition(ctx), ctx, "original")


async def test_music_cache_is_selected_by_gallery_mood_and_silence_remains_explicit(music_case):  # noqa: F811
    c = music_case
    c.effects.requests.settings.elevenlabs_music_execution_enabled = False
    ctx = {**prepared().context, **context()}
    p = prepared(ctx)
    c.service.cache.select.return_value = (None, False)
    out = await c.service.prepare(c.row, c.token, p)
    assert c.service.cache.select.await_args.args[3] == "elevenlabs-music-v1:warm-ambient:15000"
    assert out.context["video_music_status"] == "music_not_configured"
    c.provider.generate.assert_not_awaited()
    ctx["request"]["instruction"] = "sem música"
    assert c.service._resolve_mood(replace(p, context=ctx)) is None


def test_non_video_scene_still_requires_envelope():
    ctx = context()
    data = composition(ctx).model_dump(mode="json")
    for scene in data["motion_plan"]["scenes"]:
        scene.pop("video_layout")
    validate_gallery_plan(HTMLMotionComposition.model_validate(data), ctx)


async def test_trace_uses_caller_transaction_and_run_identity():
    from unittest.mock import AsyncMock
    from uuid import uuid4

    from app.services.motion_gallery import persist_brief

    session = AsyncMock()
    await persist_brief(session, uuid4(), {}, str)
    session.execute.assert_not_awaited()
    ctx = context()
    with pytest.raises(AuthError, match="BRIEF_INVALID"):
        await persist_brief(session, uuid4(), ctx, str)
    run = uuid4()
    ctx.update(capture_brief(ctx, str(run), "2026-11-25T12:00:00+00:00"))
    await persist_brief(session, run, ctx, str)
    session.execute.assert_awaited_once()
    session.commit.assert_not_awaited()


def test_provider_consumes_brief_and_review_cannot_certify_plan_drift():
    import json

    from app.schemas.motion_production import MotionReview
    from app.services.motion_review import MotionReviewError, validate_review
    from app.tests.unit.test_motion_ai import provider, request, review_data

    ctx = context()
    job = replace(request(), context=ctx)
    payload = provider().build_request(job)
    assert "creative_brief" in payload["input"][0]["content"][0]["text"]
    assert "creative_direction" in json.dumps(payload["text"]["format"])
    review = MotionReview.model_validate(review_data())
    with pytest.raises(MotionReviewError, match="BRIEF_DRIFT"):
        validate_review(replace(job, kind="review", composition=artifact()), review)
    ctx["creative_brief_sha256"] = "a" * 64
    with pytest.raises(AuthError, match="BRIEF_INVALID"):
        provider().build_request(replace(job, context=ctx))


def test_frozen_brief_survives_registry_rules_and_kit_changes(monkeypatch):
    from app.services import motion_gallery

    ctx = context()
    frozen = deepcopy(ctx["creative_brief"])
    monkeypatch.setattr(motion_gallery, "REGISTRY", {})
    monkeypatch.setattr(motion_gallery, "RULES", "New teaching only for new captures")
    monkeypatch.setattr(motion_gallery, "resolve_brief", lambda *a, **k: pytest.fail("must not resolve"))
    ctx["kit"] = {"changed": True}
    assert validate_brief(ctx) == frozen
    assert capture_brief({}, "later", "later", previous=ctx)["creative_brief"] == frozen


@pytest.mark.parametrize(
    "intensity,enter,accepted,rejected",
    [
        ("low", 320, 280, 279),
        ("med", 240, 200, 199),
        ("high", 180, 200, 201),
        ("med", 210, 250, 251),
        ("high", 150, 180, 181),
    ],
)
def test_enter_and_exit_follow_frozen_dial_with_table_tolerance(intensity, enter, accepted, rejected):
    ctx = context()
    ctx["creative_brief"]["envelope"]["motion_intensity"] = intensity
    ctx["creative_brief"]["envelope"]["motion_dials"]["enter_ms"] = enter
    ctx["creative_brief_sha256"] = digest(ctx["creative_brief"])
    data = composition(ctx).model_dump(mode="json")
    for scene in data["motion_plan"]["scenes"]:
        for element in scene["elements"]:
            if element["role"] != "text":
                continue
            start, hold, end = element["beats"]
            start["end_ms"] = start["start_ms"] + accepted
            hold["start_ms"], hold["end_ms"] = start["end_ms"], end["end_ms"] - accepted
            end["start_ms"] = hold["end_ms"]
    validate_gallery_plan(HTMLMotionComposition.model_validate(data), ctx)
    element = next(e for e in data["motion_plan"]["scenes"][0]["elements"] if e["role"] == "text")
    element["beats"][0]["end_ms"] = element["beats"][0]["start_ms"] + rejected
    element["beats"][1]["start_ms"] = element["beats"][0]["end_ms"]
    with pytest.raises(AuthError, match="BRIEF_DRIFT"):
        validate_gallery_plan(HTMLMotionComposition.model_validate(data), ctx)


def test_rehashed_malformed_frozen_schema_is_rejected():
    ctx = context()
    ctx["creative_brief"]["palette"]["roles"]["ink"] = "not-a-color"
    ctx["creative_brief_sha256"] = digest(ctx["creative_brief"])
    with pytest.raises(AuthError, match="BRIEF_INVALID"):
        validate_brief(ctx)


def test_editorial_reel_captures_optional_kit_surface_and_grouped_copy():
    snapshot = context()
    snapshot["video_reel_contract"] = {"version": "motion-video-reel-v5"}
    captured = capture_brief(snapshot, "synthetic-run", "2026-11-30T12:00:00+00:00")
    brief = validate_brief(captured)
    assert brief["palette"]["roles"]["scrim"] == "#244739FF"
    assert "Evite caixas independentes por palavra" in captured["creative_gallery_contract"]["rules"]
    assert "Uma frase pode ocupar um único elemento" in captured["visual_progression_contract"]["rules"]
