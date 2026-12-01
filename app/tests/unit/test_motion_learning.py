from app.services.motion_learning import LEARNING_CONTRACT, learning_enabled, propose_lesson, scope_for_code


def test_propose_lesson_stays_unapplied():
    lesson = propose_lesson(
        source="plan_repair",
        code="MOTION_EDITORIAL_SOUND_ACTION_REQUIRED",
        evidence={"path": "audiovisual.sounds"},
    )
    assert lesson["status"] == "proposed" and lesson["apply"] is False
    assert lesson["scope"] == "plan-repair"
    assert scope_for_code("MOTION_QCR_HEADLINE") == "qcr-local"
    assert learning_enabled({"learning_contract": LEARNING_CONTRACT})
