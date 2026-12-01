# Galeria criativa do produto — envelope completo (kit = STYLE_GALLERY)

## Fechamento dos ajustes contratuais 1–2

Freeze e duração pelos dials passaram nos testes e na integração de persistência.
Revalidação usa exclusivamente brief persistido, schema e SHA; registry vivo não
é consultado. Escopo é reel com source de vídeo. Photo-only não ganha brief.
Fatia 0 tecnicamente corrigida; dials/chrome/pacing perceptuais seguem parcialmente
fiscalizados conforme [sequência B](motion-maestros-html-sequencia-pos-programa-a-2026-11-25.md),
sem declarar paridade ou aceite visual. A nota de fatia ativa foi retirada de AGENTS.

## Implementação em andamento — 25/11/2026

O pedido posterior do titular autoriza código, começando por esta fatia; as
menções históricas abaixo a “não implementar” descrevem o estado da especificação
antes desse pedido. Não há autorização de nova geração Café ou gasto externo.

### Decisões executadas

- Registry do serviço `motion_gallery`: calma ACTIVE e promo candidate. A tabela
  numérica foi pinada em low=320ms/56ms, med=240ms/40ms, high=180ms/30ms
  (entrada/stagger); somente low está selecionável nesta fatia. Uso de 56ms
  segue a tabela §3, em vez do exemplo preliminar de 40ms no §2.
- Paleta e fontes vêm de `kit.overrides`, incluindo revisão confirmada. Scrim
  deriva de primary com alpha `8C` (~55%). Não se lê a paleta default do demo
  como identidade do cliente. Kit desconhecido continua gate real; seleção
  criativa inválida/candidate usa calm do mesmo kit e warning estável.
- Wire: propriedades criativas agrupadas em `creative_brief.envelope`; o plano
  declara `creative_direction` igual ao envelope e `creative_brief_sha256`.
  Essa separação evita pedir ao modelo que reemita metadados do servidor.
- Captura no lab context antes de provider, snapshot durável mais trace dedicado
  (`stage=creative_brief`, `slot=evidence`, pois esse é o enum existente do banco).
  Escrita no coordenador compartilhado v2 e no caminho legado, sem migration,
  commit separado ou novo efeito externo. Snapshot/checkpoints reutilizam valores
  capturados; ausência histórica não ativa a galeria retroativamente.
- Decode/validação compara hash/envelope, cores das layers e faixa de duração
  enter/exit de texto pelo enter_ms persistido e tolerância da tabela; `adequate` revalida o vínculo. Código de
  falha: `MOTION_CREATIVE_BRIEF_DRIFT`. Brief corrompido não é fallback criativo.
- Guarda JS pinada, injetada no mesmo assembly de storyboard e render: após
  `await seek(t_ms)`, verifica fonte/cor/tamanho dos textos planejados visíveis.
  Erro atravessa o renderer sem virar falha genérica. Não substitui os guards
  existentes de vídeo, crop, full-bleed e residual.
- Música automática usa exatamente o mood da galeria em cache/prompt. Silêncio
  explícito e seleção de áudio do titular mantêm precedência; ausência de chave,
  budget ou cache elegível permanece indisponibilidade explícita, sem nova chamada.
  Nenhum burn de legendas foi introduzido; kinetic-only orienta plan/HTML.

### Limites de fechamento

Ajustes contratuais 1–2 fechados com 30 testes: validação usa schema + hash
persistido, sem REGISTRY/RULES/kit vivos; enter_ms é o centro da tolerância de
meia largura da faixa da intensidade, intersectada com a faixa. A nota de estado
foi retirada de AGENTS.md. Fatia 0 aplica-se somente a reel com source de vídeo.
Matching declarativo não comprova execução
integral de parallax, overshoot, stagger, chrome e pacing nem semântica da
headline. A guarda atual prova tipografia/cor/tamanho e os gates existentes
continuam; B2 posterior verifica stagger executado e D5 verifica pacing médio;
parallax/overshoot/chrome perceptuais ainda não estão integralmente certificados. Pack de
legendas é consumido como contrato; não há novo renderer ASS. Trilha escolhida
explicitamente pelo titular não ganha classificação acústica inventada.
Freshness/archetypes múltiplos ficam em D2. MP4/aceite humano dependem de pedido
explícito; nenhuma geração Café realizada. CI/cobertura globais pendentes.

### Validação local

Testes novos cobrem fallback candidate, kit confirmado, adulteração de brief,
replay histórico, hash/envelope do plano, cores/duração de entrada, wire do
provider, mood/cache sem gasto, runtime pinado e escrita sem commit próprio.
Integração PostgreSQL `_test` com runtime restrito prova trace criptografado,
rollback/isolamento e captura de vídeo por lab/WhatsApp; photo-only é somente
regressão de ausência do brief (6 casos aprovados no recorte anterior).
Chromium local com HTML sintético: seeks em 0/320/1500/2999ms e reverso; alteração
real de fonte/cor falha com código de drift. Não é MP4 nem prova de acabamento.

Recorte final: **181 testes Python**, **301 testes Node**, **6 integrações**
aprovados. Schema+serviço novos têm 100% linhas/branches no recorte; guarda JS tem 100%
linhas/branches/funções. CI amplo não passou: baseline HEAD isolado reproduz
70 erros Ruff e 18 falhas em `test_motion_context_requests` (fixtures de feedback).
Árvore final: `make ci` ainda para em **62 erros Ruff** globais; lint e formato
dos 18 arquivos Python tocados passam. Foram corrigidos apenas lints nos arquivos
tocados; não se excluiu produção da
cobertura. Tipagem dos módulos novos aprovada; tipagem ampliada encontra erros
anteriores no streaming do adapter e chamadas sem tipos do fluxo de mensagem.


**Data:** 25/11/2026  
**Estado:** especificação de produto + decisão de identities abaixo; código
resolve calm **e** promo ACTIVE pela instrução (fatia B5/identities).
**Norte:** `STYLE_GALLERY.md` + `choose-creative-direction` (maestro-video) +
kit/acervo/skills já existentes.  
**Pele:** sempre do **negócio** (palette/fonts/logo do kit). Não copiar
marble/gold/Cormorant/`PremiumFrame` visual.

**Objetivo:** a peça resolve **um** `creative_brief` obrigatório com o mesmo
tipo de envelope que a galeria premium —  
`motion_intensity` → dials, chrome, headline + pacing, music mood, subtitle
pack — consumido por generate / render / review / áudio.

---

## 0. Decisão de produto — identities (25/11/2026, titular)

### O que identity **não** é

- Não é “um negócio = um jeito para sempre”.
- Não é desculpa para travar **toda** peça em `motion_intensity: low`.
- O default calm da fatia 0 (`cafe-pausas-calm-v1` ACTIVE, promo candidate) foi
  **atalho de implementação**, não a regra permanente de produto.

### Modelo correto

| Camada | Papel |
| --- | --- |
| **Negócio** | Tem um (ou versão de) **kit** — cores, fontes, logo, materiais |
| **Kit / vertical** | Expõe **várias identities ACTIVE** (calm, promo/`med` ou `high`, etc.) |
| **Pedido do cliente** | Escolhe **qual** identity ACTIVE encaixa; ambíguo → default do kit |
| **`creative_brief`** | Congela a identity escolhida **naquele run** (hash); resume não re-rola |

Um mesmo negócio **pode e deve** gerar reel calmo **e** reel intenso. Os modos
ficam **disponíveis** no registry do kit; a mensagem (e o formato) selecionam.
Freshness varia dials/archetype **dentro** da identity escolhida — não troca a
marca do cliente “por variedade”.

### Resolução pela mensagem (obrigatório na próxima fatia de código)

1. Manter no registry do kit Café (e depois outros verticais) **todas** as
   identities de produto desejadas como **ACTIVE** (não só calm).
2. `resolve_brief` / choose-direction: mapear intenção da instrução →
   `identity_id` (ex.: pausa/aconchegante/calmo → calm; dinâmico/cortes/lista/
   promo/animado → promo ou intensity maior). Ambíguo → default documentado.
3. Archetype (`soft-pause` / `warm-ritual` / …) continua podendo ajustar a curva
   **depois** da identity; não substitui a escolha de intensity/pacing/mood.
4. Identity inválida/candidate: fallback **dentro do mesmo kit** + warning
   estável (já existe); nunca kit de outro negócio.

### Histórico de qualidade (não reescrever o passado)

Ensaios Café **antes** de 25/11/2026 **não** estavam limitados por
`cafe-pausas-calm-v1` / dial `low` — esse envelope **não existia**. Qualidade
fraca daquele período veio de piso/processo (Programa A, gaps Maestros, modelo,
gates), não deste freio. O freio `low` só vale para **novas** capturas de vídeo
**depois** da fatia 0, até a resolução multi-identity entrar.

### Débito de código (fechado em 25/11)

- Registry: calm + promo ACTIVE; `resolve_identity` / `resolve_brief(instruction=)`
  escolhem o modo; ambíguo → calm default; candidate → fallback + warning.
- Testes cobrem resolve, chrome/mood promo e fallback. Sem regenerar Café até
  pedido explícito. Freshness/archetypes múltiplos e chrome perceptual seguem
  parciais conforme sequência B.

---

## 1. Papéis

| Artefato | Função |
| --- | --- |
| **Kit** (`brand-kit-v*`) | Identidade e materiais: cores, fontes, logo, fotos, direitos |
| **Gallery registry** (novo, versionado no repo ou no kit) | Identities **ACTIVE** do vertical: vários modos; escolha por pedido |
| **`creative_brief`** (por run) | Resolução obrigatória: um `identity_id` + campos congelados |
| **Skill / repertoire** | Teaching + anti-exemplos; **não** substituem o brief |
| **Gates / review** | Falham se o plano/HTML/áudio **driftar** do brief |

Default: identity do kit do negócio. Fallback: identity “reduced” do mesmo kit
(ex. sem stock/image-gen) — análogo a hand-drawn fallback, **não** outro look
de marca.

---

## 2. Schema do `creative_brief` (obrigatório no pipeline)

Emitido na prepare (etapa tipo 2.5), persistido no trace do run, lido por
todas as fases seguintes. Validar antes de generate; se inválido → fallback
seguro do registry + warning (nunca bloquear com brief vazio).

```json
{
  "run_id": "<uuid>",
  "identity_id": "cafe-pausas-calm-v1",
  "kit_id": "cafe-pausas",
  "kit_version": 1,
  "palette": {
    "roles": {
      "bg": "#F5F0E7",
      "ink": "#244739",
      "accent": "#BB7A48",
      "scrim": "rgba(36,71,57,0.55)"
    },
    "source": "kit.palette"
  },
  "typography": {
    "display": "DejaVu Serif",
    "body": "DejaVu Sans",
    "label": "DejaVu Sans",
    "min_readable_px": 28,
    "source": "kit.fonts"
  },
  "chrome": {
    "mode": "none",
    "rule_color": null,
    "corner": "0",
    "safe_margins_9_16": { "top": 264, "bottom": 360, "side": 96 }
  },
  "motion_intensity": "low",
  "motion_dials": {
    "enter_ms": 280,
    "settle_overshoot": 0.02,
    "stagger_step_ms": 40,
    "parallax_layers": 1,
    "accents_per_scene": 0,
    "max_blur_scenes": 0
  },
  "headline_formula": "calm-claim",
  "pacing": "slow-balanced",
  "hook_archetype": "soft-pause",
  "subtitle_pack": "kit-clean",
  "music_mood": "warm-ambient",
  "broll_policy": "kit-first",
  "stock_complement": "gated",
  "rationale": "Identity calm do kit Café; intensity low; pacing lento.",
  "resolved_at": "<iso>",
  "registry_sha256": "<pin>"
}
```

Campos **enum** (registry); cores/fontes **só** do kit (ou derivação
documentada). Improviso de hex/font fora do kit = drift.

---

## 3. `motion_intensity` → dials (MotionV1 / HTML)

Espelha a tabela low/med/high do STYLE_GALLERY §2, mapeada ao que o lab
controla (sem Remotion springs). Valores abaixo são **proposta inicial** a
calibrar com testes; pinar na implementação.

| Dial | `low` | `med` | `high` |
| --- | --- | --- | --- |
| Enter / exit típico | 280–360 ms | 200–280 ms | 140–200 ms |
| Overshoot / bounce | ~0 | leve (1 accent) | 1 accent + 1 extra permitido |
| `MotionV1.stagger` step | 48–64 ms | 32–48 ms | 24–36 ms |
| Parallax / drift camadas | 0–1 | 1–2 | 2–3 |
| Accents “pop” por cena | 0–1 (quase 0) | 1 | 1+ |
| Holds de leitura | mais longos | médios | curtos (ainda ≥0,4s/palavra) |

**Invariantes (todo intensity):** snap/settle como default; bounce **racionado**;
sem wobble contínuo; safe margins 9:16; complement rule se houver subtítulo.

Default do kit (mensagem ambígua) pode ser **`low`** ou `med` conforme vertical;
`high` exige identity ACTIVE correspondente. **Não** interpretar “default” como
único modo disponível — ver §0.

---

## 4. Moldura / chrome de peça

Não é `PremiumFrame` dourado. Contrato:

| `chrome.mode` | Comportamento |
| --- | --- |
| `none` | Full-bleed kit; sem filete (default Café) |
| `soft-rule` | Filete 1px cor `rule_color` do kit (accent ou ink @ α) |
| `card` | Conteúdo em cartão com padding; fundo layer do kit — **não** creme lavagem sem layer |
| `split-band` | Faixa superior/inferior para M04 (janela + canvas) |

Review/DOM: chrome declarado ≠ unplanned overlay; modo `none` + fundo só via
`design.layers` (já normalize chrome transparente).

---

## 5. Headline formula + pacing

### `headline_formula` (registry do vertical)

| Id | Uso | Tom Café |
| --- | --- | --- |
| `calm-claim` | Afirmação curta acolhedora | **Default** |
| `soft-invite` | Convite à pausa / visita | Ok |
| `curiosity-gap` | Gancho leve | Ok se não clickbait agressivo |
| `number-promise` | “3 motivos…” | Só identity promo |
| `warning` / `enemy-callout` | — | **Fora** do vertical café |

Abertura: frase ≤8 palavras (ou ≤15 tokens visíveis na cena), true ao brief;
entra cedo (hook &lt;~2s). Complement: não espelhar narração palavra a palavra.

### `pacing`

| Id | Alvo de troca de tela | Notas |
| --- | --- | --- |
| `slow-balanced` | ~2,5–3,5 s | Default Café |
| `balanced` | ~2–2,5 s | Heurística Maestros |
| `rapid-fire` | ~1,5–2 s | Só promo ACTIVE |

Pacing informa edit_plan / duração de beats; não estica fala do cliente.

### `hook_archetype`

Subset filtrado de `NARRATIVE_ARCHETYPES` ao vertical (ex. `soft-pause`,
`warm-invite`). Anti-repetição entre runs do mesmo negócio (dial freshness).

---

## 6. Music mood + subtitle pack

### `music_mood`

Enum no registry + matching na biblioteca ElevenLabs/cache (nome ou tag):

| Mood | Quando |
| --- | --- |
| `warm-ambient` | Default Café |
| `light-friendly` | Mais energia ainda soft |
| `elegant-quiet` | Noite / fechamento |
| `tense` / `epic` | Fora do café (outros verticais) |

Pipeline áudio **obriga** mood do brief (QCR-076 analog). Duck sob fala; SFX
só em acento. Riser/click: opcional pin CC0/licença — se não pinado, skip
logado (como add-music robusto).

### `subtitle_pack`

| Pack | Comportamento |
| --- | --- |
| `kit-clean` | Sem burn se stagger/kinetic já é o texto; se burn: MarginV seguro, max chars, accent da palette do kit |
| `kit-kinetic-only` | Só MotionV1 stagger; suppress burn |
| `off` | Sem subtítulo |

Accent do pack ∈ cores do kit. Pack não inventa fonte fora do kit.

---

## 7. Pipeline obriga o brief

1. **Emit:** após context/kit snapshot; antes do generate de composição.
2. **Validate:** `identity_id` ACTIVE; enums resolvem; palette/typo do kit;
   intensity dials da tabela pinada.
3. **Persist:** trace slot `creative_brief` (e hash); resume reutiliza, não
   re-deriva à toa.
4. **Consume:**
   - plan/HTML → intensity, chrome, pacing, headline, typography
   - áudio → music_mood (+ SFX policy)
   - legendas → subtitle_pack
   - stock §7b → `broll_policy` / `stock_complement`
5. **Enforce:** decode/validate/review comparam plano a brief; drift →
   `direction` ou código de brief (`MOTION_CREATIVE_BRIEF_DRIFT` a nomear).
6. **Freshness:** variar dials/archetype/formula **dentro** do mesmo
   `identity_id`; não trocar a marca do cliente “por variedade”.

---

## 8. Registry exemplo (Café)

Registry vivo (pós resolve por mensagem):

```text
identity_id: cafe-pausas-calm-v1
  status: ACTIVE (default se mensagem ambígua)
  motion_intensity: low
  chrome.mode: none
  headline_formula: calm-claim
  pacing: slow-balanced
  music_mood: warm-ambient
  subtitle_pack: kit-kinetic-only
  hook_archetype: soft-pause

identity_id: cafe-pausas-promo-v1
  status: ACTIVE (mensagem dinâmica/promo/cortes/lista)
  motion_intensity: med   # high só se identity high ACTIVE existir
  chrome.mode: soft-rule
  headline_formula: soft-invite
  pacing: balanced
  music_mood: light-friendly
```

Skill/repertoire apontam para estes ids; hashes no pin como hoje. Aceite humano
de MP4s continua gate de **qualidade visual**, não de “só um modo no registry”.

---

## 9. Relação

- Inventário fluxo: [fluxo-completo](motion-maestros-fluxo-completo-extracao-2026-11-25.md) §8b.
- Sequência B: B0/docs desta galeria **antes** de B2.
- Programa A: piso anti-colagem; este doc é envelope criativo.
