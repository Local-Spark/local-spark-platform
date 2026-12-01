# Inventário fechado Maestros → lab (2026-11-26)

## Por que ainda sobrou coisa depois dos “14”

Os **14** ([process-gaps-14](motion-maestros-process-gaps-14-2026-11-26.md)) foram o
buraco que a conversa listou (Gauntlet pré-peça, critic, trecho, Veredito mapa,
Capricho docs, D7 stub, identity, edit/M01–M05, stages, samples, sound, subs,
stock). **Não** eram o checklist completo do
[fluxo-completo](motion-maestros-fluxo-completo-extracao-2026-11-25.md) §8.

Este arquivo é o **inventário fechado** do que ainda faz sentido no produto.
Depois disto, o que sobra é só: (a) madureza/aceitação Café, (b) Veredito WA
ponta a ponta (adiado), (c) Programa C / explicitamente fora.

## Decisões do titular (26/11)

- **Veredito WhatsApp ponta a ponta:** depois, quando houver integração WA.
  Mapa A/R/M + `motion_veredito` permanecem; sem diálogo WA nesta leva.
- **Resto in-scope:** documentar + implementar agora.
- Capricho continua docs/CI, não feature.

## Já no código (checklist §8 desatualizado — não reimplementar)

| Item | Onde |
|---|---|
| Brief 1 identity / peça | gallery `resolve_brief` + `MOTION_CREATIVE_IDENTITY_REQUIRED` |
| Scene-record + edit_plan + pacing + M01–M05 + operation | `motion_editorial` |
| Progressão terços / estados | `motion_progression` |
| Cover / anti-colagem / occupancy | Programa A / video capabilities |
| Safe margins no chrome + QCR DOM | gallery chrome + `motion_inspection` |
| Gauntlet gap#1 + teto S | direction-loop-v2 |
| Correção por trecho | `motion_corrections` + gallery |
| Repair/replan plano | `motion_plan_repair` |
| ASR / EDL speech-safe / SFX ação / music+duck | speech + video audio + editorial sound |
| Samples adaptativos + issues `t_ms` | inspection + review |
| Stock gated §7b | `motion_stock` + execution |
| Subtitle suppress (se tracks) | `motion_subtitles` |
| Stages contract | `motion_stages` |
| Learning proposta | `motion_learning` (`apply=false`) |
| M02 local-ellipse | B5 person mask |
| PIP M04 fundo | video capabilities background gate |

## Entregue nesta leva (R1–R10)

| ID | Item | Onde |
|---|---|---|
| R1 | Preflight doctor | `motion_preflight` + `plan_motion` / admit |
| R2 | Hierarquia processo > brief > modelo | `motion_process_hierarchy` + prompt AI |
| R3 | Beats prep/acento/repouso | `motion-progression-v2` arco enter→hold |
| R4 | Evidence real only | `motion_editorial` `MOTION_EVIDENCE_REAL_REQUIRED` |
| R5 | Stagger multi-palavra | progression-v2 `MOTION_VIDEO_STAGGER_REQUIRED` |
| R6 | Code-motion rules | `motion_code_motion` |
| R7 | Sound fases (riser/drop/click) | `motion_sound_phases` + sound_status |
| R8 | Learning apply autorizado | `authorize_lesson` (proposed até auth) |
| R9 | QC graduado opcional | `motion_qc_graded` off default; gate Veredito |
| R10 | Anti style-drift explícito | prompt AI + gallery drift |

**Não há outro fluxo Maestros in-scope além destes + adiados.** Os “14” foram
o buraco conversacional; este inventário fecha o §8 traduzível.

## Adiado

| Item | Motivo |
|---|---|
| Veredito WA ponta a ponta | Titular: após integração WhatsApp |
| Legendas burn ASS completo | Suppress existe; burn = feature de pipeline depois |
| M02 rembg / Café com máscara | Já gated; Café/rembg a pedido |
| Escuta humana / aceite audiovisual Café | Processo humano, não código |

## Explicitamente fora / Programa C (não entra)

Remotion, HeyGen/avatar/TTS, ManyChat/IG post, Resolve, Three.js cinema,
M05 tracking, OCR tutorial, 41 Shorts no prompt, stock como identidade,
variety distance-4 hard-fail.

## Critério de “não falta mais fluxo”

R1–R10 no freeze gallery + testes ⇒ **fluxo de processo** Maestros in-scope
coberto no lab. Resta qualidade de peça, budget e adiados — sem 15º inventário.
