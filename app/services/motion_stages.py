"""Maestros suffix-chain → lab stages with resume only from verified artifacts."""

from typing import Any, Literal

from app.services.auth import AuthError

StageName = Literal["plan", "implement", "render", "review", "veredito"]

STAGE_CHAIN: tuple[StageName, ...] = ("plan", "implement", "render", "review", "veredito")

STAGE_CONTRACT = {
    "version": "motion-stage-chain-v1",
    "stages": list(STAGE_CHAIN),
    "rules": (
        "Cadeia estável plan→implement→render→review→veredito (suffix Maestros traduzido). "
        "Resume só de estágio com artefato verificado/checkpoint; não retomar run falho cosmético "
        "como se o estágio tivesse passado. Veredito é decisão humana WhatsApp, não gate automático."
    ),
}


def stage_enabled(context: dict[str, Any]) -> bool:
    contract = context.get("stage_chain_contract")
    return bool(contract and contract.get("version") == STAGE_CONTRACT["version"])


def require_prior_stage(completed: set[str], nxt: StageName) -> None:
    index = STAGE_CHAIN.index(nxt)
    required = set(STAGE_CHAIN[:index])
    if not required <= completed:
        raise AuthError("MOTION_STAGE_ORDER_INVALID", 409)
