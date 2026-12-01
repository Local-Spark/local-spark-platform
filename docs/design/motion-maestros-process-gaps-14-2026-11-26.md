# 14 gaps de processo Maestros → lab (2026-11-26)

Norte: processo Maestros no produto, executor nosso (Python/Temporal/HTML).
Não clonar zips/agentes Claude/Resolve.

## Decisões do titular

- **Veredito (#4):** mesmo padrão de aprovação via WhatsApp (A/R/M sobre a peça),
  não UI lab separada.
- **Capricho (#5):** **não** feature de produto — docs/CI only.
- Entrega **1 a 1** na ordem abaixo.

## Itens

| # | Item | Espelha | Estado | Nota |
|---|---|---|---|---|
| 1 | Repair/replan no plano | Gauntlet pré-peça | **Feito** | accept + pré-storyboard (`ai_replan`+re-implement) |
| 2 | Critic cego + gap#1 + teto | Gauntlet | **Feito** | direction-loop-v2 |
| 3 | Correção por trecho | B4 | **Feito** | correction_contract na gallery |
| 4 | Veredito A/R/M | Veredito.zip | **Feito** | `motion_veredito` + PieceDecision |
| 5 | Capricho-as-done | Capricho.zip | **Feito** | [capricho-done](motion-capricho-done-discipline-2026-11-26.md) |
| 6 | Learning D7 | agent-learning | **Feito** | `motion_learning` propostas; apply=false |
| 7 | Identity 1/peça | Fase 2.5 | **Feito** | `MOTION_CREATIVE_IDENTITY_REQUIRED` |
| 8 | Edit plan / operação→estilo | Finalizador | **Feito** | `SceneConcept.operation` + edit_plan D5 |
| 9 | M01–M05 no plan | Finalizador | **Feito** | format allowlist em `verify_editorial` |
| 10 | Cadeia de estágios | Suffix chain | **Feito** | `motion_stages` STAGE_CHAIN |
| 11 | Samples adaptativos | B4 | **Feito** | `motion_inspection` windows |
| 12 | Sound em camadas | D3 / add-music | **Feito** | editorial sound + riser/click pin |
| 13 | Legendas + suppress | Fase 8 | **Feito** | `motion_subtitles` (no-op sem tracks) |
| 14 | Stock §7b no Café | Fase 4 | **Feito** | stock_eligibility + gallery contract |

## Módulos novos / tocados (esta leva)

- `motion_plan_repair`, `motion_veredito`, `motion_learning`, `motion_stages`,
  `motion_subtitles`; endurecimento direction/corrections/gallery/construction.

Café regen só com autorização explícita.
