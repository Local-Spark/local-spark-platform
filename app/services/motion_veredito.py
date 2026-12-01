"""Veredito A/R/M over the existing WhatsApp piece-decision channel — no separate lab UI."""

from typing import Any, Literal

from app.services.auth import AuthError

VereditoChoice = Literal["A", "R", "M"]

VEREDITO_CONTRACT = {
    "version": "motion-veredito-whatsapp-v1",
    "channel": "whatsapp_content_piece_decision",
    "map": {"A": "approve", "R": "request_changes", "M": "request_changes"},
    "rules": (
        "Veredito Maestros no produto = decisão do titular na peça via WhatsApp/espaço do negócio, "
        "não painel lab separado. A=aprovar (PieceDecision.approve); "
        "R=refazer (request_changes com nota de rejeição/direção); "
        "M=modificar (request_changes com nota do ajuste pontual). "
        "Gates/QCR não certificam aceite criativo. Learning D7 consome R/M com motivo, não A."
    ),
}

VEREDITO_PROMPT = (
    "Veredito da peça: responda A (aprovar), R (refazer com motivo) ou M (modificar: diga o ajuste). "
    "A aprovação não publica sozinha. R e M pedem nota; usam o mesmo Pedir ajuste do seu espaço."
)


def veredito_enabled(context: dict[str, Any]) -> bool:
    contract = context.get("veredito_contract")
    return bool(contract and contract.get("version") == VEREDITO_CONTRACT["version"])


def map_veredito(choice: str) -> tuple[Literal["approve", "request_changes"], VereditoChoice]:
    key = choice.strip().upper()
    if key not in VEREDITO_CONTRACT["map"]:
        raise AuthError("MOTION_VEREDITO_CHOICE_INVALID", 422)
    mapped: Literal["approve", "request_changes"] = VEREDITO_CONTRACT["map"][key]  # type: ignore[assignment]
    return mapped, key  # type: ignore[return-value]


def classify_veredito_note(*, decision: str, note: str | None) -> VereditoChoice:
    """Infer A/R/M from an already-validated PieceDecision for learning receipts."""
    if decision == "approve":
        return "A"
    text = (note or "").strip().lower()
    if any(token in text for token in ("refazer", "do zero", "outra direção", "recomeçar")):
        return "R"
    return "M"


def assert_ready_for_veredito(context: dict[str, Any], grade: float | None = None) -> None:
    """Optional graded QC gate before treating a piece as Veredito-ready (off by default)."""
    from app.services.motion_qc_graded import require_grade

    require_grade(context, grade if grade is not None else context.get("qc_grade"))
