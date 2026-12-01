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
