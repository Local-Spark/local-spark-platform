from types import SimpleNamespace

from app.services.motion_cut_evidence import missing_cut_frames


def test_adds_only_missing_side_of_cut_in_browser_frame_units():
    frames = [SimpleNamespace(ms=t) for t in (4467, 4700, 7833, 7900)]
    assert missing_cut_frames([4480, 7840], frames) == [135]
    assert missing_cut_frames([4480, 7840], [*frames, SimpleNamespace(ms=4500)]) == []
    assert missing_cut_frames([4500], [SimpleNamespace(ms=4500)]) == [134]
