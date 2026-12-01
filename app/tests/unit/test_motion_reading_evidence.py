from types import SimpleNamespace

import pytest

from app.services.auth import AuthError
from app.services.motion_reading_evidence import verify_reading_evidence


def test_verified_measurement_uses_inclusive_frame_window_and_rejects_drift():
    measurement = {"first_frame": 10, "frame_hashes": ["a" * 64] * 64}
    frames = [SimpleNamespace(frame_index=index, sha256="a" * 64) for index in (10, 40, 73)]
    assert verify_reading_evidence(measurement, frames)["continuous_ms"] == 2133
    with pytest.raises(AuthError, match="EVIDENCE_CHANGED"):
        verify_reading_evidence(measurement, frames[:-1])
    frames[1].sha256 = "b" * 64
    with pytest.raises(AuthError, match="EVIDENCE_CHANGED"):
        verify_reading_evidence(measurement, frames)
    with pytest.raises(AuthError, match="EVIDENCE_INVALID"):
        verify_reading_evidence({"first_frame": -1, "frame_hashes": ["invalid"]})
