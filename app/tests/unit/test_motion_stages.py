import pytest

from app.services.auth import AuthError
from app.services.motion_stages import STAGE_CHAIN, STAGE_CONTRACT, require_prior_stage, stage_enabled


def test_stage_order_and_contract():
    assert STAGE_CHAIN[0] == "plan" and STAGE_CHAIN[-1] == "veredito"
    require_prior_stage({"plan", "implement"}, "render")
    with pytest.raises(AuthError, match="STAGE_ORDER"):
        require_prior_stage({"plan"}, "render")
    assert stage_enabled({"stage_chain_contract": STAGE_CONTRACT})
