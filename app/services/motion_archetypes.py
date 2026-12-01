"""D2 Café direction within one kit identity; no external calls or invented claims."""

import re
import unicodedata
from typing import Any

ARCHETYPES = {
    "soft-pause": {"status": "ACTIVE", "headline_formula": "calm-claim", "curve": "convite → clima → detalhe → CTA"},
    "warm-ritual": {"status": "ACTIVE", "headline_formula": "soft-invite", "curve": "ação → detalhe → re-hook → CTA"},
    "soft-curiosity": {
        "status": "ACTIVE",
        "headline_formula": "curiosity-gap",
        "curve": "gap → pista → revelação → close",
    },
    "small-list": {
        "status": "promo-only",
        "headline_formula": "number-promise",
        "curve": "N → 1 → re-hook → 2/3 → CTA",
    },
}
SPINE = {
    "version": "short-retention-spine-v1",
    "plant_end_fraction": 0.2,
    "rehook_window": [0.4, 0.6],
    "close_start_fraction": 2 / 3,
    "rules": "Plant até ~2s; re-hook com nova informação entre 40–60%; payoff e CTA suave no terço final. "
    "Não esticar fala.",
}


def resolve_archetype(instruction: str, previous: str | None, *, promo: bool = False) -> dict[str, Any]:
    text = "".join(c for c in unicodedata.normalize("NFKD", instruction.lower()) if not unicodedata.combining(c))
    if promo:
        selected = "small-list" if re.search(r"\b(lista|motivos|opcoes|oferecemos)\b", text) else "soft-curiosity"
        return {"hook_archetype": selected, "headline_formula": ARCHETYPES[selected]["headline_formula"]}
    selected = (
        "warm-ritual"
        if re.search(r"\b(preparo|preparar|ritual|moagem|coado)\b", text)
        else "soft-curiosity"
        if re.search(r"\b(segredo|descobrir|curiosidade|descubra)\b", text)
        else "soft-pause"
    )
    if selected == previous:
        active = [key for key, value in ARCHETYPES.items() if value["status"] == "ACTIVE"]
        selected = active[(active.index(selected) + 1) % len(active)]
    return {"hook_archetype": selected, "headline_formula": ARCHETYPES[selected]["headline_formula"]}
