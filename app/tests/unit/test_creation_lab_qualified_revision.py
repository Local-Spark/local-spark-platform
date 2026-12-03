from types import SimpleNamespace
from unittest.mock import Mock
from uuid import uuid4

import pytest

from app.services.auth import AuthError
from app.services.creation_lab_motion_resume import request_resume


@pytest.mark.asyncio
async def test_qualified_revision_cannot_be_replayed_on_another_run():
    source = uuid4()
    context = Mock()
    context.open.return_value = {"qualified_revision": {"run": str(uuid4()), "source": str(source)}}
    requests = SimpleNamespace(run_id=uuid4(), context=context)
    with pytest.raises(AuthError, match="CREATION_LAB_RECOVERY_INELIGIBLE"):
        await request_resume(requests, uuid4(), source, uuid4(), qualified_receipt="sealed")


def test_only_an_uncertain_repeatability_check_can_request_the_recapture_evidence():
    from app.services.creation_lab_motion_resume import needs_repeatability_evidence

    review = {"verdict": "insufficient_evidence", "issues": [], "design_checks": [
        {"name": "seek_determinism", "status": "uncertain"}, {"name": "headline", "status": "pass"},
    ]}
    assert needs_repeatability_evidence({"review": review})
    review["design_checks"][1]["status"] = "fail"
    assert not needs_repeatability_evidence({"review": review})
    review["design_checks"][1]["status"] = "uncertain"
    assert not needs_repeatability_evidence({"review": review})
