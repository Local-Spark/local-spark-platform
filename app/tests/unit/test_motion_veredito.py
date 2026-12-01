import pytest

from app.services.auth import AuthError
from app.services.motion_veredito import (
    VEREDITO_CONTRACT,
    classify_veredito_note,
    map_veredito,
    veredito_enabled,
)


def test_map_a_r_m_to_piece_decisions():
    assert map_veredito("a") == ("approve", "A")
    assert map_veredito("R") == ("request_changes", "R")
    assert map_veredito(" m ") == ("request_changes", "M")
    with pytest.raises(AuthError, match="VEREDITO_CHOICE"):
        map_veredito("X")


def test_classify_note_and_contract():
    assert classify_veredito_note(decision="approve", note=None) == "A"
    assert classify_veredito_note(decision="request_changes", note="Quero refazer do zero") == "R"
    assert classify_veredito_note(decision="request_changes", note="Logo um pouco menor") == "M"
    assert veredito_enabled({"veredito_contract": VEREDITO_CONTRACT})
    assert not veredito_enabled({})
