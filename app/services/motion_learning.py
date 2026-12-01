"""D7 learning proposals from friction — never auto-promotes into skill/kit without auth."""

from __future__ import annotations

from typing import Any, Literal

from app.services.auth import AuthError

LearningScope = Literal["skill", "repertoire", "qcr-local", "gallery-identity", "plan-repair"]

LEARNING_CONTRACT = {
    "version": "motion-learning-d7-v1",
    "rules": (
        "Fricção (gate fail esgotado, direction limit, Veredito R/M com motivo) → proposta de lição "
        "com escopo e evidência. Aplicar só com autorização explícita; nunca generalizar gosto de um "
        "cliente para outros negócios; nunca reescrever kit/identity sem fila de calibração."
    ),
}


def learning_enabled(context: dict[str, Any]) -> bool:
    contract = context.get("learning_contract")
    return bool(contract and contract.get("version") == LEARNING_CONTRACT["version"])


def propose_lesson(
    *,
    source: str,
    code: str,
    evidence: dict[str, Any],
    scope: LearningScope = "plan-repair",
) -> dict[str, Any]:
    if not code or not source:
        raise AuthError("MOTION_LEARNING_PROPOSAL_INVALID", 409)
    return {
        "version": LEARNING_CONTRACT["version"],
        "status": "proposed",
        "source": source,
        "code": code,
        "scope": scope,
        "lesson": f"Fricção {code} em {source}: revisar regra pinada ou teaching antes do próximo run.",
        "evidence": evidence,
        "apply": False,
    }


def scope_for_code(code: str) -> LearningScope:
    if code.startswith("MOTION_QCR_"):
        return "qcr-local"
    if "DIRECTION" in code or "PLAN_REVISION" in code:
        return "skill"
    if code.startswith("MOTION_CREATIVE_BRIEF") or "GALLERY" in code:
        return "gallery-identity"
    if "REPERTOIRE" in code:
        return "repertoire"
    return "plan-repair"


def authorize_lesson(lesson: dict[str, Any], *, authorized: bool, actor_note: str = "") -> dict[str, Any]:
    """Promote a proposed lesson only with explicit authorization — never from the model alone."""
    if lesson.get("status") != "proposed" or lesson.get("apply") is not False:
        raise AuthError("MOTION_LEARNING_PROPOSAL_INVALID", 409)
    if not authorized:
        raise AuthError("MOTION_LEARNING_APPLY_UNAUTHORIZED", 409)
    return {
        **lesson,
        "status": "accepted",
        "apply": True,
        "actor_note": (actor_note or "authorized")[:1000],
    }
