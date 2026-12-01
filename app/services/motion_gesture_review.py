"""Review planned graphic changes in their own region on verified renderer samples."""

import base64
import hashlib
import io
from typing import Any

from PIL import Image, ImageOps

from app.adapters.motion_html_renderer import RenderedFrame
from app.schemas.motion_production import HTMLMotionComposition

GESTURE_VERSION = "scene-gesture-v1"
DIRECTION = (
    "Escolha um gesto visual ligado ao assunto quando ajudar a mensagem. Descreva em purpose e coordination "
    "o que conduz o olhar, onde nasce, o que revela e como se resolve entre cenas. Registre nos beats a trajetória "
    "e os estados; ligue o elemento à caixa do design. Diferencie a batida principal das pausas e do CTA. "
    "Verifique se o material realmente mostra o produto mencionado. Sem quota de animações."
)
BUILD = (
    "Implemente os beats da direção como camadas locais sobre o material. Use a caixa planejada, o tempo "
    "absoluto e as cores da marca. Para o traço SVG use uma camada graphic dedicada "
    "acima do vídeo com shape ellipse ou bar. Passe seu ID, curva no viewBox 0..100, cor, largura e tempos. "
    "Adapte somente o mecanismo necessário. Preserve a região protegida e o tempo de leitura."
)
CRITIQUE = (
    "Compare os recortes do mesmo elemento no tempo, o quadro completo e a fonte. Verifique se o gesto prometido "
    "conduz o olhar. Movimento da câmera ou do sujeito não comprova animação do elemento. Evidência incompleta "
    "é incerteza. Para defeito visível, localize elemento, região e intervalo e indique repair_kind implementation "
    "se o plano já resolve o gesto, ou direction se ele não serve à mensagem."
)


def planned_gestures(composition: HTMLMotionComposition):
    plan = composition.motion_plan
    if not plan:
        return []
    candidates = []
    for scene in plan.scenes:
        design = scene.video_layout.design if scene.video_layout else None
        if design is None:
            continue
        layers = {layer.element_id: layer.box for layer in design.layers}
        motions = [
            (element, beat)
            for element in scene.elements
            if element.role in {"graphic", "text"} and element.id in layers
            for beat in element.beats
            if beat.phase != "hold" and beat.start_state != beat.end_state
        ]
        if motions:
            element, beat = min(motions, key=lambda item: (item[0].role != "graphic", item[1].phase != "transform"))
            candidates.append((scene, element, beat, layers[element.id]))
    if len(candidates) > 3:
        candidates = [candidates[0], candidates[len(candidates) // 2], candidates[-1]]
    return candidates


def gesture_indices(composition: HTMLMotionComposition):
    for _, _, beat, _ in planned_gestures(composition):
        first = (beat.start_ms * 30 + 999) // 1000
        last = ((beat.end_ms - 1) * 30) // 1000
        if last > first:
            yield sorted({first, (first + last) // 2, last})


def gesture_strips(composition: HTMLMotionComposition, frames: tuple[RenderedFrame, ...]) -> list[dict[str, Any]]:
    strips = []
    for scene, element, beat, box in planned_gestures(composition):
        # Only pixels from within the planned interval can support this observation.
        samples = {frame.ms: frame for frame in frames if beat.start_ms <= frame.ms <= beat.end_ms}
        times = sorted(samples)
        item: dict[str, Any] = {
            "scene": scene.id,
            "element": element.id,
            "box": box.model_dump(),
            "interval_ms": [beat.start_ms, beat.end_ms],
            "promised": [beat.start_state, beat.trajectory, beat.end_state],
            "samples": [],
        }
        if len(times) >= 2:
            selected = sorted({times[0], times[len(times) // 2], times[-1]})
            strip = Image.new("RGB", (160 * len(selected), 160))
            for i, ms in enumerate(selected):
                f = samples[ms]
                if hashlib.sha256(f.png).hexdigest() != f.sha256:
                    raise ValueError("MOTION_AI_EVIDENCE_INVALID")
                with Image.open(io.BytesIO(f.png)) as im:
                    w, h = im.size
                    x, y = min(w - 1, int(w * box.x)), min(h - 1, int(h * box.y))
                    crop = im.crop(
                        (x, y, max(x + 1, round(w * (box.x + box.width))), max(y + 1, round(h * (box.y + box.height))))
                    )
                    strip.paste(ImageOps.pad(crop.convert("RGB"), (160, 160)), (160 * i, 0))
                item["samples"].append({"ms": ms, "frame_sha256": f.sha256})
            buf = io.BytesIO()
            strip.save(buf, format="JPEG", quality=85)
            item["jpeg"] = base64.b64encode(buf.getvalue()).decode("ascii")
        strips.append(item)
    return strips
