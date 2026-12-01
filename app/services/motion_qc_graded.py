"""Optional graded QC — off by default; never posts/completes below min when enabled."""

from typing import Any

from app.services.auth import AuthError

QC_GRADED_CONTRACT = {
    "version": "motion-qc-graded-v1",
    "enabled": False,
    "min_grade": 0.7,
    "rules": (
        "QC graduado opcional (estilo Gemini grade). Desligado por default. "
        "Se enabled=true e budget/credencial explícitos, exige grade >= min_grade antes de "
        "tratar a peça como pronta para Veredito. Não substitui gates determinísticos nem aceite humano."
    ),
}


def graded_enabled(context: dict[str, Any]) -> bool:
    contract = context.get("qc_graded_contract")
    return bool(
        contract and contract.get("version") == QC_GRADED_CONTRACT["version"] and contract.get("enabled") is True
    )


def require_grade(context: dict[str, Any], grade: float | None) -> None:
    if not graded_enabled(context):
        return
    minimum = float(context["qc_graded_contract"].get("min_grade", 0.7))
    if grade is None or grade < minimum:
        raise AuthError("MOTION_QC_GRADE_REQUIRED", 409)
