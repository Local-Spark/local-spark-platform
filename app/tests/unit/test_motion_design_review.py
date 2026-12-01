"""D1 cannot certify a checklist without actual frames or silently waive complement."""

from dataclasses import replace

import pytest

from app.schemas.motion_design_review import DESIGN_CHECK_NAMES
from app.schemas.motion_production import MotionReview
from app.services.auth import AuthError
from app.services.motion_design_review import DESIGN_SYSTEM_CONTRACT, validate_design_review
from app.tests.unit.test_motion_ai import frame, request, review_data
from app.tests.unit.test_motion_video_capabilities import artifact


def example():
    frames = tuple(frame(t) for t in (0, 2000, 2900, 3000, 4000, 5900))
    refs = [{"version": "current", "at_ms": f.ms, "sha256": f.sha256} for f in frames]
    data = review_data(current=frames[0])
    data["design_checks"] = [
        dict(name=n, status="pass", observation="Measured frames", evidence=refs) for n in DESIGN_CHECK_NAMES
    ]
    job = replace(
        request(), context={"design_system_contract": DESIGN_SYSTEM_CONTRACT}, composition=artifact(), frames=frames
    )
    return job, data


def test_legacy_and_complete_evidence_and_no_transcript_exemption():
    job, data = example()
    validate_design_review(replace(job, context={}), MotionReview.model_validate(review_data()))
    validate_design_review(job, MotionReview.model_validate(data))
    data["design_checks"][0].update(status="not_applicable", evidence=[])
    validate_design_review(job, MotionReview.model_validate(data))
    data["verdict"] = "reject"
    validate_design_review(job, MotionReview.model_validate(data))


@pytest.mark.parametrize(
    "change,code",
    [
        ("contract", "CONTRACT_INVALID"),
        ("missing", "CHECKLIST_REQUIRED"),
        ("duplicate", "CHECKLIST_REQUIRED"),
        ("foreign", "EVIDENCE_INVALID"),
        ("hash", "EVIDENCE_INVALID"),
        ("waive", "EXEMPTION_INVALID"),
        ("speech", "EXEMPTION_INVALID"),
        ("empty", "EVIDENCE_REQUIRED"),
        ("uncertain", "REVISION_REQUIRED"),
        ("no_plan", "EVIDENCE_REQUIRED"),
        ("no_composition", "EVIDENCE_REQUIRED"),
        ("thirds", "EVIDENCE_REQUIRED"),
        ("boundary", "EVIDENCE_REQUIRED"),
    ],
)
def test_no_false_adequate(change, code):
    job, data = example()
    checks = data["design_checks"]
    if change == "contract":
        job = replace(job, context={"design_system_contract": {"version": "unknown"}})
    elif change == "missing":
        checks.pop()
    elif change == "duplicate":
        checks[-1]["name"] = checks[0]["name"]
    elif change in ("foreign", "hash"):
        checks[0]["evidence"] = [
            dict(checks[0]["evidence"][0], **({"version": "source"} if change == "foreign" else {"sha256": "a" * 64}))
        ]
    elif change == "waive":
        checks[1]["status"] = "not_applicable"
    elif change == "speech":
        checks[0]["status"] = "not_applicable"
        job = replace(job, context={**job.context, "transcript": {"text": "Known speech"}})
    elif change == "empty":
        checks[0]["evidence"] = []
    elif change == "uncertain":
        checks[0]["status"] = "uncertain"
    elif change == "no_plan":
        job = replace(job, composition=job.composition.model_copy(update={"motion_plan": None}))
    elif change == "no_composition":
        job = replace(job, composition=None)
    elif change == "thirds":
        for check in checks:
            check["evidence"] = check["evidence"][:1]
    else:
        for check in checks:
            check["evidence"] = [r for r in check["evidence"] if r["at_ms"] not in (2900, 3000)]
    with pytest.raises(AuthError, match=code):
        validate_design_review(job, MotionReview.model_validate(data))


@pytest.mark.parametrize("verdict", ["reject", "needs_revision", "adequate"])
def test_absent_icons_in_negative_review_cannot_certify_approval(verdict):
    job, data = example()
    if verdict == "needs_revision":
        data.update(review_data(current=job.frames[0], revise=True))
    data["verdict"] = verdict
    icon = next(check for check in data["design_checks"] if check["name"] == "icons")
    icon.update(status="not_applicable", observation="No added icons in the supplied frames")
    review = MotionReview.model_validate(data)
    if verdict == "adequate":
        with pytest.raises(AuthError, match="EXEMPTION_INVALID"):
            validate_design_review(job, review)
    else:
        validate_design_review(job, review)


def test_storyboard_replan_prompt_uses_selected_issue():
    from app.tests.unit.test_motion_ai import provider

    job = request()
    gap = {"at_ms": 5600, "problem": "Cup occluded", "correction": "Align photo to divider"}
    job = replace(job, context={**job.context, "direction_feedback": {"primary_gap": gap}})
    assert "5600ms: Cup occluded → Align photo to divider" in provider().build_request(job)["instructions"]


def test_storyboard_uses_continuity_evidence_and_defers_repeatability():
    job, data = example()
    job = replace(job, context={**job.context, "review_stage": "storyboard"})
    checks = {c["name"]: c for c in data["design_checks"]}
    incoming = next(ref for ref in checks["icons"]["evidence"] if ref["at_ms"] == 3000)
    for check in checks.values():
        check["evidence"] = [r for r in check["evidence"] if r != incoming]
    checks["icons"]["status"] = "not_applicable"
    checks["seek_determinism"]["status"] = "uncertain"
    continuity = dict(
        name="continuity",
        status="pass",
        observation="Incoming frame",
        event_ids=[],
        evidence=[incoming],
        issue_indices=[],
    )
    data["temporal_checks"] = [continuity]
    validate_design_review(job, MotionReview.model_validate(data))
    continuity["evidence"] = []
    with pytest.raises(AuthError, match="EVIDENCE_REQUIRED"):
        validate_design_review(job, MotionReview.model_validate(data))
    checks["seek_determinism"]["status"] = "fail"
    with pytest.raises(AuthError, match="REVISION_REQUIRED"):
        validate_design_review(job, MotionReview.model_validate(data))
