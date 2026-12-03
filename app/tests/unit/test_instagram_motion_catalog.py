import hashlib
import json
from zipfile import ZipFile

import pytest

from app.services import instagram_skill_release, motion_gallery
from app.services.auth import AuthError
from app.services.motion_code_styles import full_style_sources
from app.services.motion_skills import load_motion_skill
from app.services.visual_skills import load_visual_skill


def test_complete_reference_gallery_can_supply_the_chosen_film_and_frames():
    profiles = json.loads((motion_gallery.REFERENCE_ROOT / "profiles.json").read_text())
    assert len(profiles) == 21
    for name, reference in profiles.items():
        assert motion_gallery.choose_reference(name) == reference
        assert motion_gallery.reference_media(reference).startswith(b"\xff\xd8")
        assert b"ftyp" in motion_gallery.reference_media(reference, video=True)[:12]
        assert reference["metrics"]["status"] == "measured"
    assert motion_gallery.choose_reference("contagem regressiva, uma palavra por batida")["slug"] == "cartaz-gritado"


def test_style_planner_sees_the_index_and_builder_only_the_requested_sources():
    menu = full_style_sources(None)
    ids = {entry["id"] for entry in menu["styles"]}
    assert len(ids) == 65 and not (ids & {"S08", "S09", "S10", "S28", "S38"})
    assert all("scene.html" not in entry and "cfg.json" not in entry for entry in menu["styles"])
    assert full_style_sources(set())["styles"] == []
    with pytest.raises(AuthError, match="MOTION_STYLE_NOT_IN_CATALOG"):
        full_style_sources({"S08"})
    for identifier in ids:
        source, = full_style_sources({identifier})["styles"]
        assert source["id"] == identifier
        assert "seek" in source["scene.html"] and isinstance(json.loads(source["cfg.json"]), dict)


def test_every_retained_skill_loads_with_its_original_digest():
    for name, (kind, digest) in instagram_skill_release.SKILLS.items():
        loader = load_visual_skill if kind in {"photo", "story"} else load_motion_skill
        assert hashlib.sha256(loader(name, digest, kind).encode()).hexdigest() == digest


def test_corrupt_and_missing_release_entries_fail_closed(tmp_path):
    archive = tmp_path / "skills.zip"
    with ZipFile(archive, "w"):
        pass
    with pytest.raises(ValueError, match="Invalid skill release"):
        instagram_skill_release.read_skill(archive, "absent")
    archive.write_bytes(b"broken")
    with pytest.raises(ValueError, match="Invalid skill release"):
        instagram_skill_release.read_skill(archive, "absent")
    with pytest.raises(AuthError):
        motion_gallery.reference_media({"slug": "../other"})
