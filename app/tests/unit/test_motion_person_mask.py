"""B5 person matte contract, local adapter and seek wrapper (synthetic only)."""

import hashlib
from contextlib import asynccontextmanager
from dataclasses import replace
from io import BytesIO
from types import SimpleNamespace
from unittest.mock import AsyncMock
from uuid import uuid4

import pytest
from PIL import Image

from app.adapters.motion_html_renderer import RenderAsset
from app.schemas.motion_production import HTMLMotionComposition
from app.services.auth import AuthError
from app.services.motion_editorial import verify_editorial
from app.services.motion_person_mask import (
    MATTE_ASSET,
    PERSON_MASK_CONTRACT,
    RUNTIME_SHA256,
    person_mask_ready,
    person_mask_scene_init,
    validate_person_mask,
)
from app.services.motion_person_mask_execution import MotionPersonMask, extract_source_frame, local_ellipse_matte
from app.tests.unit.test_motion_editorial import ASSETS, example
from app.tests.unit.test_motion_video_capabilities import prepared as base_prepared


def frame_png(size=(64, 96)) -> bytes:
    image = Image.new("RGB", size, (120, 80, 40))
    buffer = BytesIO()
    image.save(buffer, format="PNG")
    return buffer.getvalue()


def ready_context(ctx):
    matte = local_ellipse_matte(frame_png())
    ctx = {
        **ctx,
        "person_mask_status": "ready",
        "available_materials": [
            {
                "asset_id": MATTE_ASSET,
                "kind": "person_matte",
                "role": "person_matte",
                "adapter": PERSON_MASK_CONTRACT["adapter"],
                "sha256": hashlib.sha256(matte).hexdigest(),
            }
        ],
    }
    return ctx, matte


def m02_plan(data):
    data = {
        **data,
        "motion_plan": {
            **data["motion_plan"],
            "edit_plan": [dict(beat) for beat in data["motion_plan"]["edit_plan"]],
            "scenes": [dict(scene) for scene in data["motion_plan"]["scenes"]],
        },
    }
    beat = data["motion_plan"]["edit_plan"][1]
    scene = data["motion_plan"]["scenes"][1]
    beat["format"] = "M02"
    scene["scene_record"] = {
        **scene["scene_record"],
        "concept": {
            **scene["scene_record"]["concept"],
            "format": "M02",
            "protected_region": {"x": 0.2, "y": 0.1, "width": 0.6, "height": 0.8},
        },
        "assets": [
            *scene["scene_record"]["assets"],
            {"id": MATTE_ASSET, "kind": "image", "role": "person_matte"},
        ],
    }
    scene["video_layout"] = {
        **scene["video_layout"],
        "mode": "cover",
        "design": {
            "version": "video-design-v2",
            "viewport": {"x": 0, "y": 0, "width": 1, "height": 1},
            "layers": [
                {
                    "element_id": f"{scene['id']}-image",
                    "box": {"x": 0, "y": 0, "width": 1, "height": 1},
                    "z_index": 0,
                    "shape": "rectangle",
                    "color": "#244739",
                }
            ],
            "transition_reason": "World behind subject",
        },
    }
    return HTMLMotionComposition.model_validate(data)


def restore_session(service, saved):
    from types import MethodType

    from app.services.motion_effects import MotionEffects

    service.effects.read_response = MethodType(MotionEffects.read_response, service.effects)

    @asynccontextmanager
    async def transaction(*args):
        yield SimpleNamespace(
            execute=AsyncMock(return_value=SimpleNamespace(mappings=lambda: SimpleNamespace(one_or_none=lambda: saved)))
        )

    service.effects.requests.database = SimpleNamespace(transaction=transaction)


def service(enabled=True, reserve=0, budget=0):
    effects = SimpleNamespace(
        requests=SimpleNamespace(
            settings=SimpleNamespace(
                motion_person_mask_execution_enabled=enabled,
                motion_person_mask_reservation_usd_micros=reserve,
                motion_person_mask_budget_usd_micros=budget,
            ),
            database=SimpleNamespace(transaction=AsyncMock()),
        ),
        capacity=AsyncMock(return_value=True),
        claim=AsyncMock(),
        received=AsyncMock(),
        payloads=SimpleNamespace(open=AsyncMock()),
    )
    row = {k: uuid4() for k in ("operation_id", "id", "tenant_id", "business_id", "actor_id")}
    return MotionPersonMask(effects), row


def test_local_ellipse_matte_is_transparent_png_with_soft_subject():
    matte = local_ellipse_matte(frame_png())
    with Image.open(BytesIO(matte)) as image:
        assert image.mode == "RGBA"
        assert image.getpixel((32, 40))[3] > 200
        assert image.getpixel((0, 0))[3] == 0
    resized = local_ellipse_matte(frame_png(), width=32, height=48)
    with Image.open(BytesIO(resized)) as image:
        assert image.size == (32, 48)


def test_m02_requires_ready_matte_world_and_region():
    ctx, data = example()
    ready, _ = ready_context(ctx)
    assert person_mask_ready(ready)
    validate_person_mask(m02_plan(data), ready)
    validate_person_mask(m02_plan(data), {**ready, "person_mask_contract": None})
    no_edit = m02_plan(data).model_dump(mode="json")
    no_edit["motion_plan"]["scenes"][1]["video_layout"]["edit"] = None
    validate_person_mask(HTMLMotionComposition.model_validate(no_edit), ready)
    with pytest.raises(AuthError, match="PERSON_MASK_REQUIRED"):
        validate_person_mask(m02_plan(data), ctx)
    assert verify_editorial(m02_plan(data), ready, ASSETS | {MATTE_ASSET}) == ()
    with pytest.raises(AuthError, match="EDIT_PLAN_INVALID"):
        verify_editorial(m02_plan(data), ctx, ASSETS | {MATTE_ASSET})


@pytest.mark.parametrize(
    "change,code",
    [
        ("contract", "CONTRACT_INVALID"),
        ("layout", "LAYOUT_INVALID"),
        ("world", "WORLD_REQUIRED"),
        ("region", "REGION_REQUIRED"),
        ("asset", "ASSET_REQUIRED"),
        ("crop", "CROP_UNSAFE"),
        ("pan", "CROP_UNSAFE"),
    ],
)
def test_m02_invariants_fail_closed(change, code):
    ctx, data = example()
    ready, _ = ready_context(ctx)
    if change == "contract":
        ready = {**ready, "person_mask_contract": {"version": "other"}}
        with pytest.raises(AuthError, match=code):
            validate_person_mask(m02_plan(data), ready)
        return
    plan = m02_plan(data).model_dump(mode="json")
    scene = plan["motion_plan"]["scenes"][1]
    if change == "layout":
        scene["video_layout"]["mode"] = "pip"
    elif change == "world":
        scene["video_layout"]["design"]["layers"][0]["box"] = {"x": 0.1, "y": 0.1, "width": 0.8, "height": 0.8}
    elif change == "region":
        scene["scene_record"]["concept"]["protected_region"] = {"x": 0.8, "y": 0.8, "width": 0.4, "height": 0.4}
    elif change == "asset":
        scene["scene_record"]["assets"] = [a for a in scene["scene_record"]["assets"] if a["id"] != MATTE_ASSET]
    elif change == "pan":
        scene["video_layout"]["edit"]["crop_from"] = {"scale": 1.2, "x": 0.15, "y": 0.0}
    else:
        scene["scene_record"]["concept"]["protected_region"] = {"x": 0.05, "y": 0.1, "width": 0.3, "height": 0.8}
        scene["video_layout"]["edit"]["crop_from"] = {"scale": 1.35, "x": 0.175, "y": 0.0}
    with pytest.raises(AuthError, match=code):
        validate_person_mask(HTMLMotionComposition.model_validate(plan), ready)


def test_extract_source_frame_writes_png(monkeypatch):
    from pathlib import Path

    def run(cmd, check, capture_output):
        Path(cmd[-1]).write_bytes(frame_png())
        return SimpleNamespace(returncode=0)

    monkeypatch.setattr("app.services.motion_person_mask_execution.subprocess.run", run)
    assert extract_source_frame(b"fake-mp4").startswith(b"\x89PNG")


def test_scene_init_wraps_only_when_ready(monkeypatch):
    ctx, data = example()
    ready, _ = ready_context(ctx)
    wrapped = person_mask_scene_init(m02_plan(data), ready, "window.seek=async t=>{};")
    assert "installPersonMaskV1" in wrapped and MATTE_ASSET in wrapped
    assert person_mask_scene_init(m02_plan(data), ctx, "original") == "original"
    assert validate_person_mask(HTMLMotionComposition.model_validate({**data, "motion_plan": None}), ready) is None
    from app.services import motion_person_mask as module

    monkeypatch.setattr(module, "RUNTIME", SimpleNamespace(read_bytes=lambda: b"changed"))
    with pytest.raises(AuthError, match="RUNTIME_CHANGED"):
        person_mask_scene_init(m02_plan(data), ready, "original")


async def test_prepare_attaches_matte_without_network(monkeypatch):
    ctx, _ = example()
    source = RenderAsset("assets/source.mp4", "video/mp4", b"fake-mp4", hashlib.sha256(b"fake-mp4").hexdigest())
    prepared = base_prepared({**ctx, "person_mask_contract": PERSON_MASK_CONTRACT})
    prepared = replace(
        prepared,
        assets=(*prepared.assets, source),
        context={**prepared.context, **ctx, "person_mask_contract": PERSON_MASK_CONTRACT},
    )
    mask, row = service(enabled=True, reserve=0, budget=0)
    monkeypatch.setattr(
        "app.services.motion_person_mask_execution.extract_source_frame", lambda data, at_ms=1000: frame_png()
    )
    prepared.context["person_mask_contract"] = {**PERSON_MASK_CONTRACT, "adapter": "local-ellipse-v1"}
    out = await mask.prepare(row, uuid4(), prepared)
    assert out.context["person_mask_status"] == "ready"
    assert any(a.id == MATTE_ASSET for a in out.assets)
    mask.effects.claim.assert_awaited()
    saved = mask.effects.received.await_args.args[3]
    mask.effects.payloads.open.return_value = saved
    restore_session(mask, {"state": "received", "response_ciphertext": "sealed"})
    restored = await mask.prepare(row, uuid4(), prepared, restore=True)
    assert restored.context["person_mask_status"] == "ready"
    saved["sha256"] = "0" * 64
    with pytest.raises(AuthError, match="BYTES_CHANGED"):
        await mask.prepare(row, uuid4(), prepared, restore=True)


@pytest.mark.parametrize(
    "state",
    ["legacy", "bad_contract", "disabled", "budget", "cap", "source", "failed", "missing", "uncertain"],
)
async def test_gates_and_restore_never_dispatch_again(monkeypatch, state):
    ctx, _ = example()
    prepared = base_prepared({**ctx, "person_mask_contract": PERSON_MASK_CONTRACT})
    source = RenderAsset("assets/source.mp4", "video/mp4", b"fake", hashlib.sha256(b"fake").hexdigest())
    prepared = replace(prepared, assets=(source,), context={**prepared.context, **ctx})
    mask, row = service(enabled=True, reserve=5, budget=10)
    if state == "legacy":
        prepared.context.pop("person_mask_contract")
    elif state == "bad_contract":
        prepared.context["person_mask_contract"] = {"version": "other"}
    elif state == "disabled":
        mask.effects.requests.settings.motion_person_mask_execution_enabled = False
    elif state == "budget":
        mask.effects.requests.settings.motion_person_mask_budget_usd_micros = 1
    elif state == "cap":
        mask.effects.capacity.return_value = False
    elif state == "source":
        prepared = replace(prepared, assets=())
    elif state == "failed":
        prepared.context["person_mask_contract"] = {**PERSON_MASK_CONTRACT, "adapter": "local-ellipse-v1"}
        monkeypatch.setattr(
            "app.services.motion_person_mask_execution.extract_source_frame",
            lambda *a, **k: (_ for _ in ()).throw(OSError("no ffmpeg")),
        )
    elif state == "missing":
        restore_session(mask, None)
    else:
        restore_session(mask, {"state": "claimed", "response_ciphertext": None})
    if state == "bad_contract":
        with pytest.raises(AuthError, match="CONTRACT_INVALID"):
            await mask.prepare(row, uuid4(), prepared)
    elif state == "uncertain":
        with pytest.raises(AuthError, match="OUTCOME_UNCERTAIN"):
            await mask.prepare(row, uuid4(), prepared, restore=True)
    else:
        out = await mask.prepare(row, uuid4(), prepared, restore=state == "missing")
        if state == "legacy":
            assert "person_mask_status" not in out.context
        elif state == "failed":
            assert out.context["person_mask_status"] == "person_mask_failed"
            mask.effects.claim.assert_awaited()
        elif state != "missing":
            assert out.context["person_mask_status"].startswith("person_mask_")
            if state not in {"failed"}:
                mask.effects.claim.assert_not_awaited()


def test_runtime_sha_matches_checked_in_file():
    from pathlib import Path

    assert hashlib.sha256(Path("app/assets/motion_video/person-mask-v1.js").read_bytes()).hexdigest() == RUNTIME_SHA256
