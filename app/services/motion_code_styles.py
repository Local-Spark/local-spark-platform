"""Verified source patterns selected by narrative purpose, never by random rotation."""

import hashlib
import json
from pathlib import Path
from typing import Any

from app.services.auth import AuthError

ROOT = Path(__file__).resolve().parents[1] / "assets/motion_code_styles"


def style_sources(*, implementation: bool) -> dict[str, Any]:
    catalog = json.loads((ROOT / "catalog.json").read_text())
    selected = []
    for style in catalog["styles"]:
        item = {key: style[key] for key in ("id", "slug", "what", "script_beats", "alpha_ok")}
        if implementation:
            # Include executable originals, not just names or descriptions. The
            # builder adapts these to kit fonts, scene duration and our seek(ms).
            for name in ("scene.html", "cfg.json"):
                data = (ROOT / style["id"] / name).read_bytes()
                if hashlib.sha256(data).hexdigest() != style["files"][name]:
                    raise AuthError("MOTION_STYLE_BYTES_CHANGED", 409)
                item[name] = data.decode()
        selected.append(item)
    result = {
        "version": catalog["version"],
        "styles": selected,
        "rules": (
            "Selecione pelo significado de cada cena: S21 abertura/revelação; S11 palavra-chave; "
            "S15 construção de uma ideia; S20 virada; S13 comparação real; S33 convite final. "
            "Não force comparação, número, clique ou confirmação inexistente. "
            "Adapte os algoritmos originais, cfg, paleta e fontes ao kit e seek(ms) absoluto. "
            "Não copie branding/textos de demonstração, não carregue URLs/fontes externas. "
            "Templates são fullscreen (alpha_ok=false), não overlays transparentes prontos. "
            "Preserve o vídeo do cliente e legibilidade; não aplique todos os estilos em toda peça. "
            "Use estados observáveis e explique a seleção no plano. A origem aprovada não aprova a adaptação."
        ),
    }
    if implementation:
        library = (ROOT / "lib.js").read_bytes()
        if hashlib.sha256(library).hexdigest() != catalog["library_sha256"]:
            raise AuthError("MOTION_STYLE_BYTES_CHANGED", 409)
        result["shared_library"] = library.decode()
    return result


def stroke_overlay_example() -> str:
    data = (ROOT / "stroke-overlay.js").read_bytes()
    if hashlib.sha256(data).hexdigest() != "3e6821c2ab43b91c44e3d1829a794829e265eca7a7cbbafb29e87edf6d659a46":
        raise AuthError("MOTION_STYLE_BYTES_CHANGED", 409)
    return data.decode()


def full_style_sources(selected: set[str] | None) -> dict[str, Any]:
    """Planning sees compact choices. Construction sees only styles bound to scenes."""
    catalog = json.loads((ROOT / "full-catalog.json").read_text())
    choices = []
    for style in catalog["styles"]:
        if selected is not None and style["id"] not in selected:
            continue
        item = {key: style[key] for key in ("id", "slug", "what", "script_beats", "uses_real_evidence", "alpha_ok")}
        if selected is not None:
            item["cfg_keys"] = style["cfg_keys"]
            for name, expected in style["files"].items():
                data = (ROOT / style["id"] / name).read_bytes()
                if hashlib.sha256(data).hexdigest() != expected:
                    raise AuthError("MOTION_STYLE_BYTES_CHANGED", 409)
                item[name] = data.decode()
        choices.append(item)
    if selected is not None and len(selected) != len(choices):
        raise AuthError("MOTION_STYLE_NOT_IN_CATALOG", 409)
    result = {
        "version": catalog["version"],
        "styles": choices,
        "rules": "Escolha code_style_id pela função narrativa de cada cena. Use null se o material já "
        "conduz a cena. Adapte ao kit e ao relógio absoluto. Preserve o material e a leitura.",
    }
    if selected is not None and any("scene.html" in item for item in choices):
        if any("../_kit/kit.js" in item["scene.html"] for item in choices):
            kit = (ROOT / "kit.js").read_bytes()
            if hashlib.sha256(kit).hexdigest() != catalog["kit_sha256"]:
                raise AuthError("MOTION_STYLE_BYTES_CHANGED", 409)
            result["shared_kit"] = kit.decode()
        library = (ROOT / "lib.js").read_bytes()
        if hashlib.sha256(library).hexdigest() != json.loads((ROOT / "catalog.json").read_text())["library_sha256"]:
            raise AuthError("MOTION_STYLE_BYTES_CHANGED", 409)
        result["shared_library"] = library.decode()
    return result
