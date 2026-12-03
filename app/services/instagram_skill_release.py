"""Read immutable editorial instructions distributed by meu-braco-direito-skills."""

import hashlib
import json
from pathlib import Path
from zipfile import BadZipFile, ZipFile

RELEASE = Path(__file__).resolve().parents[1] / "assets" / "instagram-skills.zip"


def load_registry() -> dict:
    if hashlib.sha256(RELEASE.read_bytes()).hexdigest() != RELEASE.with_suffix(".sha256").read_text().strip():
        raise ValueError("Skill release checksum mismatch")
    with ZipFile(RELEASE) as archive:
        return json.loads(archive.read("registry.json"))


REGISTRY = load_registry()
SKILLS = {name: tuple(value) for name, value in REGISTRY["skills"].items()}
CURRENT = REGISTRY["current"]


def read_skill(archive_path: Path, name: str) -> bytes:
    try:
        with ZipFile(archive_path) as archive:
            return archive.read(name + ".md")
    except (BadZipFile, KeyError) as error:
        raise ValueError("Invalid skill release") from error
