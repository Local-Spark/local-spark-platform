"""Motion instruction snapshots must remain identifiable and format-specific."""

import hashlib
from zipfile import ZipFile

import pytest

import app.services.motion_skills as motion_skills
from app.services.auth import AuthError


@pytest.mark.parametrize(
    ("format", "skill_id", "required_text"),
    [
        ("reel", "instagram-reel-v1", "gravação enviada pelo cliente"),
        ("story_video", "instagram-story-video-v1", "gravação enviada pelo cliente"),
        ("carousel_motion", "instagram-carrossel-motion-v1", "PNG de apoio é opcional"),
    ],
)
def test_resolve_snapshot_for_each_motion_format(format: str, skill_id: str, required_text: str) -> None:
    resolved_id, digest, text = motion_skills.resolve_motion_skill(format)

    assert resolved_id == skill_id
    assert digest == hashlib.sha256(text.encode("utf-8")).hexdigest()
    assert required_text in text
    assert motion_skills.load_motion_skill(skill_id, digest, format) == text


def test_html_reel_skill_preserves_recording_and_old_snapshot() -> None:
    skill_id, digest, instructions = motion_skills.resolve_html_motion_skill("reel")

    assert skill_id == "instagram-reel-video-v26"
    assert digest == "4cad943fe990cfb5e8572ae0b9be2ea1d676425fa24b3edf0b5f30a925a42fff"
    assert digest == hashlib.sha256(instructions.encode("utf-8")).hexdigest()
    assert "cover" in instructions and "1500ms" in instructions
    assert "EDL speech-safe" in instructions
    assert "hold fantasma" in instructions
    assert "settle" in instructions and "enter" in instructions
    old_v13 = motion_skills.load_motion_skill(
        "instagram-reel-v13", motion_skills._SKILLS["instagram-reel-v13"][1], "reel"
    )
    assert "makeGroundedPassage" in old_v13
    old_id, old_digest, old_instructions = motion_skills.resolve_motion_skill("reel")
    assert old_id == "instagram-reel-v1"
    assert old_digest == "4ed6a1307437b492cf423612855645752fda331e206920abfcf155c198271ec7"
    assert motion_skills.load_motion_skill(old_id, old_digest, "reel") == old_instructions


def test_html_skill_rejects_other_formats() -> None:
    with pytest.raises(AuthError, match="MOTION_SKILL_FORMAT_INVALID"):
        motion_skills.resolve_html_motion_skill("story_video", photo=True)
    skill, digest, instructions = motion_skills.resolve_html_motion_skill("story_video")
    assert "EDL speech-safe" in instructions and "tela vertical" in instructions
    assert motion_skills.load_motion_skill(skill, digest, "story_video") == instructions


@pytest.mark.parametrize("format", ["story", "photo", "short_video", "../reel", ""])
def test_resolve_rejects_non_motion_or_unrecognized_formats(format: str) -> None:
    with pytest.raises(AuthError, match="MOTION_SKILL_FORMAT_INVALID"):
        motion_skills.resolve_motion_skill(format)


@pytest.mark.parametrize(
    ("skill_id", "format", "digest"),
    [
        ("../instagram-reel-v1", "reel", "4ed6a1307437b492cf423612855645752fda331e206920abfcf155c198271ec7"),
        ("instagram-reel-v1", "story_video", "4ed6a1307437b492cf423612855645752fda331e206920abfcf155c198271ec7"),
        ("instagram-reel-v1", "reel", "0" * 64),
    ],
)
def test_load_rejects_unknown_id_format_or_hash(skill_id: str, format: str, digest: str) -> None:
    with pytest.raises(AuthError, match="MOTION_SKILL_CHANGED"):
        motion_skills.load_motion_skill(skill_id, digest, format)


def test_load_rejects_missing_or_modified_snapshot(tmp_path, monkeypatch) -> None:
    skill_id, digest, _ = motion_skills.resolve_motion_skill("reel")
    monkeypatch.setattr(motion_skills, "_ASSETS", tmp_path / "test.zip")

    with pytest.raises(AuthError, match="MOTION_SKILL_CHANGED"):
        motion_skills.load_motion_skill(skill_id, digest, "reel")

    with ZipFile(tmp_path / "test.zip", "w") as archive:
        archive.writestr(skill_id + ".md", b"modified")
    with pytest.raises(AuthError, match="MOTION_SKILL_CHANGED"):
        motion_skills.load_motion_skill(skill_id, digest, "reel")


def test_load_rejects_invalid_utf8_even_if_digest_matches(tmp_path, monkeypatch) -> None:
    skill_id = "instagram-reel-v1"
    invalid_bytes = b"\xff"
    digest = hashlib.sha256(invalid_bytes).hexdigest()
    with ZipFile(tmp_path / "test.zip", "w") as archive:
        archive.writestr(skill_id + ".md", invalid_bytes)
    monkeypatch.setattr(motion_skills, "_ASSETS", tmp_path / "test.zip")
    monkeypatch.setattr(motion_skills, "_SKILLS", {skill_id: ("reel", digest)})

    with pytest.raises(AuthError, match="MOTION_SKILL_CHANGED"):
        motion_skills.load_motion_skill(skill_id, digest, "reel")


@pytest.mark.parametrize(
    "skill_id",
    [
        "instagram-reel-v2",
        "instagram-reel-v3",
        "instagram-reel-v4",
        "instagram-reel-v5",
        "instagram-reel-v6",
        "instagram-reel-v7",
        "instagram-reel-v8",
        "instagram-reel-v9",
        "instagram-reel-v10",
        "instagram-reel-v11",
        "instagram-reel-v12",
        "instagram-reel-v13",
        "instagram-reel-video-v16",
        "instagram-reel-video-v17",
        "instagram-reel-video-v18",
        "instagram-reel-video-v19",
    ],
)
def test_html_skill_versions_reject_modified_bytes(tmp_path, monkeypatch, skill_id):
    digest = motion_skills._SKILLS[skill_id][1]
    original = motion_skills.load_motion_skill(skill_id, digest, "reel")
    with ZipFile(tmp_path / "test.zip", "w") as archive:
        archive.writestr(skill_id + ".md", original + "changed")
    monkeypatch.setattr(motion_skills, "_ASSETS", tmp_path / "test.zip")
    with pytest.raises(AuthError, match="MOTION_SKILL_CHANGED"):
        motion_skills.load_motion_skill(skill_id, digest, "reel")


def test_story_video_reaches_planning_with_recording_and_preserves_the_public_boundary():
    from uuid import uuid4

    from pydantic import ValidationError

    from app.schemas.motion_production import MotionRequest, OwnerMotionRequest
    from app.services.motion_video_requests import planned_video_request

    request = dict(operation_id=uuid4(), instruction="Um Story em vídeo", source_asset_id=uuid4(), format="story_video")
    planned = planned_video_request(MotionRequest.model_validate(request))
    assert planned.format == "story_video" and planned.automatic_plan
    with pytest.raises(ValidationError, match="source recording"):
        MotionRequest.model_validate(request | {"source_asset_id": None, "photo_duration_ms": 6000})
    with pytest.raises(ValidationError):
        OwnerMotionRequest.model_validate(request)
