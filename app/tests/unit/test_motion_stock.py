import pytest

from app.schemas.motion_production import HTMLMotionComposition
from app.services.auth import AuthError
from app.services.motion_stock import stock_eligibility, validate_stock
from app.tests.unit.test_motion_editorial import example


def test_eligibility_requires_config_and_budget_and_insufficient_kit():
    assert stock_eligibility({}, configured=False, budget=1) == "stock_not_configured"
    assert stock_eligibility({}, configured=True, budget=0) == "stock_not_configured"
    assert stock_eligibility({}, configured=True, budget=1) == "stock_candidate"
    ctx = {"available_materials": [dict(role="product", kind="image")] * 3}
    assert stock_eligibility(ctx, configured=True, budget=1) == "kit_sufficient"


def stock_example():
    ctx, data = example()
    for scene in data["motion_plan"]["scenes"]:
        scene["elements"][1]["asset_id"] = "assets/stock.jpg"
        scene["scene_record"]["assets"][0]["id"] = "assets/stock.jpg"
    ctx["available_materials"] = [
        dict(
            asset_id="assets/stock.jpg",
            kind="stock_complement",
            provider="fixture",
            provider_id="42",
            license="fixture-license",
            query="atmosphere",
            sha256="a" * 64,
        )
    ]
    for scene in data["motion_plan"]["scenes"]:
        scene["scene_record"]["concept"]["relation"] = "atmosphere"
        for asset in scene["scene_record"]["assets"]:
            if asset["id"] == "assets/stock.jpg":
                asset["role"] = "stock_complement"
    return ctx, data


def test_provenance_and_no_identity():
    ctx, data = stock_example()
    comp = HTMLMotionComposition.model_validate(data)
    validate_stock(comp, ctx)
    validate_stock(comp, {})
    validate_stock(comp.model_copy(update={"motion_plan": None}), ctx)
    ctx["available_materials"][0]["asset_id"] = "assets/unused.jpg"
    validate_stock(comp, ctx)


@pytest.mark.parametrize(
    "change,code",
    [
        ("contract", "POLICY_REQUIRED"),
        ("identity", "IDENTITY_FORBIDDEN"),
        ("evidence", "IDENTITY_FORBIDDEN"),
        ("pin", "PROVENANCE_REQUIRED"),
        ("role", "PROVENANCE_REQUIRED"),
    ],
)
def test_stock_rejections(change, code):
    ctx, data = stock_example()
    if change == "contract":
        ctx.pop("stock_complement_contract")
    elif change == "identity":
        data["motion_plan"]["scenes"][0]["scene_record"]["concept"]["relation"] = "business_evidence"
    elif change == "evidence":
        data["motion_plan"]["edit_plan"][0]["edit_style"] = "evidence"
    elif change == "pin":
        ctx["available_materials"][0].pop("sha256")
    else:
        data["motion_plan"]["scenes"][0]["scene_record"]["assets"][0]["role"] = "plate"
    with pytest.raises(AuthError, match=code):
        validate_stock(HTMLMotionComposition.model_validate(data), ctx)
