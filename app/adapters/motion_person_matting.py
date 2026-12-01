"""Local recurrent video matting. Pinned public weights, no runtime downloads."""

import hashlib
import io
import json
import math
import subprocess
import tempfile
from importlib import import_module
from pathlib import Path

from PIL import Image

MODEL_SHA256 = "88d4531297118f595bf2fd60f6f566aec2e559393802d1f436c380f0cbbd2828"
FPS = 15
CELLS = 64


def video_mattes(video: bytes, model_path: str) -> tuple[list[bytes], dict[str, int]]:
    np = import_module("numpy")
    ort = import_module("onnxruntime")

    ort.disable_telemetry_events()
    model = Path(model_path).read_bytes()
    if hashlib.sha256(model).hexdigest() != MODEL_SHA256:
        raise ValueError("MOTION_PERSON_MASK_MODEL_CHANGED")
    options = ort.SessionOptions()
    options.intra_op_num_threads = 2
    session = ort.InferenceSession(model, sess_options=options, providers=["CPUExecutionProvider"])
    recurrent = [np.zeros((1, 1, 1, 1), dtype=np.float32) for _ in range(4)]
    with tempfile.TemporaryDirectory(prefix="motion-matte-") as folder:
        source = Path(folder) / "source.mp4"
        source.write_bytes(video)
        probe = subprocess.run(
            [
                "ffprobe",
                "-v",
                "error",
                "-select_streams",
                "v:0",
                "-show_entries",
                "stream=width,height:format=duration",
                "-of",
                "json",
                str(source),
            ],
            capture_output=True,
            check=True,
            timeout=30,
        )
        metadata = json.loads(probe.stdout)
        stream = metadata["streams"][0]
        duration = float(metadata["format"]["duration"])
        if not 0 < duration <= 60:
            raise ValueError("MOTION_PERSON_MASK_DURATION_INVALID")
        width = 180
        height = max(2, round(width * stream["height"] / stream["width"] / 2) * 2)
        if height > 640:
            raise ValueError("MOTION_PERSON_MASK_DIMENSIONS_INVALID")
        raw = Path(folder) / "frames.rgb"
        subprocess.run(
            [
                "ffmpeg",
                "-nostdin",
                "-v",
                "error",
                "-i",
                str(source),
                "-vf",
                f"fps={FPS},scale={width}:{height}",
                "-frames:v",
                str(math.ceil(duration * FPS)),
                "-pix_fmt",
                "rgb24",
                "-f",
                "rawvideo",
                str(raw),
            ],
            capture_output=True,
            check=True,
            timeout=180,
        )
        size = width * height * 3
        count = raw.stat().st_size // size
        if count < 1 or count > 900 or raw.stat().st_size % size:
            raise ValueError("MOTION_PERSON_MASK_FRAMES_INVALID")
        sheets: list[bytes] = []
        sheet = Image.new("RGBA", (width * 8, height * 8), (0, 0, 0, 0))
        visible_frames = 0
        with raw.open("rb") as frames:
            for index in range(count):
                pixels = np.frombuffer(frames.read(size), dtype=np.uint8).reshape(height, width, 3)
                src = np.transpose(pixels, (2, 0, 1))[None].astype(np.float32) / 255
                _, alpha, *recurrent = session.run(
                    None,
                    {
                        "src": src,
                        **dict(zip(("r1i", "r2i", "r3i", "r4i"), recurrent, strict=True)),
                        "downsample_ratio": np.array([1], dtype=np.float32),
                    },
                )
                values = alpha[0, 0]
                if not np.isfinite(values).all():
                    raise ValueError("MOTION_PERSON_MASK_SUBJECT_MISSING")
                visible_frames += int((values > 0.5).any())
                matte = Image.new("RGBA", (width, height), (0, 0, 0, 0))
                matte.putalpha(Image.fromarray((np.clip(values, 0, 1) * 255).astype(np.uint8)))
                slot = index % CELLS
                sheet.paste(matte, ((slot % 8) * width, (slot // 8) * height))
                if slot == CELLS - 1 or index == count - 1:
                    output = io.BytesIO()
                    sheet.save(output, format="PNG")
                    sheets.append(output.getvalue())
                    sheet = Image.new("RGBA", (width * 8, height * 8), (0, 0, 0, 0))
        if visible_frames / count < 0.8:
            raise ValueError("MOTION_PERSON_MASK_COVERAGE_INSUFFICIENT")
        return sheets, {"fps": FPS, "frame_count": count, "width": width, "height": height, "columns": 8, "rows": 8}
