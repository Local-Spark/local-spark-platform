"""D1 evidence checklist. A model checklist is not deterministic pixel certification."""

from app.schemas.motion_design_review import DESIGN_CHECK_NAMES
from app.schemas.motion_production import MotionReview
from app.services.auth import AuthError
from app.services.motion_protocols import MotionModelRequest

DESIGN_SYSTEM_CONTRACT = {
    "version": "motion-design-system-v1",
    "storyboard_visual_gate": True,
    "rules": (
        "Julgue qualidade pelo pedido e referências visuais fornecidas, não pelas justificativas do builder. "
        "Compare hierarquia, escala tipográfica, aproveitamento do espaço e mudança narrativa observável. "
        "Texto pequeno, cenário vazio ou repetição de layout podem contrariar o pedido mesmo sem erro técnico. "
        "No review_stage storyboard avalie os rasters reais; não alegue escuta nem MP4 decodificado. "
        "No review, preencha design_checks: complement, settle, headline, word_budget, safe_margins, "
        "typography, progression, chrome, icons, seek_determinism. Cite frames atuais reais. "
        "Complement: motion não transcreve fala simultânea: no máximo 3 palavras compartilhadas, nunca "
        "4 consecutivas. Use ASR com tempos da EDL, não suponha escuta. Em kit-kinetic-only, uma linha "
        "cinética pode ser a fala; outras placas não podem duplicá-la. Sem transcript, complement fica "
        "not_applicable; com transcript não permita dispensa. Settle como default; accents no máximo "
        "o dial do brief. Abertura verdadeira, fórmula do brief, até 8 palavras, entra antes de 2s; "
        "até 15 palavras de leitura visíveis por momento. Safe margins do brief a 1080x1920, escaladas "
        "ao output. Fontes/cores do kit, contraste legível; sem emoji, use SVG/asset autorizado. "
        "Chrome igual ao brief, progressão real entre abertura/miolo/CTA. MotionV1/seek determinístico, "
        "sem CSS animation independente do seek. Evidência deve incluir abertura, miolo, fechamento "
        "e vizinhanças de bordas de cenas. Falta de evidência = uncertain/insufficient_evidence, nunca "
        "adequate. Falha observada de direção exige issue direction com tempo; não disfarçar como CSS. "
        "Checklist automático não significa aceite humano nem certificação de áudio."
    ),
}


def validate_design_review(request: MotionModelRequest, review: MotionReview) -> None:
    contract = request.context.get("design_system_contract")
    if contract is None:
        return
    if contract.get("version") != "motion-design-system-v1":
        raise AuthError("MOTION_DESIGN_CONTRACT_INVALID", 409)
    checks = review.design_checks
    if len(checks) != len(DESIGN_CHECK_NAMES) or {c.name for c in checks} != set(DESIGN_CHECK_NAMES):
        raise AuthError("MOTION_DESIGN_CHECKLIST_REQUIRED", 409)
    actual = {(f.ms, f.sha256) for f in request.frames}
    observed: set[int] = set()
    storyboard = request.context.get("review_stage") == "storyboard"
    for check in checks:
        for ref in check.evidence:
            if ref.version != "current" or (ref.at_ms, ref.sha256) not in actual:
                raise AuthError("MOTION_DESIGN_EVIDENCE_INVALID", 409)
            observed.add(ref.at_ms)
        exempt = check.name == "complement" and not request.context.get("transcript")
        # A storyboard can document the absence of icons with frame evidence.
        if check.name == "icons" and (
            review.verdict in {"reject", "needs_revision"} or (storyboard and check.evidence)
        ):
            exempt = True
        if check.status == "not_applicable" and not exempt:
            raise AuthError("MOTION_DESIGN_EXEMPTION_INVALID", 409)
        if check.status in {"pass", "fail"} and not check.evidence:
            raise AuthError("MOTION_DESIGN_EVIDENCE_REQUIRED", 409)
        # A sheet of still images does not establish repeatability across independent seeks.
        deferred = storyboard and check.name == "seek_determinism" and check.status == "uncertain"
        if review.verdict == "adequate" and check.status not in {"pass", "not_applicable"} and not deferred:
            raise AuthError("MOTION_DESIGN_REVISION_REQUIRED", 409)
    if review.verdict != "adequate":
        return
    plan = request.composition.motion_plan if request.composition else None
    if plan is None:
        raise AuthError("MOTION_DESIGN_EVIDENCE_REQUIRED", 409)
    # Review must use supplied frames from all thirds and both sides of every scene boundary.
    duration = plan.duration_ms
    if any(not any(third * duration / 3 <= t < (third + 1) * duration / 3 for t in observed) for third in range(3)):
        raise AuthError("MOTION_DESIGN_EVIDENCE_REQUIRED", 409)
    if storyboard:
        # The same critic may cite the incoming frame under transition continuity.
        observed.update(
            ref.at_ms
            for check in review.temporal_checks
            if check.name == "continuity" and check.status == "pass"
            for ref in check.evidence
            if ref.version == "current" and (ref.at_ms, ref.sha256) in actual
        )
    for scene in plan.scenes[1:]:
        if not (
            any(0 < scene.start_ms - t <= 200 for t in observed)
            and any(0 <= t - scene.start_ms <= 200 for t in observed)
        ):
            raise AuthError("MOTION_DESIGN_EVIDENCE_REQUIRED", 409)
