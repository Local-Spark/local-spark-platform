import base64
import json

import pytest

from app.services.creation_lab_cost_settlement import verified_usage

RATES = {"input_rate": 2500000, "output_rate": 10000000}


def receipt():
    usage = {"input_tokens": 3, "output_tokens": 1}
    raw = json.dumps({"usage": usage, "status": "completed"}).encode()
    return {"provider_request_id": "synthetic", "usage": usage, "raw_response": base64.b64encode(raw).decode()}


def test_verifies_original_meter_and_rounds_up():
    data = receipt()
    assert verified_usage(RATES, data, 18)
    assert not verified_usage(RATES, data, 17)
    data["raw_response_base64"] = data.pop("raw_response")
    assert verified_usage(RATES, data, 18)


@pytest.mark.parametrize(
    "change",
    [
        {"provider_request_id": None},
        {"usage": None},
        {"usage": {"input_tokens": True, "output_tokens": 1}},
        {"raw_response": "broken"},
        {"usage": {"input_tokens": 7, "output_tokens": 0}},
    ],
)
def test_unverifiable_receipts_keep_their_hold(change):
    assert not verified_usage(RATES, {**receipt(), **change}, 18)
