# Registro de mudanças

## 03/12/2026 — Fechamento revisado no Story

O Lab pode recuperar o convite de um Story quando o parecer identifica o texto e as medidas da fonte confirmam que a frase cabe em uma linha. A revisão da nova captura aprovou o fechamento do Café Aurora. O planejamento identifica antecipadamente CTAs explicitamente posicionados que excederiam a área de leitura em duas linhas.

## 03/12/2026 — Segunda rodada do Story no Lab

Recuperação de storyboard passou a encaminhar o parecer acionável ao mesmo serviço de revisão usado na geração. O reparo de implementação preserva o plano e recebe o código e as prévias verificadas. A retomada admite ajuste tipográfico na captura derivada da revisão. Nos testes locais, 250 testes unitários de motion passaram e o conjunto de integração da retomada passou em 16 casos.

## 03/12/2026 — Continuidade da revisão visual

O crítico recebeu a amostra suplementar de 4,5 s. A inspeção do fechamento localizou um defeito de composição e guardou o feedback com a localização na terceira cena. O ensaio chegou ao limite visual configurado.

A recaptura qualificada compara os hashes de cada PNG em duas execuções independentes. O pedido de revisão do storyboard passa essa evidência ao crítico, com a ordem de amostragem explícita. Uma lacuna isolada de repetibilidade pode voltar ao crítico com essa prova. O parecer original é conservado e o novo parecer ainda precisa passar pelos validadores.

Revisão visual retomável com quadros autenticados e operação distinta após interrupção. Recusa por crédito tem retomada dedicada após reposição. O adaptador distingue fechamento prematuro, formato inválido, erro SSE e excesso de bytes. Validados 132 testes focados e 15 casos de integração da retomada em base dedicada.

## 02/12/2026 — Retomada do plano de Story

O worker do Lab recapturou a revisão aprovada e verificou os 30 hashes. O crítico visual encerrou sem resposta terminal (MOTION_AI_STREAM_INCOMPLETE). O recibo de revisão contém apenas o pedido e mantém US$ 0,85 reservados com cobrança indeterminada. O checkpoint revisado e o MP4 dependem de um parecer completo.

Adicionada a qualificação de uma revisão visual no mesmo ensaio a partir do recibo autenticado. O renderer reproduziu os 30 quadros da prancha aprovada. A retomada foi enfileirada. Passaram 14 testes focados, incluindo a rejeição do recibo em outro ensaio.

Corrigida a cobertura de fundos SVG em tela cheia quando o desenho muda o viewBox. Os 13 testes focados de continuidade passaram. O teste de regressão verifica cobertura, exclusão de ilustrações menores e reaplicação da normalização.

A montagem com a referência foi recebida. A captura parou em MOTION_CREATIVE_BRIEF_DRIFT. O HTML declarava o arquivo DejaVuSerif.ttf como AuroraSerif. A normalização do nome de família pelo arquivo do kit passou nos testes locais. A validação no Lab e o aceite do MP4 continuam pendentes.

O reparo de plano reconhece a superfície editorial em tela cheia e pode reconstruir um zoom declarado a partir da gravação inteira. 219 testes focados passaram.

Revisão de direção no mesmo storyboard com referência escolhida pelo titular. Testes do adaptador conferem o envio dos pixels tanto ao construtor quanto ao crítico e sua ausência no texto serializado.

O render normaliza o contêiner neutro também nas cenas intermediárias sem texto. Isso impede que rótulos ocultos de outras cenas sejam interpretados como sobreposição. O Lab capturou 32 quadros no ensaio 3cf23c96 e chegou ao checkpoint de aprovação do storyboard.

O Lab pode retomar um plano corrigido quando a avaliação de desenvolvimento visual recusou uma entrada seguida de sustentação. Testes locais cobrem grafismo exposto, obstrução total e ausência de deslocamento. As suítes de capacidades e reparo passaram em 87 casos; o CI global parou no lint com 60 erros.

## 02/12/2026 — Voz e trilha no Story

A orientação visual “sem outras pessoas” segue ao intérprete com a mensagem completa. A exclusão de um ingrediente continua pedindo esclarecimento de catálogo.

Áudio de vídeos com referência visual passou a preservar a fala com o mesmo compressor usado nos demais vídeos quando faltam intervalos confiáveis. A regressão cobre ASR, trilhas múltiplas e o limite de 16 pistas.

## Geração de Story em vídeo e páginas do carrossel no Lab local

Direção e crítica de passagens compartilhadas nos vídeos com staging. O carrossel inclui orientação para avaliar se um marcador sobre textura ajuda a identificar o detalhe. Os dois formatos de vídeo foram verificados no payload de planejamento e de revisão. A suíte focada passou em 100 testes.

Corrigida a inspeção do título em aberturas visuais curtas. O teste de regressão cobre uma entrada após 960 ms e rejeita uma entrada aos dois segundos. O Lab retomou o plano do Story na implementação.

Recuperação de candidatos MP4 após falha de trace no Lab. A listagem e o download do carrossel local retornaram uma versão íntegra de 3.904.129 bytes. O estado e a seleção continuam refletindo o parecer disponível.

Migradas as versões de skills para distribuição do repositório de autoria, com hashes e compatibilidade para retomada. Integradas 21 referências com prévia, ficha, sequência de quadros e medição de movimento. Os 65 estilos com fontes no Finalizador são escolhidos no plano por cena e carregados por ID na implementação. Duas provas visuais locais do Café ficaram disponíveis para apreciação. O Story recebeu observação editorial sobre a elipse, o contraste e o gesto de servir.

A captura do carrossel usa o perfil 4:5 e reconhece a troca instantânea de página. A recuperação de legibilidade do Story admite contorno na cor de um papel da paleta da marca. Uma falha local do navegador permite retomar o efeito de captura com a composição salva.

Implementados o encaminhamento e a retomada de Story em vídeo, o perfil compartilhado de render e a leitura de páginas ordenadas na UI. Migrações 0136 e 0137 aplicadas em desenvolvimento local e no banco de testes. Passaram 406 testes unitários focados, duas verificações de integração com PostgreSQL e 21 testes de storyboard no frontend. O encoder produziu MP4s sintéticos nos dois perfis. O CI integral segue parando no lint. O worker passou a gerar a sequência do carrossel pelo fluxo de motion. A entrega inclui manifesto, download por posição e continuação com escopo de uma página. A retomada de plano usa a mesma aceitação do planejamento automático. O provedor pode sinalizar saldo insuficiente por HTTP ou em evento de streaming. O diagnóstico expõe a causa e a UI pode retomar o efeito elegível. Migração local 0138 aplicada. Validada no Lab a interpretação dos dois pedidos do Café e o retorno dos planos após reposição de créditos. A aprovação de quadros e o aceite audiovisual são checkpoints posteriores.

## 01/12/2026 — Escopo dos dois formatos restantes

A BL04 retoma a matriz de cinco formatos após confirmação dos ensaios existentes. O roadmap técnico prioriza Story em vídeo e carrossel com motion, com critérios próprios de composição, continuidade e aprovação.

## 01/12/2026 — Reconciliação do SDD com o Creation Lab

Atualizados o estado por formato, a evidência do Reel do Café Aurora e a sequência de entrega com critérios de aceite no SDD geral e na BL04. O índice de fases, F02, F04 e F06 passam a distinguir as entregas locais dos marcos de outubro e novembro. A revisão consultou código e banco local em modo leitura. O escopo foi documental; não houve geração de peça, gasto com modelo ou publicação.


## 01/12/2026 — Continuidade nas passagens do Reel

A revisão editorial recebe a ordem de atenção por cena e avalia as duas bordas da inserção visual. A prévia local de Café Aurora liga o aro da xícara ao traço do coador e passa da xícara filmada à foto em tela cheia com deslocamento até o croissant. A versão registrada no Lab permanece a v0 até aprovação da nova montagem.

## 01/12/2026 — Render final da composição aprovada

Ajustado o teste subpixel de repouso do texto e a compatibilidade com a revisão original da guarda v5. O Lab pode retomar a aprovação existente após falha do render local, sem repetir a criação ou o parecer sobre os quadros.

Prazo de captura proporcional à duração no render completo. A retomada registra o digest do executor. Passaram 81 testes Node do renderer, o teste em Chromium e as suítes focadas de integração e render. A CI integral permanece bloqueada por 61 apontamentos anteriores de lint.

## 01/12/2026 — Recuperação do checkpoint revisado

A migração 0135 concede ao runtime atualização das duas colunas de referência do checkpoint. A retomada valida a revisão recebida com os PNGs originais antes de substituir o checkpoint pendente. No ensaio 1285d943, o evento 687 liberou a versão com 48 quadros e o coador. O custo acumulado permaneceu em US$ 3,548433.

## 01/12/2026 — Inserção de motion no storyboard pendente

Inserção de um clipe autorizado em um storyboard pendente no mesmo ensaio. Passaram 26 testes focados. A CI integral continua interrompida pelos 61 apontamentos de lint.

## 01/12/2026 — Rastreabilidade da recaptura do Reel

A recuperação de uma falha de execução do render admite reaplicar os ajustes de texto no último recibo. Validado com 121 testes focados e comparação dos 44 quadros reais capturados no Lab.

Corrigida também a validação do parecer sobre quadros. A retomada recuperou o parecer e as evidências da execução original e entregou o storyboard para aprovação humana no Lab.

## 30/11/2026 — Ajuste tipográfico no render salvo

Recuperação de texto no Lab a partir da composição salva. O teste de regressão confere o escopo dos ajustes e a preservação do plano e da animação.

## 30/11/2026 — Retomada com revisão do plano de recorte

A retomada do Lab por recorte aceita um plano revisado vinculado ao recibo original. A integração verifica que repetir a mesma decisão não inicia outra implementação.

## 30/11/2026 — Reparo local após replanejamento

O replanejamento pode aplicar reparos locais antes de implementar a resposta revisada. A regressão reproduz um recorte inválido nessa segunda resposta e verifica a centralização e os recibos sem uma segunda chamada de replanejamento. Passaram 95 testes unitários e dois de integração. Seis cenários de staging pararam na preparação da composição sintética com MOTION_VIDEO_DESIGN_REQUIRED. A CI geral continua com 61 apontamentos de lint.

## 30/11/2026 — Tipografia por cena nos Reels

O compositor de Reels com vídeo pode usar texto direto sobre a imagem, contorno discreto ou superfície local segundo a direção. O contrato anterior continua disponível para retomadas. Validação com mídia sintética no Chrome, testes de planejamento e captura. Nenhuma geração paga nesta alteração.

## 30/11/2026 — Substituição do trecho revisado

O Lab aceita uma correção localizada de trecho após revisão inconclusiva e explica ao revisor o escopo técnico da inspeção dos PNGs. Passaram 127 testes unitários focados e oito de integração. A CI geral parou nos 61 apontamentos prévios de lint.

## 30/11/2026 — Evidência de leitura do convite

A revisão de storyboard pode receber a medição local do convite vinculada aos quadros reais da captura. A operação mantém as verificações de integridade e idempotência. Passaram 127 testes unitários focados e sete de integração. A CI geral parou nos 61 apontamentos de lint preexistentes.

## 30/11/2026 — Reavaliação da passagem aprovada

A retomada com amostras novas preserva o trecho aprovado e a identidade da composição. Validação com 126 testes unitários e sete testes de integração. A CI geral parou nos 61 apontamentos prévios de lint.

## 30/11/2026 — Trecho visual aprovado no Reel

A retomada de storyboard do Lab aceita um trecho visual aprovado com tempo e transição próprios. O caminho de renderização é compartilhado pelos quadros e pelo MP4. Passaram 116 testes unitários focados e seis de integração com dados sintéticos. A CI geral parou em 61 ocorrências preexistentes de lint.

## 30/11/2026 — Retomada após recarga

Retomada de planejamento após recarga vinculada ao recibo de rejeição por falta de créditos.

Validação: 95 testes focados passaram. A única chamada após a recarga retornou plano e consumo estimado de US$ 0,370198. Cena 3 voltou a declarar material ausente. Um estudo de cartão independente e um plano alternativo passaram pela verificação local com o contexto desta requisição. Pendente implementação e aprovação dos quadros reais. Comprometido: US$ 5,686493 de US$ 7,66. CI geral interrompida por 61 erros de lint preexistentes.

## 30/11/2026 — Planejamento após interrupção do stream

Retomada administrativa de planejamento interrompido com uma única nova operação, transporte de resposta integral e checkpoint associado ao recibo da operação.

Validação no Lab: uma chamada de planejamento registrada, resposta do provedor credit_balance_exhausted / insufficient_quota, sem plano e sem medição de tokens. Nenhuma repetição. Comprometido US$ 5,316295 de US$ 7,66. Validação focal com 94 testes. CI geral bloqueada no lint preexistente.

## 30/11/2026 — Segunda correção de storyboard

Retomada da segunda correção visual explicitamente autorizada com reaproveitamento da crítica e das evidências.

Validação: 48 testes focados passaram. A retomada real enviou a direção autorizada ao planejador, mas terminou com MOTION_AI_STREAM_INCOMPLETE, sem resposta terminal ou fragmentos no trace. Reserva da chamada incerta: US$ 0,85. Comprometido: US$ 4,466295 de US$ 7,66. Nenhum novo quadro ou MP4. CI global interrompida pelos 61 erros de lint preexistentes.

## 30/11/2026 — Intenção da cena na revisão editorial

Critério editorial por intenção da cena no storyboard e no MP4. Foram aprovados 29 testes de edição, incluindo o vínculo entre o intervalo e a representação quando as direções chegam em ordem diferente.

## 30/11/2026 — Conciliação do custo de motion no Lab

Conciliação transacional dos recibos medidos da OpenAI no Lab, inclusive respostas que pedem revisão do plano e trazem consumo verificável. Nove testes focados passaram. CI geral interrompida pelos 61 erros de lint anteriores.

Na captura sobre placa declarada, o contraste passa a medir os limites do conteúdo do texto via Range. A retomada de uma captura local sem custo pode reutilizar a composição recebida após falha de legibilidade. Na peça 0849b927, 48 quadros capturados; revisão visual rejeitou a apresentação do pour-over e indicou contraste insuficiente no logo da cena 3. Limite de revisão atingido; sem MP4. Comprometido do Lab após a revisão: US$ 3,221255 de US$ 7,66.

## 30/11/2026 — Verificação da tipografia planejada

Validação local da tipografia no planejamento, na retomada e antes da chamada de implementação. Diagnóstico discriminado por cena e elemento para o Gauntlet. Três planos do Café verificados offline e 81 testes focados aprovados, incluindo a retomada no PostgreSQL de teste. CI geral interrompida pelos 61 erros de lint preexistentes.

## 30/11/2026 — Revisão da direção de cena

A retomada após dependência de material aceita uma revisão explícita da direção. O briefing de planejamento distingue apresentar uma oferta de demonstrar uma ação.

O implementador apontou duas palavras no primeiro elemento e largura insuficiente no segundo. A revisão usa uma palavra por elemento e foi medida com a fonte do kit. O ensaio permanece sem quadros, com US$ 5,102688 comprometidos de US$ 7,50. São necessárias três reservas de US$ 0,85 para implementação e revisões de storyboard e MP4. Validação focal de 41 testes unitários e dois de integração. CI geral interrompida por 61 ocorrências de lint já presentes.

## 30/11/2026 — Retomada após a correção do recorte

Retomada do ensaio a partir da resposta de planejamento após falha de recorte, com preservação do orçamento e verificação dos materiais necessários. Validada no worker real até a dependência da cena 3.

## 30/11/2026 — Recorte estático em escala nativa

Corrigida a classificação de recorte estático sem margem que chegava a um replano pago apesar de haver solução local. Validação com o plano salvo do Café e 49 testes focados de reparo e construção.

## 27/11/2026 — Rejeição de direção no storyboard

Corrigido o encaminhamento de rejeição de direção antes do MP4 e o reaproveitamento de parecer na retomada. Testes cobrem crítica recuperada sem chamada duplicada, incerteza, orçamento e limite de rodadas. O CI global continua bloqueado por 61 erros prévios no lint.

## 27/11/2026 — Logo sobre o vídeo no storyboard

Corrigido o empilhamento do logo e dos textos em main isolado. O laboratório pode retomar essa falha do storyboard com a requisição de render autenticada. Validação com 48 quadros reais e testes de normalização e deduplicação. O CI geral ainda é interrompido no lint por 61 erros preexistentes.

## 27/11/2026 — Direção e revisão do gesto gráfico

Adicionados direção de gesto por significado, exemplo de traço SVG determinístico e evidência regional baseada nos quadros reais. Validação com testes de modelo, render, inspeção, storyboard e integração; teste de seek reverso em Node. O CI geral continua bloqueado por 61 erros anteriores de lint. Nenhuma geração paga ou publicação nesta validação.

## 27/11/2026 — Referência de movimento e revisão do Reel

Integradas duas referências de movimento com vídeo e medições, estudos antes da animação, revisão por cena e por corte e diagnóstico de movimento e áudio do render. No material do Café, o RMS da trilha reconstruída passou de −54,9 para −37,8 dBFS com a nova mixagem. Validação local incluiu testes de integração com FFmpeg, interface mobile e desktop e comparação com a base. A suíte de motion manteve as 24 falhas já presentes na base; o CI integral permanece bloqueado no lint. O MP4 histórico permanece associado ao brief original.

## 27/11/2026 — Retomada da mesma peça

Retomada administrativa de storyboard na mesma peça, com escolha do recibo, orçamento acumulado, deduplicação do evento e revalidação dos materiais. O ensaio do Café recebeu um MP4 recuperado com aprovação humana. A verificação local confirmou 336 quadros H.264, uma faixa AAC e os mesmos bytes no download autenticado. A seleção automática continua pendente.

## 27/11/2026 — inicialização do vídeo antes da captura

Storyboard e MP4 usam a mesma sequência de inicialização. O executor preserva a instrumentação de MotionV1, aguarda o seek da cena e sua prontidão e instala a cadeia final de camadas e validações antes da primeira captura. A implementação original do ensaio 899f9912 passou nos 40 quadros do storyboard no renderizador isolado; aos 6400 ms, a foto de mesa e o fundo voltaram a aparecer. Prova local somente visual, sem chamada ao modelo. Passaram 182 testes focados, incluindo inicialização síncrona, assíncrona e seeks reversos. O MP4 dessa execução ainda não foi validado.

## 27/11/2026 — Reel do laboratório com provedores reais

O worker oficial executa o ensaio pela UI. A configuração local autoriza US$ 7,50 por Reel e uma rodada de correção visual. O snapshot fixa o limite, e a aprovação do storyboard desconta a rodada visual já utilizada antes do MP4. A configuração comercial permanece independente. Validação: 84 testes focados passaram. A entrega de uma nova peça depende da execução e da aprovação do storyboard.

## 27/11/2026 — capacidade de saída da crítica de design

No ensaio 1128edf4, com 107012 tokens de entrada, a crítica atingiu 8000 tokens de saída, incluindo 5696 de raciocínio. A crítica com checklist de design usa o limite configurado e a contagem de entrada para dimensionar a saída dentro da reserva. Com os valores registrados, cabem 58247 tokens na reserva de US$ 0,85. Quadros diferentes exigem nova avaliação. Validação: 139 testes focados passaram. A revisão concluída para os novos quadros e a entrega do MP4 seguem pendentes.

## 27/11/2026 — crítica visual com ausência de ícones

No ensaio 26255649, o crítico rejeitou o storyboard e registrou ausência de ícones adicionados. O checklist aceita esse item como não aplicável em reject/needs_revision. Adequate continua exigindo verificação. O prompt de replano usa o problema priorizado pelo storyboard. A resposta original passou na validação com os 39 quadros e na leitura do replay. Passaram 72 testes focados. Replano e MP4 seguem pendentes.

## 27/11/2026 — revisão solicitada pela implementação

No ensaio 4ce3c277, o implementador identificou possível perda de contraste do logo nas cenas 3 e 4 antes do storyboard. Em uma construção automática com reparo habilitado, correções autorizadas e sem ilustrações já compradas, o planejador recebe o motivo e o plano anterior. Há uma tentativa adicional de implementação, com nova identidade de efeito, sujeita ao orçamento e aos gates do plano. Planos que exigem aprovação explícita continuam sujeitos à aprovação. Validação: 116 testes focados passaram. A avaliação visual do logo e a entrega do MP4 seguem pendentes.

## 27/11/2026 — recorte do vídeo no storyboard

No ensaio 84c01ce0, a implementação aplicava clip-path:inset ao vídeo em cada seek. O executor já realizava o recorte na janela declarada pela cena. A normalização de HTML atribui esse recorte à janela do executor nos planos com design de vídeo. Na reprodução local, os 39 quadros passaram pela guarda original com o runtime registrado e sem trilha musical. Passaram 104 testes focados. Aprovação e MP4 deste ensaio seguem sem validação.

## 27/11/2026 — limite de saída por chamada de motion

No ensaio 328fdbf0, o planejamento usou respostas gravadas com reserva zero. A implementação parou na admissão financeira. Quando entrada medida e saída máxima ultrapassam juntas a reserva, a geração limita a saída ao saldo em tokens inteiros, respeitando o mínimo de 1024. O payload assinado e o enviado usam esse limite. Validação local: 119 testes focados passaram. A geração do MP4 com o pedido original segue pendente.

## 27/11/2026 — ritmo como orientação para o Gauntlet

Maestros guia as decisões de edição. Para o ritmo, o brief estabelece a intenção e a referência; a crítica compara o efeito observado ao pedido e prioriza a lacuna demonstrável. A duração média fora da faixa e da tolerância gera MOTION_EDIT_PACING_OUTSIDE_GUIDE. O plano segue para implementação. Storyboard e revisão pós-render recebem perfil, média, faixa e intervalos das cenas. O crítico deve fundamentar eventual revisão em trecho e efeito observável. A revisão pós-render usa sequências amostradas do MP4, com limites explícitos para cadência contínua. Integridade da timeline, materiais e áudio continuam validados. Regressão cobre média fora da margem com entrega do aviso ao crítico; 172 testes focados aprovados. Avaliação criativa da nova execução segue pendente.

## 27/11/2026 — tolerância do ritmo editorial

O ensaio 637d179a teve média de 2800 ms no perfil rapid-fire. O validador agora aplica à média dos beats a tolerância de 500 ms declarada no contrato para cada perfil. A orientação de replanejamento usa a mesma margem. O último plano persistido passou integralmente em validate_construction_gates com seu contexto original. 74 testes focados passaram, incluindo limites inclusivos e valores imediatamente fora. O render desse ensaio encerrado não foi executado.

## 27/11/2026 — foto editorial e reenquadramento no corte

No ensaio 593c8c60, a foto de espresso entra aos 2200 ms sobre a gravação contínua. A validação de montagem agora compara o conjunto de imagens editoriais com o mesmo critério da progressão, excluindo o logo. Aos 4480 ms o corte muda a escala de 1 para 1,25 e sustenta o close. A validação de intenção e o diagnóstico de reparo consideram também o crop da cena anterior. O último plano persistido passou integralmente em validate_construction_gates com contexto e materiais da chamada original. 133 testes focados passaram. Implementação, render e aprovação deste plano permanecem sem prova neste ensaio encerrado.

## 27/11/2026 — corte entre janelas de vídeo

No ensaio 7dedada5 a passagem de cena3 para cena4 manteve o modo PiP e a fonte contínua, mas reposicionou a janela em 23% da altura. O gate editorial e o reparo agora reconhecem deslocamento ou redimensionamento de ao menos 8% do canvas. Transições realmente idênticas continuam sujeitas à revisão. As quatro bordas do último plano passaram na reavaliação em leitura e 64 testes focados passaram. O MP4 desta execução não foi gerado.

## 27/11/2026 — direção de atenção por cena

Nos novos planos de vídeo, motion-progression-v3 aceita ação na gravação,
corte, reenquadramento ou animação gráfica como recurso editorial. O plano
descreve a intenção em concept.gain. A ação exige vídeo e intervalo coerente
com a EDL. Corte exige entrada por corte e reenquadramento exige mudança de
crop. O arco gráfico segue disponível por padrão. A revisão recebe os tempos
da fonte e da montagem para avaliar o efeito nas amostras. O replanejamento
recebe as cenas afetadas e a causa por cena. Contratos v1/v2 conservam suas
regras. Testes focados cobrem compatibilidade e diagnóstico de várias cenas.
A qualidade visual da próxima peça depende da execução e da revisão.

## 27/11/2026 — execução real e separação de alterações

Titular autorizou respostas novas dentro dos orçamentos configurados. .env local
usa motion_ai_mode=openai; worker do laboratório reiniciado. Runtime não aceita
replay como modo de geração. Código experimental, CLI, testes e configuração
de replay foram comentados e ficam fora do index; fixtures gravadas preservadas
somente na árvore de trabalho. Melhorias/correções e respectivas provas ficam
em staged, sem commit/push. API local de debug ainda precisa de F5 para carregar
a captura de brief e contratos atualizados. Verificação final: 107 arquivos Python staged compilam sintaticamente; nenhum
import/caminho de replay está no index. Nenhuma chamada paga foi iniciada
pelo agente nesta ativação: o titular iniciará o novo ensaio pela UI.

## 27/11/2026 — qualidade editorial e retomada do MP4 (validação focal concluída)

Escopo autorizado: intensidade promo, padrões executáveis Maestros, crítica visual,
recorte temporal e aprovação até MP4. Evidência PNG limitada a 128 MiB no runner,
decoder e storyboard (antes 32), mantendo 8 MiB/quadro, até 64 amostras e resolução.
Frontend preserva galeria ao renovar token; retry continua autenticado.
Promo explícita rápida/intensa usa high/rapid-fire; gancho promo não vira soft-pause.
Seis fontes originais (S11/S13/S15/S20/S21/S33), cfg e biblioteca com hashes,
fornecidas ao planejamento/implementação; aprovação da origem não certifica adaptação.
Gauntlet remove concept/source_usage da projeção do crítico, S/M/L=2/4/8 sob
orçamento vigente e acrescenta revisão de rasters antes de aprovação, com até
duas revisões de direção fundamentadas. Não há julgamento de áudio pelos PNGs.
RVM ONNX local opcional substitui a elipse nas novas execuções; pesos fixados,
15 máscaras/s em atlas, runtime sincronizado ao tempo da fonte. Restore histórico
continua byte-idêntico. A gravação Café teve apenas 66/168 máscaras com sujeito
identificado; o gate de cobertura recusa esse recorte, mantém vídeo original e
impede M02, em vez de fingir uma silhueta.
Validação em andamento: 179 unitários de renderer/gallery/archetypes, 79 testes
Node do renderer, 93 unitários de máscara/direção/AI e 18 testes web passaram.
Render local do board aprovado concluído (detalhes abaixo); CI global e ensaio
com modelo vivo ainda não certificados. Replay demonstra mecânica, não melhora criativa.


### Validação concluída desta fatia

393 testes unitários focados passaram após a retirada do replay; 80 testes Node do renderer e cinco da
máscara (incluindo atlas, tempo da fonte e seek reverso); 18 testes web e build
aprovados. Ruff focal e mypy dos seis serviços/adapters novos/alterados passam.
`make ci` segue bloqueado por 65 erros de lint no conjunto existente; cobertura
global de 100% não certificada. Os serviços novos de catálogo e revisão pré-storyboard
têm 100% de linhas/ramos. Não foram relaxados/excluídos módulos de cobertura.

Prova local sem fornecedor pago nem mudança de estado: restore do storyboard
aprovado de 426c437a, 12 assets idênticos, MP4 720x1280/30fps de 2.691.879 bytes,
38 quadros PNG somando 33.651.533 bytes (acima do antigo teto 33.554.432).
Imagem local corrigida `sha256:752bddca5cf925b7cdb9503e0b26f85707b63b437460213775fb9153a5dd91c6`
configurada em .env. Worker local atualizado iniciado; API de debug requer F5
para capturar os novos contratos. Nenhum ensaio antigo foi resetado.

Limites da prova anterior: render do board gravado comprova fluxo, não nova
qualidade criativa. Após autorização, o ambiente foi alterado para respostas novas. Fontes Maestros são fornecidas
para adaptação pelo implementador; não são seis templates já certificados no kit.
Crítico omite concept/source_usage/código, mas comparação A/B inteiramente
cega e embaralhada ainda não está implementada. RVM não recorta de forma confiável
esta fonte específica (torso/mãos sem rosto): cobertura insuficiente bloqueia
M02 e preserva a gravação. Nova geração viva e aprovação estética ainda necessárias
para afirmar equivalência à edição Maestros; não há essa certificação.

## 27/11/2026 — retomada de storyboard restaura efeitos do laboratório

Falha pós-aprovação `MOTION_STORYBOARD_BYTES_CHANGED`: máscara de pessoa
persistida em `creation_lab_effects`/trace, mas o restore procurava somente
`motion_effects`. O hash do board e o source_fingerprint estavam corretos;
a comparação de materiais recusava a máscara ausente. Stock tinha a mesma
inconsistência. `MotionEffects.read_response` e override `LabMotionEffects`
centralizam leitura no armazenamento correspondente, com guard/RLS e leitura
do payload fora da transação. Stock/máscara preservam a recusa de resultado
incerto e a verificação SHA; restore não chama fornecedores nem gera material.

Validação: 83 unitários focados passaram. Revalidação somente de leitura do
ensaio existente: 12 assets sem ausências/drift, runtime e direção iguais,
restore aprovado com quatro cenas. Trilha recuperada do cache já persistido;
sem alteração de estado, render ou gasto. Integração PostgreSQL _test aprovada com runtime restrito,
isolamento por run e revogação de staff. Mypy focal ainda aponta quatro erros preexistentes em métodos
sem anotação e PixelAccess; CI global não certificado. Worker precisa de
reinício. Execução antiga permanece failed/consumed; não foi resetada ou
reemitida aprovação, e sua recuperação operacional continua pendente.

Inspeção visual dos 38 quadros e do vídeo original: quatro cenas de ~2,8 s,
texto de abertura, detalhe, composição com fotografia e CTA final. Avanço
estrutural, sem evidência de salto para promo rápida. Texto pequeno, logo
quase ilegível e terceira cena com grande campo marrom e vídeo reduzido;
texto sobre o torso nas cenas cheias. Fonte mostra torso/mãos vertendo leite,
não rosto ou preparo de pour-over. Frames não comprovam música, ducking,
SFX ou ritmo contínuo. Configuração local atual está em replay de respostas
gravadas: não é evidência de nova criação pelo modelo. Aceite criativo pendente.


## 27/11/2026 — leitura única da galeria de quadros

Correção do carregamento concorrente: o checkpoint indicado pelo titular tem
42.366.244 bytes cifrados e 38 quadros. A antiga galeria fazia uma chamada por
imagem, e cada chamada buscava/decifrava o conjunto inteiro duas vezes. Isso
amplificava transferência do banco, memória e bloqueio do event loop.

`GET /admin/creation-lab/runs/{run_id}/storyboard/frames` devolve hash do
checkpoint e PNGs em base64 numa única resposta privada/no-store. O serviço
consulta o payload uma vez, decifra e verifica bytes em threads fora das
transações, e revalida acesso, expiração, trace_id e content_sha256 por uma
consulta pequena antes de responder. RLS, auditoria e locks compartilhados
continuam ativos; nenhuma cache global de conteúdo. Endpoint individual
preservado para compatibilidade. A UI confere hash/quantidade, cria blobs
locais e cancela/libera no cleanup. Um microtask antes do fetch evita o
primeiro download descartado pelo StrictMode. Retry continua só de leitura.

Validação: 14 testes backend passaram; serviço novo com 100% linhas/branches,
Ruff e mypy focal aprovados. 18 testes web focados e build passaram, incluindo
37 imagens/uma chamada em StrictMode, expiração, hash divergente, corrupção,
renovação de token e cleanup. Leitura autenticada do checkpoint real existente
retornou 38 quadros/31.580.244 bytes base64 em 7,48 s, sem erro, regeneração ou
chamada paga. Chromium aprovado em 1440px e 390px: 37 imagens decodificadas
com uma única chamada autenticada e sem overflow. CI integral mantém os bloqueios
registrados na entrada anterior. API em debug sem reload requer reinício (F5);
recarregar a página e reabrir o mesmo ensaio após a API atualizar.


## 27/11/2026 — quadros visíveis no checkpoint do laboratório

Concluída a correção iniciada no frontend `local-spark-web`: a projeção da
composição preserva `frames`, que chega como campo irmão no checkpoint.
A galeria lê PNGs pela rota administrativa autenticada existente, mostra
instante/cena/mensagem e permite repetir uma leitura que falhou. Mudança do
hash do checkpoint remonta a galeria; desmontagem cancela leituras e libera
URLs temporárias. Nenhuma aprovação, geração ou chamada paga automática.

Validação: 13 testes web focados (incluindo renderização do componente,
renovação de token, retry, troca de hash, cancelamento e dados ausentes), build
TypeScript/Vite e cinco testes backend de leitura privada passaram. `make ci`
parou em 66 erros de lint preexistentes; a suíte web global foi interrompida após encontrar falhas em testes de
descoberta, kit, contexto editorial e conteúdo fora desta mudança. Cobertura
global de 100% não atestada.
Verificação Chromium e confirmação visual do ensaio real ainda pendentes.
Reabrir o ensaio existente após recarregar o frontend; não é necessário gerar
novamente se o checkpoint e seus quadros ainda estiverem dentro da retenção.


## 27/11/2026 — gallery-v1: glifo branco não é drift

Texto `#FFFFFF` (RGB≥240) cumpre o overlay legível e não está em
`palette.roles`. A guarda no seek aceita esse glifo além das cores do kit.
Hash do runtime atualizado. Reiniciar worker.

## 27/11/2026 — brief: scrim legível (não primary@55%)

`creative_brief.palette.roles.scrim` era `primary+8C` e empurrava o modelo a
placas marrons + texto creme → `READABLE_ACTION_OVERLAY_REQUIRED`. Agora
`#000000C7` + RULES: glifos `#FFFFFF`, scrim preto, copy 12–78%. Kit bg/ink/accent
seguem para layers/chrome.

## 27/11/2026 — replay: repair readable overlay (teste)

Pack HTML tinha scrim `#3B3028`, texto `#FFF8EC` e caption `y:990` →
`MOTION_VIDEO_READABLE_ACTION_OVERLAY_REQUIRED`. Replay só no mock ajusta
para rgba(0,0,0,.78), `#FFFFFF` e `y:880`. Gate de produto intacto.

## 27/11/2026 — replay plan = dump do implement (anti SCENE_SCOPE)

`MOTION_VIDEO_SCENE_SCOPE_INVALID`: plano 3 cenas + HTML 4 cenas do pack.
Replay deriva o construction plan de `07_implement` (mesmo text_element_ids /
janelas do HTML). Reiniciar worker.

## 27/11/2026 — replay implement = plano + html do pack

Composition do fixture não pode divergir do plano aceito. Replay monta
implement como o decoder ao vivo (dump do plano + html/scene_init).

## 27/11/2026 — replay: clear staging unavailable_materials

Evita `MOTION_STAGING_REQUIRES_PLAN_REVISION` no UI replay quando o plano
gravado pedia revisão de material.

## 27/11/2026 — replay: bind brief vivo (anti-DRIFT)

Pack restampa `creative_brief_sha256`/envelope/palette/enter no submit.
Corrige `MOTION_CREATIVE_BRIEF_DRIFT` quando a UI gera brief novo.

## 27/11/2026 — motion_ai_mode=replay na UI/lab

`ReplayMotionProvider` serve plan/implement/review do pack gravado.
`lab_settings` preserva `replay` (não força openai). `.env`:
`MOTION_AI_MODE=replay` + `MOTION_AI_REPLAY_PACK=...`. Worker precisa
reiniciar. CLI de gates continua só para validação offline.

## 27/11/2026 — creation-lab gate replay offline

Fixture pack Café (1 arquivo/response) + `app/services/creation_lab_gate_replay`
e CLI `scripts/evals/creation_lab_gate_replay.py`. `make creation-lab-gate-replay`
roda gates/repair local sem gastar no modelo. Testes unitários 100% no módulo.

## 26/11/2026 — balanced pacing até 4000ms médios

`MOTION_EDIT_PACING_INVALID` no Café promo (~3.7s/cena). Faixa balanced
passa a 1500–4000; hint de replan para redistribuir beats sem cortar fala.

## 26/11/2026 — GRANT budget_usd_micros + Motivo f405

Lift UPDATE falhava sem grant (SQLAlchemy `f405` ia para failure_code).
`0134_lab_reel_budget_lift` + MessageCreation só persiste codes UPPER.

## 26/11/2026 — ensure_reel_budget no MessageCreation (flow v2)

Café `5a117836` com budget $2 falhou no admit 3× de `plan_motion`. Lift
passa a rodar em `MessageCreation` ao escolher reel (não só start legado).

## 26/11/2026 — lab reel: piso de budget 4× reserva

`LabMotionRequests.minimum_budget` = 4× reserva; no start do reel o budget
da run sobe até esse piso (cap `motion_request_budget`). Runs de $3.00 da
UI passam a ~$3.40 e cabem plan+implement+gauntlet. Reiniciar worker.

## 26/11/2026 — implement admit=1 + replan preflight 2R

`generate_implementation` admite 1 chamada por padrão (plano já pago).
Gauntlet do storyboard exige capacidade de 2× reserva (replan+redo) antes
de pagar o AI replan; redo continua `calls=1`. Evita
`MOTION_CONSTRUCTION_BUDGET_REQUIRED` no Café após `plan_replanned`.
Reiniciar `make creation-lab`.

## 26/11/2026 — storyboard re-implement: calls=1

Após AI replan no pré-storyboard, `generate_implementation(..., calls=1)` —
só o generate incremental. Evita `MOTION_CONSTRUCTION_BUDGET_REQUIRED` quando
o run já gastou o admit de 2× da primeira construção.

## 26/11/2026 — repair SFX: clip action window / SOUND_ACTION_INVALID

Snap de `MOTION_EDITORIAL_SOUND_ACTION_REQUIRED` só ajustava offset e a
janela `action_*` estourava o beat → `MOTION_SOUND_ACTION_INVALID` no
implement. Repair local passa a rebindar elemento, clipar `action_end` ao
beat (ou omitir se <80ms). `SOUND_ACTION_INVALID` deixa de ir ao repair de
pin.

## 26/11/2026 — progression: strip alias window.MotionV1

Guarda falhava com `MOTION_VIDEO_PROGRESSION_NOT_EXECUTED` quando o
scene_init fazia `const MotionV1 = window.MotionV1` (frozen/non-writable) e
sombreava a API do closure — o stagger existia. `progression_scene_init`
remove só esse alias no inject. Skill v25 alerta o anti-padrão. Sem mutar
beats/estilo.

## 26/11/2026 — Gauntlet pré-storyboard + skill video-v25

Storyboard `_accept_composition` deixa de ser só repair local: após locais,
1 replano pago com `plan_repair_feedback` (hint KINETIC) e re-implement via
`generate_implementation`. `ai_replan_construction_plan` compartilhado com
accept. Skill `instagram-reel-video-v25`: stagger ≠ hold opacity 0 antes do
enter. Sem strip local de cinética.

## 26/11/2026 — ANCHOR phrase no texto ASR (não num cue)

Gate editorial exigia `phrase in cue.text`; com ASR word-level toda phrase de
cena falhava (`MOTION_SCENE_ANCHOR_UNVERIFIED`). Phrase passa a validar contra
o texto juntado da transcrição; âncoras seguem text+start_ms do cue. Repair
local alinha/limpa todas as cenas numa passagem (não esgota MAX=3).

## 26/11/2026 — storyboard repair sem colidir com accept

`plan-repair:{n}` no lab usa `run_id` como operation; accept e storyboard
batiam no mesmo id e o ANCHOR pós-implement falhava sem receipt. Storyboard
grava em `plan-repair:storyboard:{n}`. ANCHOR local também faz strip de
fallback se o filtro fino não mudar nada.

## 26/11/2026 — repair local STATE_PROGRESSION

`MOTION_VIDEO_STATE_PROGRESSION_REQUIRED` (Café Aurora pós-implement) entra no
repair local: completa/normaliza `scene_record.concept.states`. UI lab explica
o código. Aceite + pré-storyboard.

## 26/11/2026 — catálogo: “ainda não conhece” não vira clarify

O gate de negação em `resolve_catalog_context` usava `NEGATION` amplo (`não|sem`),
então “pra quem ainda não conhece” pulava o Jev e pedia formato genérico.
Agora só recusa explícita (`não quero…`, `sem X`, nunca/nenhum) short-circuita.

## 26/11/2026 — UI repair/falha + ANCHOR local

Timeline do lab passa a nomear `effect.plan_repaired|replanned|repair_failed`,
mostra `failure_code` no `run.failed` e só marca “Em andamento” em
`_submitted`/interpreting (não em `_received`). `MOTION_SCENE_ANCHOR_UNVERIFIED`
entra no repair local (limpa âncora/phrase sem cue) no accept e antes do
storyboard.

## 26/11/2026 — repair: event kind compatível com CHECK do lab

Receipt de repair usava `plan.repaired` / `plan.replanned` / `plan.repair_failed`,
rejeitados pelo CHECK de `creation_lab_events` (só draft|attachment|…|effect|…).
Após repair local válido a peça caía em `MOTION_EXECUTION_FAILED`. Kinds:
`effect.plan_repaired|replanned|repair_failed`.

## 26/11/2026 — plan_motion não fail-closed antes do repair

`plan_motion` deixava de chamar `validate_declarations` (gates de som/EDL)
antes de `accept_construction_plan`. `MOTION_EDITORIAL_SOUND_ACTION_REQUIRED`
reparável (snap/omit/replan) matava a peça sem receipt de repair.
Validação+repair ficam só no accept.

## 26/11/2026 — lab: quadros antes do MP4 (PRD direto)

Origin `lab`: `storyboard=true` com `automatic_plan` (sem plan/render
checkpoints). UI do creation-lab mostra a grade de quadros; aprovar → render
MP4. WhatsApp/PRD permanece MP4 direto. `lab_settings` liga
`motion_storyboard_enabled`. Schema permite automatic+storyboard sem
`review_checkpoints`.

## 26/11/2026 — inventário fechado R1–R10 (resto Maestros in-scope)

Os “14” não eram o §8 completo. Inventário fechado + implementação R1–R10:
preflight, hierarquia processo>brief>modelo, arco prep/acento/repouso,
evidence real, stagger multi-palavra, code-motion, sound fases, learning
`authorize_lesson`, QC graduado off-default, anti style-drift no prompt.
Veredito WA E2E continua adiado. Spec:
[inventario-fechado](design/motion-maestros-inventario-fechado-2026-11-26.md).

## 26/11/2026 — items 4–14/14: Veredito→stock (processo Maestros no lab)

(4) `motion_veredito` A/R/M → PieceDecision WhatsApp. (5) Capricho docs-only.
(6) `motion_learning` propostas D7 sem auto-apply. (7) identity_id obrigatório.
(8–9) operation/format M01–M05 já no editorial; confirmados no catálogo.
(10) `motion_stages` plan→veredito. (11) samples adaptativos (inspection).
(12) sound layers/riser-click pin. (13) `motion_subtitles` suppress.
(14) stock §7b eligibility. Spec:
[process-gaps-14](design/motion-maestros-process-gaps-14-2026-11-26.md).

## 26/11/2026 — item 3/14: correção por trecho no gallery path

`correction_contract` entra no freeze da gallery; `correction_scope` prioriza
gap #1 de implementação (não direction/material) por severidade/`at_ms`.

## 26/11/2026 — item 2/14: critic cego + gap #1 (direction-loop-v2)

`motion-direction-loop-v2`: feedback de replano carrega só o gap #1 (severidade
então `at_ms`); `blind_critic` no receipt; prompt de review proíbe CoT/HTML do
builder; teto S/M/L pinado (Café=S→1). Compatível com snapshots v1.

## 26/11/2026 — item 1/14: loop de reparo do plano (Gauntlet pré-peça)

Gates de plano com `plan_repair_contract` (gallery): até 3 reparos locais
determinísticos (SFX snap/omit, pin omit, EDL crop Δ≥0.04, duration/style/asset);
senão 1 replano pago com `plan_repair_feedback`; fail-closed só contrato/budget.
Receipts `plan.repaired` / `plan.replanned` / `plan.repair_failed` + effect
`correct` purpose `plan_repair`. Catálogo dos 14 gaps em
[process-gaps-14](design/motion-maestros-process-gaps-14-2026-11-26.md).
Veredito=#4 via WhatsApp; Capricho=#5 docs/CI only. Sem Café regen.

## 25/11/2026 — plan decode: clamp boxes antes do schema (MOTION_AI_RESPONSE_INVALID)

Causa da peça Café `run.failed` / `MOTION_AI_RESPONSE_INVALID`: ellipse
`cena4-campo` com `x+width>1`. Decode validava o JSON da AI antes do normalize.
Agora `maybe_fit_video_boxes` encolhe viewport/layers ao canvas (origem
preservada) antes do pydantic; normalize completo (beats) continua após expand
compact. Sem regenerar Café aqui.

## 25/11/2026 — intent: SKU incerto não repergunta formato

Pedido `content_request` com formato claro (ex. Reel) e offering Jev abaixo do
limiar segue como peça da marca (`decision=none`), em vez de `clarify` com a
pergunta genérica de formato. Instrução do offering: marca sem item → `none`.

## 25/11/2026 — B5 person matte + identities multi-ACTIVE

Código: `cafe-pausas-calm-v1` e `cafe-pausas-promo-v1` ACTIVE; `resolve_identity`
pela instrução (pausa/calmo → calm; dinâmico/cortes/promo/lista → promo);
ambíguo → default calm. Envelope congela chrome/dials/mood da identity escolhida;
candidate/inválida continua fallback no mesmo kit.

B5: contrato `motion-person-mask-v1`, adapter local `local-ellipse-v1` (gated,
claim antes de IO, restore selado), M02 só com matte ready + mundo full-bleed +
região protegida; guarda `person-mask-v1.js` no seek externo (limpa → guards →
reaplica → oclusão). Sem rembg/ML, sem inventar pessoa, sem Café regenerado.
Flags em `.env.example` desligadas por default. D7 permanece fora.

Validação focada: unit gallery + person_mask + editorial; Node person-mask 100%
linhas/branches/funções; serviços novos 100% linhas/branches. Aceite audiovisual
e CI global continuam gates abertos. Detalhe: gallery §0 + sequência B5.

## 25/11/2026 — identities: vários modos ACTIVE; resolve por mensagem (docs)

Decisão do titular: identity ≠ um jeito eterno por negócio. Kit expõe **vários**
modos ACTIVE (calm, promo/`med`–`high`, …); a mensagem escolhe; ambíguo → default.
Travamento só em `cafe-pausas-calm-v1` / `low` foi atalho da fatia 0, não regra
permanente. Ensaios anteriores a 25/11 **não** estavam limitados por esse dial.
Implementação de multi-ACTIVE + B5 na entrada seguinte deste changelog.
Detalhe: [gallery §0](design/motion-creative-gallery-kit-envelope-2026-11-25.md).

## 25/11/2026 — implementação técnica 0 → B4; aceite audiovisual pendente

Evidência final desta mudança: **469 testes Python focados**, **305 testes Node**
e **8 integrações PostgreSQL `_test`** passaram. Subconjunto de 127 testes dos
11 services/adapters medidos: **100% linhas e branches**; Node: **100% linhas,
branches e funções**. Mypy focal: 13 arquivos sem erro. Ruff: 48 arquivos Python
tocados limpos e formatados. `git diff --check` limpo. `make ci` interrompido por
62 lints globais preexistentes, sem atestar cobertura global do projeto.

Autorização do titular: avançar em código sem regenerar Café nem gastar providers;
parar antes de B5. A fila tem contratos e execução inicial em services, sem novo
runner, sem IO em workflow, sem troca de kit. Galeria: freeze por schema/hash e
enter/exit por dial corrigidos; photo-only fora desta linha; AGENTS sem estado ativo.

- D1/D2: checklist de 10 itens com evidência real, archetypes soft e spine congelada.
- D5/D6: edit_plan contíguo, spine/pacing/formato, scene-record e âncoras verificadas;
  warning de variedade chega ao critic. Schema compacto preserva esses campos.
- B1: um replano de direção no mesmo run/atividade Temporal, receipt auditável antes
  do builder, efeito `correct` com purpose `direction_replan`, teto e budget originais.
  Checkpoints humanos conservam handoff explícito; não são pulados pelo loop.
- B2: progressão entre terços, estados/deltas e stagger observado na timeline real.
- Stock: Pexels **desligado por default**, credencial + reserva/budget explícitos;
  uma busca limitada por run, query atmosférica pinada por mood, claim antes da rede,
  proveniência e bytes criptografados, restore sem redownload. Nunca identidade.
- B3/D3: EDL com mudança real de crop/layout/span; mood, drop da música automática,
  duck existente, SFX ligados à ação. Seleção explícita conserva timing; riser/click
  sem pin são skip. Escuta humana pendente.
- B4/D4: até 64 samples, duas janelas adaptativas, QCR de complemento/texto/hold/
  headline/orçamento de leitura e margem real no DOM. Correção por trecho conserva
  os gates existentes. D7 e B5 **não implementados** nesta mudança.

Evidência: 8 integrações PostgreSQL dedicado `_test`; 305 testes Node com 100%
linhas/branches/functions; módulos novos medidos com 100% linhas/branches; mypy
focado passou. `make ci` ainda encontra 62 lints preexistentes fora do recorte.
Relatório final de contagens e comandos no design da sequência B.
Chromium real: 360 frames, seek reverso, stagger, texto/cor alterados rejeitados;
MP4 técnico em `.local/evals/maestros-process-contract-20261125/technical-proof.mp4`.
Esse ensaio sintético **não é** peça do Café nem aprovação de qualidade criativa.

Parcial: sem score perceptual certificado, OCR geral, detecção automática de faces
no stock, count-up/overshoot completo, learning D7 ou aceite audiovisual do cliente.
Chrome/settle/accent_strength permanecem parcialmente no critic; não declarar
paridade visual concluída. Renderer precisa de nova qualificação/pin para propagar
os novos códigos estáveis; não houve deploy ou rebuild de imagem nesta mudança.

## 25/11/2026 — correções contratuais da galeria e D1/D2

Freeze corrigido: schema + hash persistido, sem re-resolver contra registry,
regras ou kit vivos. Enter/exit usa enter_ms capturado ± meia largura da faixa
low/med/high, limitado à faixa correspondente. 30 testes de galeria passaram,
100% linhas/branches; mudanças posteriores de registry não invalidam o resume.
Photo-only permanece sem brief; nota de fatia ativa retirada de AGENTS.md.

D1: novo contrato de checklist com 10 checks, evidência atual de três terços e
bordas; complement sem transcript fica não aplicável, nunca presumido. D2:
archetypes soft dentro da identity calma, spine curta capturada e consulta do
último snapshot visível do mesmo negócio para evitar repetição. Fixtures locais,
nenhuma chamada paga ou geração Café. Detalhes, testes e limites nos designs da
galeria e D1–D7. Execução audiovisual dos dials/chrome/pacing continua nas fatias
correspondentes; aceite humano e B5 permanecem separados.

## 25/11/2026 — galeria/creative_brief: primeira fatia de implementação

Autorização vigente: implementar paridade de processo, começando pela galeria;
regenerar Café somente a pedido explícito. Novas capturas de vídeo no fluxo
compartilhado lab/mensagem resolvem `motion-creative-gallery-v1` a partir dos
**overrides confirmados** do kit. Identity calma ACTIVE; promo continua candidate.
Brief + hash persistidos no snapshot e em trace criptografado
`stage=creative_brief, slot=evidence`, na transação existente de contexto/evento.
Retomadas conservam o envelope; snapshots históricos e photo não são promovidos.

Plano declara envelope/hash; validação antes do provider, no plano e no review
recusa drift. Música automática usa o mood como chave de cache/prompt, preservando
silêncio explícito, credenciais, orçamento e duck existentes. Guarda pinada no
seek compartilhado por storyboard/render confere fonte, cor e tamanho do texto
executado. Contratos de crop/full-bleed, Temporal, identidade durável e kit intactos.

Estado: implementação técnica inicial, **não paridade concluída nem aceite visual**.
Ainda precisam fechar enforcement perceptual de todos os dials/chrome/pacing,
D1, D2, D5/D6 e B1–B4 na ordem solicitada; stock gated depois de B2; B5 exige
OK humano nos MP4s. CI global e aceite audiovisual continuam gates abertos.
Validação: 181 testes Python, 301 Node, 6 integrações PostgreSQL `_test` e
prova Chromium sintética aprovados. Cobertura dos módulos novos: 100% de linhas
e branches; CI global ainda para em 62 lints remanescentes (70 no HEAD isolado).
Evidência e limites no design da galeria; nenhum Café, fornecedor pago, reload
ou deploy executado nesta mudança.

## 25/11/2026 — D1–D7 + galeria (docs)

- Galeria kit envelope + D1–D7 (design bar, archetypes, som, QCR, edit_plan,
  scene-record, learning) especificados. Sem código.
  [d1-d7](design/motion-maestros-processo-paridade-d1-d7-2026-11-25.md) ·
  [gallery](design/motion-creative-gallery-kit-envelope-2026-11-25.md).

## 25/11/2026 — stock Pexels complemento gated (docs)

- Política: kit primeiro; Pexels/similares só atmosfera com proveniência se
  inventário insuficiente; nunca identidade do cliente. Sem API nesta entrada.
  [fluxo-completo §7b](design/motion-maestros-fluxo-completo-extracao-2026-11-25.md).

## 25/11/2026 — extração fluxo Maestros completo (docs)

- Inventário máximo: fases maestro-video→lab, Finalizador M01–M05,
  SECTION/EDIT_STYLES, scene-record, Gauntlet/QCR/Veredito, áudio, checklist.
- Geração Café suspensa. Sem código.
  [fluxo-completo](design/motion-maestros-fluxo-completo-extracao-2026-11-25.md).

## 25/11/2026 — Programa A Maestros (HTML quality floor)

- `validate_frame_occupancy` no fim de `validate_development`: abertura cover
  full-bleed ≥800ms; PIP área<0.55 sem fundo lavagem (`COLLAGE_BACKGROUND`).
- Anti-(21) skill-v24 + review direction; `EDL_COSMETIC` exige crop perceptível.
- `sample_times`: bordas de cena + densificação ≤64 em video unlocked.
- repertoire-v7 `development-plan` cover→detalhe→CTA; hashes skill/repertoire.
- Fatia 5 (máscara de pessoa) adiada até OK humano nos MP4s 1–4.

## 25/11/2026 — video-reel-v4: SVG case + readable fade/settle

- Guard: graphic SVG via `tagName.toLowerCase()` (DOM devolve `svg`).
- `overlayArea` ponderado por opacity; gates de geometria/contraste só com
  opacity≥0.95; inset 16px do scrim só com translate settled (|xy|<0.5).
- Removido scrim-sync `display:none` (quebrava transform em t=0).
- Resume Café `60870285…` → `/tmp/lab-resume/resume.mp4` (11.2s, 720×1280).

## 25/11/2026 — UNPLANNED_OVERLAY chrome transparent

- HTML video: limpa background/border em html/body/main antes do render.
- Skill v24 + decode/orchestrator. Scrims de texto intactos.

## 25/11/2026 — renderer image + audio-video.cjs

- Causa: `audio.cjs` v3 faz `require('./audio-video.cjs')`; imagem pinada
  só tinha runner/audio → falha opaca `EXECUTION_FAILED`.
- Pin `19836aed…` com o módulo; `RUNNER_FAILURES` + passthrough
  `MOTION_RENDER_*`/`MOTION_VIDEO_*`; assets exigem `audio-video.cjs`.

## 24/11/2026 — EDITORIAL unlocked = OR (PIP|imagem|graphic)

- Bug: `validate_development(unlocked)` exigia graphic móvel **e** PIP/imagem.
- Contrato: >=2 assinaturas e ao menos um modo. Locked C mantém AND.
- Plano Café com PIP+foto passa.

## 24/11/2026 — continuidade estrutural no decode (riscos pós-design)

- `motion_video_continuity`: hold em buracos de beat; related texto→vídeo;
  piso bar/imagem auxiliar; dissolve sem plano → cut. Hook no
  `decode_construction_plan` quando design schema ativo.
- Teaching (18)/(19)/(20) + generation/repertoire rules. Café simulado: dev OK.

## 24/11/2026 — schema design em reel-v3/v4 (causa real DESIGN_REQUIRED)

- Bug: `allow_video_design` só para reel-v2; v3/v4 geravam sem campo `design`
  no structured output e falhavam no validador.
- Fix: `design_schema_enabled` (v2–v4) + `pinned_design_version` (v1/v2);
  generation contract aponta video-design-v2; skill beats de layer cobrindo cena.
- Não é engessamento novo — alinha o wire ao contrato já existente.

## 24/11/2026 — teaching design-v2 (anti-17, sem engessamento)

- Causa: plano Café sem `video_layout.design` → `MOTION_VIDEO_DESIGN_REQUIRED`.
- Skill-v24: seção + esqueleto JSON + anti-(17). Repertoire-v7:
  `development-plan` em `video-design-v2`; rules/README alinhados.
- Sem novo gate / auto-fill. Pins skill/repertoire atualizados.

## 24/11/2026 — quality lock completo (video+photo teaching)

- Música video = ElevenLabs; handoff dissolve/fade com plano; SVG graphic no
  runtime capabilities-v3 / guarda reel-v4.
- Repertoire video-v7: svg-accent + 2 frames `finish_reference_only` +
  anti-(12)/(15)/(16)/(17). Skill video-v24.
- Photo: skill-v23 + repertoire-v13 (progressão perceptual + anti-(12)).
- Pronto para peça nova após `make creation-lab`. Aceite Café = titular.

## 24/11/2026 — desengessar qualidade (video edit-v4 / photo polish-v8)

- Doc: [desengessar](design/motion-qualidade-desengessar-2026-11-24.md).
- Video novas: edit-v4, reel-v3, design-v2, skill-v23, repertoire-v6
  (dissolve/fade, layers ricos, silent speed, development ampliado).
- Photo novas: polish-v8, photo-polish-v6.js, skill-v22 (contain deliberado,
  holds/energia related). Segurança confirmada pelo titular intacta.
- Replay de pins anteriores preservado. Sem MP4/paga nesta fatia.

## 24/11/2026 — video-reel C: capacidade declarada e verificação

Implementado em código para novas capturas: `motion-video-reel-v2`,
`motion-video-edit-v3`, `video-design-v1`, `instagram-reel-video-v22`,
`business-video-reel-v5`, geração `proposed-video-output-v3` e mixer
`motion-audio-v3`. A/B mantêm seus contratos e bytes; ausência de pin não
promove replay. Esta mudança trata exclusivamente de vídeo; alterações
paralelas de photo-polish no workspace são preservadas, fora deste recorte.

O plano declara grafismos, imagens auxiliares e viewport/PIP. Runtime próprio
executa essas camadas, crop e relógio da EDL; guarda V2 verifica execução e
recusa pintura não declarada. Cover continua quando escolhido, além de logo do
kit, texto puro legível/scrim e scene-visibility. Desenvolvimento exige mudança
sustentada de composição e grafismo realmente exposto, não escondido atrás da
fonte. Review `adequate` recusa o anti-padrão take+texto+crop mínimo.

Remonte com áudio admite cortes com margem de 120ms em silêncio medido ou
intervalos ASR confiáveis; risco retorna `MOTION_VIDEO_SPEECH_CUT_UNSAFE`.
Saída pode encurtar: vídeo, áudio original, música e restauração do checkpoint
usam a mesma duração/EDL. Mix usa seleção autorizada ou cache do mesmo negócio,
com reserva zero, duck somente na música e SFX CC0 já existentes. Cache vazio
registra indisponibilidade; este caminho nunca chama o provedor de música.

Temporal, identidades duráveis, audit/outbox, RLS e HTML/Chromium/FFmpeg
permanecem. Sem chamada paga, compra, captura do Café, deploy ou reload.
Testes técnicos não constituem E2E nem nota perceptual. MP4 autorizado e revisão
do titular vs 41 refs/Maestros continuam pendentes. Detalhes e validação no
replanejamento de qualidade de 24/11.

Validação: 179 testes Python do recorte (100% linhas/branches em cinco serviços),
299 Node (100% linhas/branches/funções nos oito módulos medidos), 12 integrações
PostgreSQL `_test`, quatro provas Chromium sintéticas e uma prova FFmpeg de áudio
passaram. Ruff/formato do recorte e mypy de 11 módulos passaram. Trinta assets
históricos A/B conferidos byte a byte, intactos. `make ci` segue bloqueado por
66 lints preexistentes; 20 falhas unitárias antigas de feedback/áudio foram
reproduzidas em HEAD isolado. Regressão ampla final: 1867 passaram e somente essas
20 falharam (mesmo conjunto de HEAD). CI/cobertura globais e aceite audiovisual pendentes.

## 24/11/2026 — photo-reel: polish-v7 grafismo declarado (allowlist)

- Novas capturas photo: `motion-photo-polish-v7`, guarda `photo-polish-v5.js`,
  skill `instagram-reel-photo-v21`. T3 cego substituído por allowlist de
  `role=graphic`; residual sem id no plano ainda falha DECORATION.
- Replay v1–v6 / `photo-polish-v4.js` / photo-v20 intactos. Video-reel
  (v22 etc.) não alterado nesta fatia. Testes unitários do polish/skill/intent;
  browser sintético `motion_photo_polish_v7.cjs` (Chromium local).

## 24/11/2026 — video-reel: replano por qualidade (fim das proibições-teto)

- Norte = máxima qualidade (41 refs + Maestros); remover vetos de grafismo
  (vídeo + photo T3/`DECORATION_FORBIDDEN`), remonte cego e VR6 omissa.
- Café freeze reaberto para capacitar decoração declarada.
- Doc/prompt:
  [qualidade-replanejamento](design/motion-video-reel-qualidade-replanejamento-2026-11-24.md).

## 24/11/2026 — Fatia C autorizada após rejeição do MP4 Fatia B

- Titular rejeitou `versao-1 (16)` / `8ab63903…` (~30–40% vs propaganda, não ~70%).
- Fatia C documentada em [slice-c](design/motion-video-reel-v1-slice-c.md) com prompt.
- Sem código, chamada paga ou MP4 nesta entrada.

## 24/11/2026 — correção do padding final da EDL (v2)

Run `e5cbf795-c5a7-5506-a275-e184fa7470d3` falhou com
`MOTION_VIDEO_EDL_INVALID`: saída 11200ms, fonte medida 11176ms; cena final
6780–11200ms com in/out 6780–11176ms. A diferença de 24ms é arredondamento
para frame de saída, não corte de fala. O runtime já limitava o seek ao fim
real da fonte, mas o gate do plano v1 exigia durações exatamente iguais.

Novas capturas usam `motion-video-edit-v2`, `instagram-reel-video-v21` e
`business-video-reel-v4`. Somente a última cena pode terminar 1–34ms antes
na fonte, com source_out_ms exatamente igual a source.duration_ms medido pelo
servidor. Sem tolerância em cenas internas, fonte sem duração, fim inventado,
speed ramp ou alteração do áudio. V1/v20/v3 e guarda JS mantêm bytes/pins;
replay v1 continua com o gate original. VR1–VR3, scrim, texto puro, visibilidade
e photo polish permanecem intactos. VR6 continua indisponível.

Validação sintética: 154 testes, 100% linhas/branches nos cinco serviços
medidos (277 statements/122 branches), sem exclusões. Casos de 1/24/34ms,
fonte silenciosa/com áudio, replay v1 e rejeições de cortes internos/fins
não verificados/35ms cobertos. Ruff e mypy do recorte passaram. Mais 32 testes
de wiring/staging e 12
integrações em PostgreSQL dedicado `_test` passaram, com roles restritas e
fornecedores simulados. `make ci` segue nos 66 lints preexistentes. Todos os
193 assets presentes no índice antes desta correção continuam byte a byte iguais.
Revalidação somente em memória do plano capturado: v1 rejeita, v2 passa os
gates de vídeo A+B; isso não é aceite audiovisual.
Run e snapshots do cliente não foram alterados; sem chamada paga, reenvio,
render ou novo MP4. Aceite audiovisual permanece pendente. Worker local
reiniciado com zero runs
ativos: PID 97278 → 3169, carregando v2/v21/v4. Imagem do renderer mantida,
pois a guarda JS não mudou. Pollers workflow/activity do PID 3169 confirmados.
Nenhum snapshot antigo foi promovido.

## 24/11/2026 — lab: Fatia B aplicada (worker + renderer)

- Worker reiniciado com v20/edit-v1; renderer
  `sha256:1e2ecee84e9df1e3b27faf0994dc036782eec67f0bff751301ac7c5d5cf30077`.
- Sem chamada paga ou MP4. Aceite E2E pendente.

## 24/11/2026 — Fatia B: EDL e crop declarados, VR6 indisponível

Implementada extensão pinada `motion-video-edit-v1`, skill
`instagram-reel-video-v20` e repertório `business-video-reel-v3` para novas
capturas. O contrato/guarda VR1–VR3 e scene-visibility-v1 permanecem intactos;
replay sem extensão B não recebe EDL nem regras novas. Photo-reel Café e bytes
polish photo v1–v6 continuam congelados.

B exige pelo menos duas cenas contíguas com funções editoriais distintas,
in/out explícitos na fonte, intenção de crop e corte perceptível entre cenas.
Cada segmento tem pan/scale linear declarado; play-through com só troca de
texto falha. A guarda confere tempo real da fonte e matriz de crop em todo seek,
inclusive reverso, além da guarda A de cover, logo, texto puro e scrim estável.
Não libera grafismos ou assets extras. Storyboard e render compartilham a
mesma montagem; hash do código executado permanece na identidade durável.

Escopo conservador de fala: com áudio original, EDL usa intervalos contíguos
da fonte e cortes de reenquadramento; não elimina palavras nem remixa a faixa.
Sem áudio, permite remonte temporal. Duração final igual à original nesta
versão. Trims/remonte temporal com fala e duração reduzida são trabalho futuro,
não promessa desta entrega. VR6 tem estado capturado
`unavailable / edl_music_mix_not_qualified`: sem música/SFX novos ou provedor.
O mixer existente preserva uma única faixa original e não foi estendido nesta
fatia; biblioteca existente não equivale a mix qualificado para EDL.

Validação: 591 testes aprovados e duas falhas de áudio preexistentes,
reproduzidas em checkout isolado de HEAD; 100% linhas/branches nos oito módulos
Python medidos (696 statements/302 branches), sem exclusões novas. 295 testes
Node aprovados, 100% linhas/branches/funções nos seis módulos medidos. Dez
integrações em PostgreSQL dedicado `_test`, roles restritas e fornecedores
simulados passaram. Três provas Chromium sintéticas passaram (B, A e
scene-visibility), sem MP4. Ruff/formato do recorte e mypy de sete módulos
passaram. `make ci` continua bloqueado nos mesmos 66 lints preexistentes;
CI integral/cobertura global permanecem pendentes.

Pins e limites detalhados em `docs/design/motion-video-reel-v1-slice-b.md`.
Sem chamada paga, captura do cliente, deploy/reload ou novo MP4. Não há aceite
E2E: depende de execução posteriormente autorizada e revisão do titular.

## 24/11/2026 — Fatia B autorizada após rejeição criativa do MP4 Fatia A

- Titular rejeitou `versao-1 (15).mp4` / run `86990c48…` (gates A ok, peça rasa).
- Fatia A mantida; Fatia B (VR4–VR5; VR6 condicional) autorizada em
  [slice-b](design/motion-video-reel-v1-slice-b.md), com prompt para implementação.
- Sem código, chamada paga ou novo MP4 nesta entrada.

## 24/11/2026 — runtime de visibilidade por cena, além da orientação

Implementado `motion-video-scene-visibility-v1`, com código/hash pinados no
snapshot de novas capturas vídeo. O executor aplica display:block no scrim da
cena ativa e display:none nos demais, antes e depois do seek do modelo. Assim,
o texto ativo é mensurável e o código gerado não deixa scrims de outras cenas
sobrepostos. O runtime resolve todos os text_element_ids e exige pais exclusivos;
DOM ausente/duplicado, pais compartilhados ou conteúdo extra falham com
MOTION_VIDEO_SCENE_SCOPE_INVALID. Não oculta nós desconhecidos nem modifica
beats, opacidade, fonte, posição, vídeo, logo ou o plano.

Storyboard e render usam o mesmo serviço de montagem: implementação → escopo
de cena → guarda vídeo v1 intacta. O hash do scene_init executado continua na
identidade durável do efeito. Contrato ausente preserva bytes de execução antigos;
previous não ganha o runtime retroativamente. Photo não recebe esse contrato.
Skill v19 e repertório v2 permanecem pinados sem mudança de bytes. Não é mais
uma tentativa de resolver esta falha apenas por prompt.

Validação: 451 testes Python, 291 Node e oito integrações em PostgreSQL `_test`
com roles restritas/fornecedores simulados. 100% linhas/branches nos seis módulos
Python medidos (551 statements/238 branches), incluindo o novo serviço; 100%
linhas/branches/funções no novo JS e nos quatro módulos Node do renderer. O
Makefile inclui o runtime novo na cobertura, sem exclusões. Chromium reproduz
o problema em duas cenas, cobre 337 instantes e seeks reversos/fronteiras,
e mantém rejeições de BR, grafismo desconhecido e pai não exclusivo. Prova local
adicional com o código capturado do run `3e690872…`, mídia sintética e runtime
pinado: 345 seeks passaram, sem MP4. Isso não é aceite audiovisual.

Ruff/formato do recorte passaram. Mypy aponta somente a chamada preexistente sem
tipo a feedback_context em motion_context; CI integral/cobertura global seguem
pendentes. make ci continua bloqueado nos 66 lints preexistentes.
Imagem local derivada do digest anterior foi construída copiando só runner.cjs,
sem credenciais, conteúdo do cliente, novas dependências ou download de base.
Hash interno e código específico de scope foram verificados em contêiner sem
rede. Aplicada no lab após verificar zero runs queued/running: pin local atualizado
para sha256:b4d0352f0403cfe5f1d2e4e387136f78afadf137a7e1dac19f8cfa92c498344b;
worker dedicado reiniciado (PID 68650), com pollers workflow/activity confirmados.
Imagem anterior preservada; nenhum run submetido ou repetido.
Sem chamada paga, reenvio do run, alteração de snapshots ou Fatia B/VR4–VR6.

## 24/11/2026 — video-reel v19: texto puro e diagnóstico seguro do renderer

Run `360588a6…` com v18/v2 passou por plano/implementação e falhou no render.
Simulação local com mídia sintética isolou `<br>` em cena2-convite/cena2-cta:
a guarda exige children.length=0 e recusa os textos no primeiro frame visível.
Substituir apenas os BR em memória eliminou a rejeição nos instantes examinados;
nenhuma alteração foi feita no run. Fundo de leitura e ausência de hastes já
estavam corretos nesta candidata.

Nova skill pinada `instagram-reel-video-v19` exige textContent sem elementos
filhos (incluindo BR/SPAN), com quebra natural ou nova linha real + pre-line
quando houver múltiplas linhas. Mantém medições de texto/scrim, VR1–VR3 e CTA.
Replay v16/v17/v18 permanece com seus pins. Repertório v2 e guarda DOM intactos.
O runner agora traduz somente seis códigos exatos da guarda vídeo recebidos do
Playwright para o protocolo de erro, e o adapter aceita os mesmos códigos.
Prefixo conhecido de page.evaluate é tratado; stacks/conteúdo não são emitidos.
Erros desconhecidos continuam MOTION_RENDER_EXECUTION_FAILED; photo não ganha
novos códigos ou regras. Isso diagnostica a recusa, não aprova a composição.

Validação: 405 unitários Python, 286 Node e oito integrações locais em PostgreSQL
`_test` com roles restritas/fornecedores simulados. 100% linhas/branches nos cinco
módulos Python medidos (adapter HTML, skills, repertoire, video_reel e
video_requests: 522 statements/228 branches); 100% linhas/branches/funções nos
quatro módulos Node medidos, incluindo runner. Sem exclusões novas. Chromium
executa exemplo v19 com texto puro multilinha, todos os frames/seeks reversos,
e recusa BR/SPAN; o erro real atravessa o mapeamento seguro. Duas falhas de áudio
na seleção ampliada foram reproduzidas no índice anterior isolado; não mascaradas.
Ruff/formato e mypy do recorte passaram; make ci segue bloqueado nos 66 lints
preexistentes. CI integral/cobertura global continuam pendentes.

Dos 184 arquivos históricos comparados, só runner.cjs mudou, para diagnóstico;
183 assets/validador permanecem intactos, inclusive skills antigas, repertório,
guarda e polish photo. Sem chamada paga, MP4, reload ou alteração de snapshots.
Aplicação operacional requer worker com v19 e imagem do renderer reconstruída
com o novo runner, usando seu digest explícito; não foi feito deploy. Imagem
antiga mantém o diagnóstico genérico. Sem Fatia B/VR4–VR6 ou aceite E2E.

## 24/11/2026 — video-reel v18: fundo de leitura e overlays compatíveis com DOM

Run `c516f97b…` com v17/v2 passou pelo plano e implementação, mas terminou em
MOTION_RENDER_EXECUTION_FAILED, sem versão MP4 registrada. Diagnóstico local em
Chrome com mídia sintética reproduziu fundo de leitura alpha≈0,04 aos 33ms
(mínimo 0,75) e hastes rejeitadas como UNPLANNED_OVERLAY aos 650ms. O fundo
multiplicava seu alpha pelo fade do texto; declarar role=graphic não autoriza
esse overlay na guarda vigente. O código genérico não identifica por si só
qual foi a primeira falha no ambiente original.

Nova skill pinada `instagram-reel-video-v18` orienta planejar apenas gravação,
logo e textos com seus scrims, sem hastes/grafismos decorativos. A implementação
mantém alpha do scrim em .75–.8 enquanto texto opacity>0 e opacity=1 no pai;
fade só no próprio texto. Exemplo JS pinado na skill posiciona o fundo por
left/top absolutos, preserva translate/opacity do texto e não acumula deslocamento
em seeks reversos. Quando o texto é exatamente invisível, o fundo pode ser
transparente. Não remover do HTML, às escondidas, elementos de um plano aprovado.

Validação: 201 unitários, 100% de linhas/branches nos serviços motion_skills,
motion_repertoire, motion_video_reel e motion_video_requests (178 statements,
78 branches), sem exclusões. Teste Chromium executa o JS extraído da skill em
todos os 91 instantes de frame e seeks reversos; rejeita scrim com fade, fade no
pai e haste declarada no plano. Sem vídeo de cliente, MP4 ou provedor no teste.
183 arquivos históricos de assets/validador comparados: bytes intactos, incluindo
polish photo, repertório v2 e guarda DOM. Replay v16/v17 preservado.
Oito integrações passaram em PostgreSQL dedicado `_test`, roles restritas e
fornecedores simulados. Ruff/formato do recorte e mypy de motion_skills passaram.
`make ci` continua bloqueado nos 66 lints preexistentes;
CI integral e cobertura global 100% permanecem pendentes.

Sem alteração de validate_video_reel/DOM, contratos, runner ou código do run.
Sem VR4–VR6/Fatia B, chamada paga, reload ou novo MP4. Novas capturas precisam
carregar o código atualizado; snapshots antigos não são promovidos. Aceite E2E
continua dependendo de execução autorizada e revisão do titular. O diagnóstico
genérico do renderer permanece; propagação segura de códigos é trabalho separado.

## 24/11/2026 — video-reel v17: transform próprio em cada texto

Run `028a10c5…` confirmou v16/v2 e wiring automático ativos, mas os dois textos
da cena final usaram enter → hold → exit, sem transform. Deslocamentos de
entrada/saída e das hastes não substituem essa fase no próprio texto.
Nova skill pinada `instagram-reel-video-v17` explicita a obrigação para cada
text_element_id, inclusive título/CTA finais, e inclui beats JSON canônicos
com enter → transform → hold → exit. Transform linear/visível desloca ≥4px;
CTA preserva hold ≥1500ms. Exemplo e plano de duas cenas passam pelo gate real.

Validação: 199 unitários e oito integrações em PostgreSQL dedicado `_test`,
roles restritas/fornecedores simulados; 100% linhas/branches nos serviços
motion_skills, motion_repertoire, motion_video_reel e motion_video_requests
(178 statements/78 branches), sem exclusões. Regressão recusa falta de transform
em cada texto isolado e nos dois juntos, mesmo com grafismo animado e enter/exit
com deslocamento. Payload real transmite a orientação; replay v16/v2 preservado.
182 arquivos históricos de assets/validador conferidos byte a byte: intactos.
Ruff do recorte passou; `make ci` permanece bloqueado nos 66 lints preexistentes.
CI integral e cobertura global 100% continuam pendentes.

Sem alteração do gate/DOM, repertório v2, contratos de captura ou photo polish.
Sem VR4–VR6, nova chamada paga, alteração do run, reload ou MP4. A nova skill
vale para novas capturas com código atualizado; replay não promove v16 para v17.
Aceite audiovisual depende de execução autorizada e revisão do titular.

## 23/11/2026 — video-reel: orientação por cena e captura automática do lab

Implementado `instagram-reel-video-v16` com SHA fixo: cada cena declara VIDEO
`assets/source.mp4` e IMG `assets/logo.png`, IDs locais em video_layout e
staging; não herda nós da cena anterior. Briefing soft pode usar uma cena
contínua. Multi-cena repete nós, preservando tempo absoluto/áudio da gravação.
VR3 mantém enter/exit nas fronteiras, sem hold fantasma e CTA visível ≥1500ms.
A orientação adicional de uso do repertório fica na skill v16: os bytes/pins
já capturados de `business-video-reel-v2` permanecem intactos para replay.

LabMotionRequests prepara novos pedidos com vídeo para planejamento automático;
`proposed-video-output-v1` deriva do contrato produtivo da Fatia A, com validação
automática antes da implementação, sem alegar aprovação humana ou inserir
checkpoints. Captura quality-v2, staging-v1 e `business-video-reel-v2`. Evidência
usa o frame inicial (0ms), já amostrado pelo preparador, sem inventar observações
sobre o vídeo. `previous` não é promovido: v15 sem repertório, v15/v2 e v14/v1
mantêm os snapshots. Photo e seus contratos/polish v1–v6 permanecem intactos.

Validação: 192 unitários do recorte e oito integrações locais em PostgreSQL
`_test`, roles restritas e fornecedores simulados. 100% de linhas/branches em
motion_skills, motion_repertoire, motion_video_reel e motion_video_requests
(178 statements/78 branches); motion_generation também atingiu 100% na suíte
ampliada. Todas as linhas/ramificações alteradas em schema/capture/wiring foram
exercitadas, sem exclusões. Isso não significa 100% dos módulos legados inteiros:
a medição ampliada com lab/context/schema ficou em 85,79%. Suíte ampliada:
1746 aprovados e 20 falhas, idênticas às reproduzidas no índice anterior isolado
(1737 aprovados). `make ci` bloqueado nos mesmos 66 lints preexistentes;
CI integral/cobertura global continuam pendentes. Ruff/formato do recorte passam.
181 arquivos históricos (assets e validador vídeo) comparados: bytes intactos.

Sem afrouxar validate_video_reel, DOM ou LAYOUT_REQUIRED; sem VR4–VR6/Fatia B,
chamada paga, reload ou novo MP4. Aceite E2E continua pendente de captura
explicitamente autorizada e revisão do titular.

## 23/11/2026 — video-reel: LAYOUT_REQUIRED multi-cena + repertório lab (só docs)

Run `da6dd899…` (skill v15) falhou: cenas 2+ sem video/logo nos `elements`;
`repertoire=None` no snapshot lab (staging não arma sem `propose_direction`).
Correção pendente: orientação por cena + wiring lab → v2. Sem afrouxar gate.
Ver [layout-per-scene](design/motion-video-reel-v1-layout-per-scene-2026-11-23.md).

## 23/11/2026 — reforço de orientação VR3, sem alteração do gate

Novas capturas usam `instagram-reel-video-v15` e, no staging padrão, o
`business-video-reel-v2` (revisão do v1). Pins de skill, manifesto e conteúdo
foram adicionados; v14/v1 permanecem carregáveis para replay. Repertório
explicitamente selecionado continua respeitado. As regras transmitidas exigem
que cada texto cubra a cena: primeiro beat enter em scene.start_ms, último
exit em scene.end_ms, continuidade, nenhum hold opacity=0 e invisibilidade
somente via enter/exit. CTA final com hold estável visível ≥1500ms entre ambos.
Exemplo canônico pinado no repertório é validado pelo gate existente.

`VIDEO_REEL_CONTRACT`, validate_video_reel e DOM guard permanecem intactos;
não há mudança nos bytes/replay photo polish v1–v6. Testes sintéticos reproduzem
a topologia de pausa/tempo/cta do run `853327f8…`, isolada e conjuntamente,
sem usar conteúdo do cliente nem alegar seus tempos intermediários exatos.
Validação: 118 unitários aprovados; 100% de linhas e branches nos serviços
motion_skills, motion_repertoire e motion_video_reel (174 statements/78 branches),
sem exclusões novas. Três integrações aprovadas em PostgreSQL dedicado `_test`,
roles restritas e fornecedores simulados. Ruff/formato do recorte e mypy desses
três serviços passaram (cache temporário limpo). Os 175 assets existentes,
contrato, validador e DOM guard foram comparados com o índice inicial: bytes
intactos. A suíte adicional contexto/photo teve 52 aprovados e 18 falhas;
as mesmas 18 falhas foram reproduzidas em checkout isolado do índice anterior.
`make ci` executado, bloqueado nos 66 lints preexistentes. CI integral e
cobertura global 100% continuam pendentes; não houve correções fora do escopo.

Sem VR4–VR6/Fatia B, chamada paga, captura, reload, MP4 ou aceite E2E.
Próximo passo depende de autorização para nova captura e revisão do titular.

## 23/11/2026 — video-reel: gate cinético recusou generate (só docs)

Run `853327f8…` com Fatia A ativa (`instagram-reel-video-v14` +
`motion-video-reel-v1`) falhou em `MOTION_VIDEO_KINETIC_TEXT_REQUIRED`: cover e
logo ok; textos com hold opacity-0 nas pontas. Sem afrouxar o gate; correção
pendente via skill/repertório. Ver
[kinetic-text-gate](design/motion-video-reel-v1-kinetic-text-gate-2026-11-23.md).

## 23/11/2026 — web lab: prévia pós-review sem parecer falha de sistema

No `local-spark-web`, copy do creation-lab deixa claro que
`artifact.recorded` é prévia técnica e que `MOTION_MANDATORY_REVIEW_FAILED`
mantém a versão para download sem seleção automática. Estados `failed` passam
a “Sem conclusão automática”; sem mudança de API, Temporal ou seleção.

## 23/11/2026 — video-reel Fatia A implementada: VR1–VR3; aceite pendente

Novas capturas vídeo usam contrato `motion-video-reel-v1`, skill
`instagram-reel-video-v14` e repertório staged `business-video-reel-v1`.
Plano e DOM exigem gravação full-bleed cover 9:16, logo autorizado discreto,
tipografia cinética legível sobre a ação e CTA estável ≥1500ms. Cartaz/janela,
label fixo hero e rodapé de slide são recusados. O briefing de pausa aconchegante
permanece soft. Storyboard e render usam a mesma guarda pinada e identidade de
efeito existente; snapshots antigos e polish photo v1–v6 não mudam.

Validação: 34 testes do contrato, serviço novo com 100% linhas/branches; Chromium
com material sintético e seeks completos/reversos; 284 Node; três integrações
PostgreSQL dedicado `_test` com roles restritas e fornecedores simulados. Ruff
do recorte e mypy do serviço novo passaram. `make ci` bloqueado nos 66 lints
preexistentes; os quatro erros mypy de context/AI e as 20 falhas existentes de
fixtures/diagnóstico continuam pendentes. Comparação em HEAD isolado confirmou
as falhas existentes; a suíte motion terminou com 1725 aprovados e essas 20 falhas.
140 arquivos históricos de assets foram comparados byte a byte com HEAD.
Não houve exclusões para elevar cobertura.

Sem VR4–VR6, música nova, TTS/avatar/Remotion, chamada paga, novo MP4 do cliente,
reload ou aceite E2E. Temporal e tetos 60s/50MiB/uma gravação preservados.
Aguardar autorização para **uma captura** e revisão humana; Fatia B somente
mediante novo pedido. Detalhes: [contrato da Fatia A](design/motion-video-reel-v1-slice-a.md).

## 23/11/2026 — ensaio video-reel v1: documentar gaps VR1–VR6, não implementar

- Diagnóstico de `versao-1 (13).mp4` (hash `04973908…`): cartaz/inset/label fixo;
  sem música/transições/motion; ~15–25% vs refs de propaganda.
- Backlog VR1–VR6 + prompt; photo-reel Café continua congelado.
- Ver
  [motion-ensaio-cafe-aurora-video-reel-v1-gaps-2026-11-23.md](design/motion-ensaio-cafe-aurora-video-reel-v1-gaps-2026-11-23.md).

## 23/11/2026 — revisão photo: evidência de leitura do CTA, temporal-v5

Diagnóstico read-only sob RLS do run `f939401c…`: MP4 `35d26da0…`
registrado (2.054.826 bytes), mas review `insufficient_evidence`, sem issues.
A revisão só observou CTA em 13767/14967ms (1200ms), marcou reading_time
uncertain e não selecionou candidato; daí `MOTION_MANDATORY_REVIEW_FAILED`.
Isso não comprova CTA curto nem falha do render. Run/MP4 não foram alterados.

Novas capturas photo com staging usam `motion-temporal-v5`: evento reading
vinculado ao CTA final, amostras antes/na entrada, primeiro frame a partir
dela, meio e último frame real. O manifesto mantém limite 48 frames/16 eventos,
lista omissões e exige cobertura para checks pass. Informa janela planejada,
mínimo 1500ms e fim da exposição do último frame; orientação distingue esses
dados da evidência visual e não exige frame inexistente em 15000ms.
Plano não aprova pixels; evidência insuficiente continua uncertain.
Storyboard e revisão usam a mesma seleção. Capturas vídeo e replays temporais
v1–v4 permanecem intactos; comparação local confirmou tempos/manifestos
históricos idênticos. Polish-v6 e demais gates não foram modificados.

Validação: 430 unitários passaram, incluindo entrada do CTA em limite de
frame e fora dele, janela mínima, ausência de amostra bloqueando pass, replay
v4 e uso dos mesmos índices no storyboard. `motion_temporal.py`: 100% de
linhas (142 statements) e branches (66), sem exclusões. Ruff/formato do recorte
passaram; mypy dos três serviços temporais passou. Mypy dos cinco módulos
reporta quatro erros em trechos não alterados de motion_context/motion_ai.
`make ci` continua bloqueado pelos 66 lints preexistentes; cobertura global
100%/CI integral pendentes. Nove integrações de captura/staging passaram
com PostgreSQL dedicado _test, roles restritas e fornecedores simulados.

Correção de evidência, sem reabrir qualidade/polish do Café congelado.
Sem fornecedores pagos, render novo, reload de worker, reenvio do run ou aceite E2E. A nova
política vale para novas capturas; não recupera automaticamente o run
histórico. Reavaliação produtiva paga e recuperação explícita continuam fora
desta execução. `run.failed` ainda usa o código genérico existente.


## 23/11/2026 — photo-reel Café congelado; próximo Reel vídeo do cliente

- Aceite de `versao-1 (12).mp4` (hash `35d26da0…`): cover ok; energia fraca;
  sem V2/polish novo; briefing intacto.
- Congela reel-foto no Café; próximo formato = Reel com vídeo do cliente.
- Registro em
  [motion-ensaio-cafe-aurora-v13-freeze-2026-11-23.md](design/motion-ensaio-cafe-aurora-v13-freeze-2026-11-23.md).

## 23/11/2026 — última rodada Café V1 implementada: polish-v6

Autorização do titular para V1 cover+energia, preservando o briefing de pausa
aconchegante. Novas capturas usam `motion-photo-polish-v6` e a guarda pinada
`photo-polish-v4.js`. Replays v1–v5 conservam regras, admissão e bytes do
executor; cinco hashes históricos são conferidos em regressão. Timing-v1,
finish-v1, readability-v1, intent v10, crop v5 e demais gates permanecem.

V6 fecha a exceção S1: todas as cenas exigem cover, inclusive gancho e último
frame; não há contain_blur nem exceção por foto paisagem. DOM verifica IMG
primária carregada, object-fit, geometria full-bleed e ancestrais, inclusive
na entrada do destino durante overlap. U2 passa a exigir transforms N2
lineares sem lacunas em toda a cena, com estados iguais entre beats; só a
dissolução de saída validada até o fim da cena dispensa seu movimento.
O destino já deve estar cover e em movimento. Texto energético não substitui
foto; O2/Q2 continuam independentes. Plano inviável exige outro material ou
revisão, sem relaxar crop/S3. Ambiente somente quando elegível no inventário.

Orientação favorece conversão por cover imediato, ritmo suave, leitura e
convite CTA, sem reescrever pedido, inventar oferta/urgência ou hard-sell.
U1 e Music preservados; sem U4, TTS/avatar ou renderer novo.

Validação local: 278 unitários photo, 94 testes Node, oito testes Chromium
e três integrações PostgreSQL dedicado `_test` com roles restritas passaram.
Chromium v6 cobre 451 seeks a 30fps, fronteiras/reversos/overlap e rejeições
de contain, janela horizontal, recorte/blur ancestral, foto oculta/duplicada,
hold, execução só nos endpoints e cancelamento por ancestral; imagens
sintéticas e rede interceptada. Serviço polish: 100% linhas (108 statements)
e branches (64), sem exclusões; Ruff/formato e mypy do recorte aprovados.
`make ci` executado com cache temporário, bloqueado nos 66 lints preexistentes.
CI integral/cobertura global 100% continuam pendentes. Provas DOM não medem
qualidade perceptual nem substituem comparação audiovisual com cefe.

Sem chamada paga, novo MP4, reload de worker ou aceite E2E. Ainda falta
ensaio audiovisual autorizado e revisão do titular: go = pelo menos
`cefe9071` no olho em cover + movimento, não 80% propaganda. V2 estreito
somente se o titular pedir; depois congelar Café. Não iniciar outra rodada
automaticamente. Alterações documentais preexistentes foram preservadas.


## 23/11/2026 — pós-ensaio v12: documentar V1 cover+energia, não implementar ainda

- Diagnóstico de `versao-1 (11).mp4` vs `cefe9071`: tipografia/copy ok; Stories
  no gancho + holds; ~55–60% propaganda / ~65–70% briefing soft.
- Decisão: última fatia V1 (cover full-bleed + energia suave); V2 opcional
  estreito; depois congelar Café. Sem mudar briefing, U4/mix ou código agora.
- Prompt e aceite em
  [motion-ensaio-cafe-aurora-v12-gaps-2026-11-23.md](design/motion-ensaio-cafe-aurora-v12-gaps-2026-11-23.md).

## 23/11/2026 — corrigir timing de handoff e endpoint: polish-v5

Run `8d3e45a9-9814-5d9d-87ae-221bf3a12911` usou v4 e falhou no render.
Replay local com fingerprint canônico idêntico reproduziu
`MOTION_PHOTO_VISIBLE_REQUIRED` em 5033,33ms: transition 4900–5200 começava
antes do destino (5000), portanto não autorizava fade. Ajustando só essa
janela em memória, apareceu `MOTION_PHOTO_TYPOGRAPHY_NOT_EXECUTED` em 13400ms:
wrapper da tagline usava janela exclusiva no fim, ocultando o endpoint do exit.

Correção produtiva para novas capturas: `motion-photo-polish-v5` mantém v4 e
acrescenta gate de exit da foto primária: transition deve coincidir com o beat,
ter duração >0/≤500ms e estar inteiramente na interseção das cenas. Plano
inválido é recusado antes de implementação/render, sem correção silenciosa.
`photo-timing-v1.js`, pinado por hash e instalado antes do scene_init, fornece
`PhotoTimingV1.textVisible` (fim inclusivo), `photoVisible` (fim exclusivo,
exceto fim do reel) e `outgoingOpacity` absoluto/clampado. Orientação ao gerador
exige seu uso nos wrappers, separa preparação narrativa de overlap e inclui
exemplos 5000–5200 e 13200–13400. Não força visibilidade nem relaxa guardas;
implementações que ignorem as regras continuam sujeitas a rejeição.

Contratos e bytes de replay v1–v4 preservados; comparação do executor v4
com a versão staged confirmou igualdade byte a byte. Sem alteração de
finish-v1, intent v10, crop, guardas DOM, Music, TTS/avatar ou renderer.

Validação: 263 unitários photo, 94 Node, sete Chromium e três integrações
PostgreSQL `_test` com roles restritas passaram. Serviço polish: 100% linhas
(91 statements) e branches (52); Ruff/mypy do recorte aprovados. Cópia local
corrigida do run passou pelos 451 seeks a 30fps e seeks reversos/de fronteira,
com previews/fontes locais e rede interceptada. Isso comprova a execução DOM
nessa cópia, não qualidade audiovisual nem recuperação produtiva do run.
`make ci` continua bloqueado pelos 66 lints preexistentes; CI/cobertura global
permanecem pendentes. Sem chamada paga, novo MP4 ou aceite E2E.

Worker dedicado recarregado após confirmar zero runs queued/running. Novo
PID 83474 confirmado como poller de workflow e atividade; run original relido
continua failed com o mesmo código, sem reenviar efeitos.

## 23/11/2026 — U1–U3: polish-v4 para novas capturas

- U1: guarda versionada limita sombra/alpha/geometria e rejeita radial/glow;
  T2, texto visível durante o beat, CTA ≥1500ms e finish-v1 preservados.
- U2: continuidade N2 da foto primária ≥80% por cena, lacunas ≤500ms;
  verificação DOM de interpolação nos seeks, sem substituir O2/Q2 ou A5b.
- U3: orientação de progressão ambiente/detalhes; diversidade e ambiente
  elegível continuam obrigatórios, sem imagens inventadas ou mudança de crop.
- Replay polish v1–v3 usa regras/bytes originais. Music/U4 intacto.
- 258 unitários photo, 94 Node, seis Chromium e três integrações `_test`
  passaram; serviço polish 100% linhas/branches, Ruff/formato/mypy do recorte.
  `make ci` para nos 66 lints preexistentes; cobertura global pendente.
- Sem chamada paga, MP4, reload ou aceite E2E; revisão do titular pendente.

## 23/11/2026 — pós-ensaio v11: documentar U1–U4, não implementar ainda

Titular pediu análise de `versao-1 (10).mp4` e julgou a peça fraca/pior que
`Cafe-Aurora-render-recuperado-cefe9071.mp4`. Decisão desta mudança: **só docs**
—
[motion-ensaio-cafe-aurora-v11-gaps-2026-11-23.md](design/motion-ensaio-cafe-aurora-v11-gaps-2026-11-23.md).
Regressão confirmada: ~70% quase-estático (v10 0%); scrim radial/glow preto
passando T2/`polish-v3` mas antiestético; tipografia inconsistente; loop de
closes. Estimativa ~50–55% vs propaganda / ~55–60% vs briefing (v10 ~60–65 /
~70–75). Próxima fatia alvo: U1 legibilidade sem blob, U2 energia contínua de
volta, U3 variedade/ambiente; U4 mix opcional. Melhorias do gerador photo, não
template Aurora. Sem implementação, chamada paga, A5b, Music ou renderer.

## 23/11/2026 — render: scrim local confundido com decoração, polish-v3

Run `0af57d58-b917-59a0-8b0a-c1de66841022` passou pelo planejamento e falhou
no render com `MOTION_RENDER_EXECUTION_FAILED`. Evidências lidas sob escopo do
titular/RLS; executor reconstruído confere com `executed_scene_init_sha256` do
recibo. Replay de seeks em Chromium, com previews/fontes locais e rede
interceptada, reproduziu `MOTION_PHOTO_DECORATION_FORBIDDEN` em 33,33 ms: um
scrim radial preto local, irmão do texto, era classificado como folha decorativa
sem vínculo. O renderer retorna código genérico para essa exceção DOM; não foi
falha de fila, revisão de inventário ou energia do plano.

Novas capturas usam `motion-photo-polish-v3` e `photo-polish-v2.js`, pinado por
hash. Scrim irmão só é admitido com id exato `<id-do-texto>-scrim` associado a
texto declarado e visível, contendo seu retângulo, largura <95% e altura <40%
do frame, vazio/sem filhos, bordas, outlines, pseudo-elementos, sombra, filtro
ou máscara. Pintura limitada a preto sólido/translúcido ou gradiente radial
elíptico preto; considera a serialização Chromium que omite `ellipse` padrão.
Cor, geometria ou nome inválido continuam rejeitados. Scrim irmão não substitui
a proteção T2 do texto/sombra nem a guarda CTA v3. Isso admite suporte local de
leitura, não libera acentos residuais. V1/V2 e guarda anterior permanecem com os
mesmos bytes; replay escolhe o hash/arquivo da versão persistida.

Segundo achado: com a correção aplicada somente em memória, replay passa pelos
scrims e chega a `MOTION_PHOTO_TYPOGRAPHY_NOT_EXECUTED` em 10200 ms. O wrapper do
texto de fecho está com `clip-path: inset(0px 0px 100%)`, escondendo o texto no
início do beat. É violação de finish-v1, que permanece intacto. V3 explicita ao
gerador a visibilidade integral durante enter/exit, incluindo endpoints, sem
máscara/revelação e sem saída de CTA na janela de leitura. **O run salvo ainda
não é renderizável sob todos os gates**; não houve edição automática de HTML,
relaxamento de finish-v1, reexecução produtiva ou recuperação declarada.

Validação: 250 unitários photo, 94 testes Node photo e três integrações
PostgreSQL `_test` com roles restritas passaram. Serviço polish: 100% de linhas
e branches (57 statements/26 branches), sem exclusões. Quatro testes Chromium
passaram, incluindo aceitação de scrims locais e rejeição de nome falso, cor,
faixa, borda, máscara, pseudo-elemento e texto desprotegido, mais regressões de
legibilidade/finish/guardas antigas. Ruff/formato e mypy do recorte passaram.
`make ci` segue bloqueado nos 66 lints preexistentes; CI e cobertura global
permanecem pendentes.

Worker dedicado recarregado após confirmar zero runs queued/running; novo
PID 16391 confirmado como poller de workflow e atividade. Run relido preserva
failed e o código original, sem reenviar efeitos.
Documentos e alterações staged anteriores preservados. Sem chamada paga, novo
MP4, Music/mix, TTS/avatar ou troca de renderer. Sem aceite E2E; nova geração e
revisão audiovisual continuam dependendo de autorização do titular.

## 19/11/2026 — plano rejeitado por energia; orientação numérica polish-v2

Run `5a2a1152-cba8-503b-ba9b-ed5e1ac92b2a` falhou com
`MOTION_PHOTO_ENERGY_REQUIRED` na admissão do plano, antes de implementação/render.
Leitura restrita e replay local com o contexto preparado exato reproduziram a
rejeição: as cenas têm cobertura O2/Q2 de 3550/5000 ms (71%), 3850/5500 ms
(70%) e 3800/4900 ms (77,6%), abaixo de 80%. Lacunas globais chegam a 800 ms,
acima de 500 ms. As fotos têm zoom lento demais para O2; enter/exit dos textos
não contam como transforms energéticos. O mínimo S2 do fecho não substitui O2.
É rejeição válida, diferente do falso positivo da trilha no inventário T1.

Novas capturas recebem `motion-photo-polish-v2`: preserva T1–T3 e acrescenta
orientação para calcular união por cena/global, fases elegíveis, amplitude e
velocidade no mesmo eixo e um exemplo numérico de texto relacionado com 90%
de cobertura em 5 s. A exceção do CTA é explícita: leitura ≥1500 ms e sem saída
até end. Não acelera fotos nem modifica beats automaticamente; crop v5 e tom
aconchegante continuam prevalecendo. Sem reintroduzir gráficos residuais.
`polish-v1` permanece aceito com suas regras exatas; a seleção das instruções
agora usa a versão pinada no snapshot. Novas regras não entram em replay v1.
Gates M3/N2/O2/Q2/R1–R3/S1–S3, intent v10, finish-v1, readability-v1 e bytes/hashes
DOM não mudaram. A mudança melhora a orientação, não garante obediência do modelo
nem torna válido o plano rejeitado. Não há retry automático ou nova chamada paga.

Validação: 249 unitários photo passaram; serviço polish com 100% linhas/branches
(53 statements/26 branches). Regressões sintéticas mantêm rejeitadas as três
agendas deficientes, verificam o exemplo de 90% sem acelerar a foto e o envio
das instruções v2 ao planejador, preservando v1. Três integrações PostgreSQL
`_test` passaram, incluindo pin v2 em lab/WhatsApp. Ruff/formato e mypy do recorte
passaram. `make ci` continua nos 66 lints preexistentes; CI integral/cobertura
global continuam pendentes, sem exclusões produtivas.

Após a interrupção, Docker e dependências locais foram restaurados. Confirmados
zero runs queued/running antes de iniciar o worker atualizado. Processo PID 77326
confirmado como poller de workflow e atividade; o run relido mantém estado failed
e o código original. Nenhum pedido foi reenviado.
Run, snapshot e custos preservados. Sem novo MP4, Music/mix ou aceite E2E.
Próximo ensaio pago continua dependendo de pedido autorizado pelo titular.

## 19/11/2026 — T1: trilha photo-music não é fotografia

Run `badce3e3-1ecc-50eb-bb79-544da8260bfc` falhou com
`MOTION_PHOTO_INVENTORY_REVIEW_REQUIRED` após gerar o plano. Leitura restrita
mostrou quatro fotos e quatro revisões completas; o inventário também continha
`assets/photo-music.mp3`. O gate T1 contava o prefixo `photo-` sem distinguir
fotografia de trilha e cobrava indevidamente uma quinta revisão.

Corrigida a classificação no serviço: entram no inventário T1 apenas os caminhos
`assets/photo-*.png`, formato normalizado pelo preparo fotográfico. Music/mix,
contratos pinados, guardas DOM, S1–S3 e demais gates permanecem inalterados.
Revisão de fotografia faltante continua bloqueada mesmo com trilha presente.
Não há revisão inventada, novo snapshot, retry ou alteração do run falho.

Validação: 244 unitários photo passaram, incluindo regressões com 1/2/3 fotos
mais trilha e admissão integrada do plano; serviço com 100% linhas/branches.
Três integrações PostgreSQL `_test` com roles restritas passaram. Replay local
do plano salvo com o contexto preparado exato passou em todos os gates de plano,
sem rede, render ou persistência. Ruff/formato e mypy do recorte passaram.
`make ci` permanece bloqueado nos 66 lints preexistentes; cobertura global e CI
integral continuam pendentes, sem exclusões produtivas.

Worker dedicado recarregado após confirmar zero runs queued/running. Novo
processo confirmado como poller de workflow e atividade; run relido continua
failed com o código original.
Sem nova chamada paga, MP4 ou aceite E2E. A validação local do plano não prova
qualidade audiovisual; próximo ensaio depende de pedido autorizado pelo titular.

## 18/11/2026 — T1–T3 pós-v10: variedade, leitura e limpeza gráfica

Implementação autorizada pelo titular: novas capturas photo recebem
`motion-photo-polish-v1`, com regras e hash da guarda suplementar pinados.
Preservados os bytes de intent v10, guardas v2/v3, readability-v1, finish-v1,
crop v5, skill v20 e repertório v12; todos os gates anteriores continuam.
Replay sem o novo contrato não ganha regras nem executor novo. O campo opcional
`staging.photo_material_reviews` é omitido quando ausente, preservando a
serialização histórica. Alterações documentais já staged foram preservadas.

T1 revisa **todo** o inventário fotográfico, incluindo materiais não usados:
assunto (`environment/detail/people/other`), identidade, viabilidade de crop e
evidência textual não vazia. Só `clean` + `crop_safe` é elegível. Plano e
composição exigem ≥min(3, elegíveis) fotos primárias distintas, cada uma com
≥1500 ms fora de overlaps; ambiente elegível exige um desses beats. Inventário
insuficiente usa os elegíveis sem inventar imagens; zero elegíveis pede revisão.
Inspeção faltante/duplicada/estranha, seleção inelegível e loop de dois closes
quando há terceiro material elegível são rejeitados. S3/crop v5 prevalecem;
a classificação é declaração do planejador sobre previews, não visão/OCR novo.

T2 verifica todas as frases visíveis e seus descendentes em cada seek: texto
claro ≥24px, sombra(s) preta(s) opaca(s), pelo menos uma com blur ≥2px e offsets
≤4px, ou scrim preto local alpha ≥0,75 que contenha o texto. Reposicionamento
sozinho não constitui evidência DOM suficiente. É uma decisão conservadora de
admissão, não medição de contraste dos pixels. Full-width permanece proibido
por finish-v1; CTA conserva janela ≥1500 ms e readability-v1/v3 integralmente.
T3 restringe esta fatia a fotos/logo/tipografia e scrim CSS: rejeita `graphic`
no plano, bordas/outlines, pseudo-elementos decorativos, SVG/canvas/HR e nós
visíveis sem relação com texto/imagens declarados. Não é classificador estético
nem prova contra oclusão arbitrária; revisão audiovisual continua necessária.

Validação: 240 unitários photo passaram; serviço novo com 100% de linhas e
branches (52 statements/26 branches), sem exclusões produtivas. Três testes
Chromium passaram (23 cenários T2/T3 + 13 regressões anteriores; rede
interceptada, HTML sintético, seeks reversos/finais); 94 testes Node photo com
v3 passaram. Três integrações PostgreSQL no banco dedicado `_test`, com roles
restritas, passaram incluindo captura lab/WhatsApp com o novo pin. Ruff/formato
do recorte e mypy dos cinco módulos de validação/schema passaram. `make ci`
continua bloqueado nos 66 lints preexistentes. A ampliação para testes de
contexto encontrou 18 falhas; as mesmas 18 foram reproduzidas em cópia isolada
de HEAD, sem T1–T3 (19 casos de contexto passaram). CI integral e cobertura
global 100% permanecem pendentes; não há alegação de aprovação global.

Sem chamada paga, A5b, novo MP4, reload de worker, alteração de vídeo,
Music/mix (T4 não autorizado), TTS/avatar ou renderer. Persistência pós-upload,
run failed, objeto recuperado e snapshots históricos intactos. Preservado o
briefing aconchegante/suave de pausa no dia, sem hard-sell. Pendente novo pedido
explicitamente autorizado e revisão do MP4 pelo titular; **sem aceite E2E**.

## 18/11/2026 — pós-ensaio v10: documentar T1–T4, não implementar ainda

Titular pediu análise do MP4 recuperado
`Cafe-Aurora-render-recuperado-cefe9071.mp4` (hash do upload do run
`cefe9071…`; S1–S3 + readability-v1 no snapshot). Decisão desta mudança:
**só docs** —
[motion-ensaio-cafe-aurora-v10-gaps-2026-11-18.md](design/motion-ensaio-cafe-aurora-v10-gaps-2026-11-18.md).
Evolução clara vs v9 (~60–65% vs propaganda; ~70–75% vs briefing soft): cover
full-bleed, 0% quase-estático, logo/CTA limpos. Gaps: pouca variedade (~2
fotos), contraste tipográfico em madeira clara, acentos gráficos residuais,
mix −31,5 LUFS. Próxima fatia alvo: T1 clima/variedade, T2 legibilidade, T3
limpeza gráfica; T4 mix opcional. Sem implementação, chamada paga, A5b,
Music ou renderer nesta mudança. O run failed e o arquivo recuperado não são
aceite E2E.

## 18/11/2026 — falha pós-upload: timeout ao gravar evidências

Run `cefe9071-7fc5-553a-9de4-709fb802101e` terminou com
`MOTION_EXECUTION_FAILED`. Snapshot contém S1–S3 e readability-v1. Render e
upload têm recibos concluídos; nenhum efeito de revisão foi iniciado. Logs do
PostgreSQL registram `statement timeout` no INSERT de `creation_lab_trace` às
19:45:04 UTC, após o upload, e timeouts de lock de leitores durante a escrita.
O prazo geral de 10 s era insuficiente para a persistência volumosa de evidências.
Não foi outra rejeição das guardas photo nem falha de geração do MP4.

`LabMotionOrchestrator.persist_render` agora prepara/cifra os três envelopes
antes de adquirir o lock. Somente os INSERTs de evidências já limitadas pelo
fluxo recebem `SET LOCAL statement_timeout = '60s'`; antes de emitir o evento,
restaura 10 s. Lock timeout continua 3 s. Versão, traces e evento permanecem
na mesma transação com autorização/RLS e fence; sem IO de rede sob lock.
Cancelamento SQLSTATE 57014 nessa escrita vira código estável
`CREATION_LAB_RENDER_EVIDENCE_TIMEOUT`, sem mensagem SQL ou dados privados.
Outros erros continuam propagados. Não há retry automático ou descarte de frames.

Validação: 268 unitários dirigidos passaram. Três integrações PostgreSQL `_test`
passaram, incluindo operação sintética de 10,1 s sob o prazo específico, retorno
ao prazo geral, evento/frames preservados, fence vencida sem registros parciais,
isolamento de outro ator e concorrência de leitores/escritores. Ruff/formato do
recorte passaram. `make ci` segue bloqueado nos 66 lints preexistentes; mypy do
adapter mantém cinco erros preexistentes nas funções prepare/checkpoints/storyboards.
Cobertura dirigida do adapter: 48% total; o método alterado persist_render teve
todas as linhas e branches exercitadas. Cobertura global 100% continua pendente;
não houve exclusões produtivas.

O MP4 já enviado foi recuperado somente por leitura do armazenamento local:
2.258.806 bytes, hash conferido com o recibo persistido. Cópia privada temporária
em `/tmp/execution-failure-diagnostic/render-preservado.mp4`. Isso não registra
uma versão, não executa a revisão automática nem aprova a peça. Run, snapshot,
ledger e objeto remoto permanecem intactos. Sem chamada paga, reset, novo render,
Music/mix ou mudança de gates. Recuperação produtiva/revisão continua pendente;
não reenviar a geração só para recuperar o arquivo já existente. Sem aceite E2E.
Worker dedicado recarregado após reconfirmar zero runs ativos; pollers de workflow
e atividade verificados. Run relido continua failed com o código original.

## 18/11/2026 — falso bloqueio do CTA com duas sombras pretas

Run `9db92f5c-9ded-5d55-9ea9-b1b01b8ce329`, criado às 15h50 de São Paulo,
falhou com `MOTION_RENDER_EXECUTION_FAILED`. Leitura restrita/read-only e replay
local da composição salva reproduziram `MOTION_PHOTO_CTA_READABILITY_REQUIRED`
em ~12567 ms. O hash do executor reconstruído confere com o efeito persistido.
CTA visível, branco, 34 px e dentro do frame; CSS computado tinha duas sombras
pretas opacas (`0 2px 6px`, `0 1px 1px`). A regex de v2 aceitava só uma sombra:
falso bloqueio estrutural, não comprovação de falta de legibilidade nos pixels.

O snapshot desse run tem intent v10/guarda v2, **sem o suplemento S1–S3**:
a captura ainda foi feita com código anterior. Run, snapshot, custos e efeitos
falhos ficam preservados; não houve retry, reset ou nova chamada paga.

Correção para novas capturas: `motion-photo-readability-v1` seleciona guarda DOM
v3 por hash. V3 aceita uma lista de sombras, todas pretas opacas e pelo menos
uma com blur ≥2px; rejeita ausência, sombra clara/translúcida ou só blur <2px.
Demais bytes lógicos de v2 permanecem: dissolve aprovada, inset zero, CTA desde
cta_read_start com ≥1500 ms, layout, energia e marca. V1/v2 continuam imutáveis;
replay sem a política nova não muda. S1–S3 continuam capturados separadamente,
com intent v10, skill v20 e repertório v12 preservados. Sem renderer novo.

Validação: 275 unitários dirigidos, 94 testes Node photo com guarda v3, duas
integrações Chromium (13 cenários sintéticos) e três integrações PostgreSQL
`_test` passaram. Serviço de seleção novo com 100% linhas/branches; Ruff e mypy
dirigidos passaram. Replay da composição salva com v3 passou em todos os seeks
amostrados a 30 fps, usando previews/fontes locais com rede interceptada; não é
novo MP4 nem reexecução produtiva. `make ci` continua nos 66 lints preexistentes.

Worker dedicado recarregado após reconfirmar zero runs queued/running;
novo processo confirmado como poller das filas de workflow e atividade. O run
falho foi relido e mantém estado/código originais. S1–S3 e a política de leitura
nova estão carregados para futuras capturas; nenhuma execução foi iniciada.

Sem alteração de Music/mix, identidade, TTS/avatar ou orçamento. Pendente novo
pedido autorizado e revisão do MP4 pelo titular; sem aceite E2E.

## 18/11/2026 — S1–S3 pós-v9: suplemento pinado para novas capturas

Implementado por autorização posterior ao diagnóstico. Novas capturas photo
adicionam `motion-photo-finish-v1`, com regras e hash do suplemento DOM pinados.
Intent v10, guarda v2, skill v20 e repertório v12 continuam com os mesmos bytes;
snapshots sem o suplemento não recebem upgrade no replay. Campos de inspeção
nulos são omitidos na serialização histórica. Alterações documentais já staged
foram preservadas.

S1 mantém cover exclusivo ≥2/3 e no máximo uma exceção estruturada/1/3 das
cenas; agora contain+blur dura **no máximo 2000 ms**, inclusive no miolo.
Esse teto é uma decisão conservadora para impedir o beat Stories de ~4 s do v9,
não uma medição estética. Crop v5 prevalece: selecionar outra foto/revisar plano
quando inviável. O suplemento rejeita suporte pintado de texto com largura
≥95% do viewport e altura <90%, no elemento ou ancestrais; scrim local permitido.

S2 mantém M3/N2/O2/Q2/R1–R3 e exige em cada beat de foto/logo após handoffEnd
velocidade mínima de scale 0,01/s ou pan 0,5 pp/s, linear, até end. Pelo menos
um texto do fecho tem entrada/saída numérica linear com amplitude/velocidade O2;
o suplemento confere transform interpolado, visibilidade e ancestrais por seek.
Saída do CTA após handoff é rejeitada; leitura ≥1500 ms, dissolve aprovada,
cta_read_start e inset zero continuam sob a guarda v2 intacta. O suplemento é
instalado antes dela e não injeta animação. Hash do executor composto continua
vinculado ao efeito existente, incluindo storyboard/correção.

S3 exige `staging.photo_identity_reviews` para todas as fotos selecionadas
quando o inventário contém logo do kit. Asset duplicado/estranho, inspeção
faltante/vazia, `third_party` ou `uncertain` bloqueiam o plano; só `clean` segue.
Escolhida rejeição conservadora em vez de crop de marca sem prova geométrica.
Planejador observa os previews existentes, prefere materiais limpos e pede
revisão se insuficientes. Não há OCR/classificador novo nem remoção de marca.
Instrução explícita impede adicionar “Imagens ilustrativas.” por padrão ao CTA;
texto solicitado pelo titular continua autorizado.

Validação local: 273 unitários do recorte passaram; serviço novo com **100% de
linhas e branches** (52 statements/28 branches). 87 testes Node photo passaram
com guarda v2; duas integrações Chromium cobrem 12 cenários sintéticos, sem
rede externa. Três integrações PostgreSQL no banco dedicado `_test` com roles
restritas passaram, incluindo captura compartilhada lab/WhatsApp. `make ci`
executado e bloqueado nos **66 erros de lint preexistentes**; não há alegação
de CI integral/cobertura global 100%. Sem exclusões produtivas. Ruff/formato dos
arquivos Python alterados passaram; mypy dos cinco módulos de validação/schema
passou. `motion_context.py` conserva erro preexistente de `feedback_context`
sem tipagem. Suíte ampliada de motion: 1.622 passaram e 20 falharam; os mesmos
20 casos falharam numa cópia isolada de HEAD (context/feedback e áudio), sem as
mudanças S1–S3. Essas pendências gerais não foram corrigidas nesta fatia.

Limites: inspeção de terceiros é declaração vinculada ao plano, não prova nos
pixels; a guarda não inspeciona oclusão arbitrária por irmãos/pseudo-elementos
nem mede energia perceptiva/contraste. Sem A5b, chamadas pagas, novo MP4,
recarga de worker, alteração de vídeo, Music/mix, TTS/avatar ou renderer novo.
S4 segue fora do escopo. Pendente novo ensaio explicitamente autorizado,
MP4 e revisão audiovisual do titular; **sem aceite E2E**.

## 18/11/2026 — pós-ensaio v9: documentar S1–S4, não implementar ainda

Titular pediu análise de `versao-1 (9).mp4` (evolução clara vs v8; ainda longe
das refs “incríveis”). Decisão desta mudança: **só docs** —
[motion-ensaio-cafe-aurora-v9-gaps-2026-11-18.md](design/motion-ensaio-cafe-aurora-v9-gaps-2026-11-18.md).
Estimativa ~**55%** vs propaganda das refs (v8 ~35–40%). Cover no gancho/3º
beat e logo transparente ok; miolo ainda Stories; fecho ~3 s estático; materiais
com Belize/Mackbear/watermark; mix −31,5 LUFS. Próxima fatia alvo: S1 cover no
miolo, S2 energia no fecho até end, S3 identidade dos assets; S4 mix opcional.
Sem implementação, chamada paga, A5b, Music ou renderer nesta mudança.

## 18/11/2026 — correção versionada de transições e leitura na guarda DOM

Pedido `3c142412-2331-5166-92ae-cca0724b94a6` encerrou com
`MOTION_RENDER_EXECUTION_FAILED`. Replay local da composição salva em Chromium,
com previews/fontes autorizados, isolou `MOTION_PHOTO_VISIBLE_REQUIRED` em
~3233 ms: a guarda v1 cobrava opacity ≥95% da foto de saída durante dissolução
3200–3600 aprovada, embora a foto de destino já estivesse totalmente visível.
Outro falso bloqueio ocorria em 11100 ms: CTA tinha entrada aprovada
12100–12500, mas era cobrado no fim do handoff; inset zero também era tratado
como recorte. São erros da guarda, não ausência da nova logo transparente.

Novas capturas usam intent v10/guarda DOM v2 pinada. V9/v1 mantêm bytes e
execução originais; skill v20/repertório v12 permanecem pinados. A exceção de
saída só é compilada de staging aprovado, integralmente no overlap e ≤500 ms.
Somente a foto de origem pode perder opacidade: destino precisa estar visível
≥95% e cumprir os gates normais de layout/movimento. Fora da janela, fades
continuam rejeitados; máscara real, janela, energia ausente e placa continuam
bloqueados. M3/fotos/logo até end preservados.

CTA é conferido do maior entre handoffEnd e fim da entrada aprovada até end;
o plano exige ≥1500 ms de leitura contínua. Só inset literalmente zero é
considerado máscara aberta. Não houve correção automática da composição,
replanejamento, nova chamada paga, troca de renderer ou mudança de Music.
O snapshot e o estado falho do pedido foram preservados.

Validação: 409 unitários, 77 testes Node photo e 56 casos rodados com guarda v2,
três integrações PostgreSQL `_test` e sete cenários sintéticos em Chromium
passaram. Recorte intent/quality/energy/hard: 100% linhas/branches. Todos os
seeks da composição salva passaram na comparação local com v2; isso não é
novo MP4, execução produtiva nem aceite audiovisual. Ruff/formato passaram;
mypy dos quatro serviços passou. Adapter mantém erro de tipagem preexistente
na inferência de `frames`. `make ci` segue bloqueado nos 66 lints preexistentes.
Worker dedicado recarregado após confirmar ausência de pedidos ativos.
Pendente nova captura autorizada com intent v10 e revisão audiovisual do titular.

## 18/11/2026 — logo sintética Aurora transparente e execução nova

Correção de procedência: a logo do Café Aurora foi criada pela própria
plataforma como fixture sintética; não dependia de arquivo novo do titular.
Localizado `scripts/fixtures/demo-businesses/cafe-aurora.svg`, o retângulo de
fundo foi removido numa variante `cafe-aurora-transparent-v1.svg`, preservando
literalmente todos os demais elementos. PNG rasterizado localmente em Chromium,
sem geração por IA; arquivos originais mantidos. Inspeção visual e validação
estrutural/alpha passaram: 1000×400, alpha 0–255, 384.612 pixels transparentes.

Pelos serviços de marca, upload e confirmação com autorização/RLS/auditoria:
logo `1b45cfc7-576a-5852-abbc-79d622ff9e35`, kit confirmado v4. Apenas a
referência à logo mudou; demais escolhas do kit preservadas. O PNG normalizado
recuperado do armazenamento também conserva transparência. Não houve alteração
de gate, credenciais, Music ou renderer.

Nova execução autorizada `3c142412-2331-5166-92ae-cca0724b94a6`, com briefing
anterior e orçamento de US$ 3. Snapshot novo
`fedf00b4-99da-578c-bf44-aa1fc2a9bc3f` confirmou intent v9 e a nova logo;
nenhum snapshot/estado do pedido falho foi reutilizado ou reescrito. Validação
operacional: `running`, catálogo/preparação recebidos e planejamento submetido.
MP4 ainda pendente; não há aceite E2E. Sem mudança de código de produção nesta
intervenção; verificações de artefatos e serviços, sem repetir CI da fatia R1–R3.

## 18/11/2026 — pedido recuperado bloqueado por logo com fundo incorporado

O pedido `ddf87bad-38a7-509e-a7a9-803560351d72` saiu da fila, mas encerrou
`failed` com `MOTION_STAGING_REQUIRES_PLAN_REVISION`. O planejamento registrou
em `staging.unavailable_materials` que `assets/logo.png` contém placa creme
incorporada e necessita de versão autorizada compatível com overlay transparente.

Conferência local do preview exato enviado ao modelo (512×205): retângulo creme
visível, canal alpha integralmente 255. O loader preserva RGBA ao redimensionar;
a placa não foi acrescentada pelo HTML desta execução. O bloqueio ocorreu antes
da implementação, conforme R3 e `require_staging_materials`; não foi falha do
renderer nem nova paralisação da fila.

Nenhum gate relaxado, identidade editada, retry pago ou estado histórico alterado
neste diagnóstico. Pendente fornecer/cadastrar logo transparente autorizada e
então preparar nova execução; não reaproveitar silenciosamente snapshot antigo.
Sem mudança de código ou testes adicionais; evidência por leitura do trace e
inspeção do anexo. Nenhum MP4 novo ou aceite E2E.

## 18/11/2026 — recuperação autorizada da fila do laboratório

Pedido `ddf87bad-38a7-509e-a7a9-803560351d72`: outbox entregue,
atividade recebida pelo worker antigo, mas banco ainda em `queued`, sem efeitos
registrados. Causa interna da paralisação não confirmada. Titular autorizou
recuperar a execução com possíveis chamadas pagas dentro do orçamento existente.

Após reconfirmar ausência de efeitos e de outros pedidos queued/running do
operador, o worker dedicado foi substituído e o mesmo workflow Temporal foi
resetado ao primeiro workflow-task concluído. Identidade do pedido, histórico,
outbox e orçamento preservados; nenhuma edição direta do estado do run.
Nova execução Temporal: `0f033008-9fbf-48ca-931c-a81aee948402`.

Validação operacional: às 14:03 de São Paulo, o banco confirmou `running`,
`catalog=received` e `preparation=claimed`. Pedido saiu da fila; geração ainda
em andamento. Sem mudança de código ou migração nesta intervenção; testes da
fatia R1–R3 não foram repetidos. Não comprova MP4 concluído nem aceite E2E.

## 18/11/2026 — photo R1–R3: enforcement de plano e DOM

Implementado por autorização posterior ao diagnóstico v8. Novas capturas usam
intent/regras photo v9, skill `instagram-reel-photo-v20` e repertório default
`business-reel-v12`, com hashes pinados. Snapshots v1–v8 mantêm contratos,
bytes e execução; campos novos ausentes não entram na serialização histórica.

R1: `photo_layout` obrigatório por cena fotográfica, com foto primária vinculada
a um elemento real. `contain_blur` exige asset, região essencial, alternativas
rejeitadas e movimento seguro; no máximo uma cena e 1/3 das cenas fotográficas.
Cover deve ocupar ≥2/3 da duração total, pela união exclusiva dos intervalos,
descontando sobreposição com exceção. Campo ausente, exceção vazia, Stories
como default ou tentativa de inflar duração por sobreposição bloqueiam o plano.
Crop v5 prevalece: se os materiais não comportam o contrato, revisar o plano.

R2: Q2/O2 permanecem (≥80% por cena, gaps ≤500 ms e magnitude/velocidade).
Helper v12 por cena/beat usa estados aprovados e pan em porcentagem do viewport,
com seek absoluto/reversível. Guarda de DOM versionada envolve o seek existente
no serviço, antes de enviar ao renderer atual; não anima nem corrige crop.
Em cada seek verifica candidato energético visível e matriz CSS interpolada,
rejeitando no-op, ocultação e transforms de ancestrais que possam cancelar motion.
Não basta citar/instanciar helper: o estado executado precisa corresponder ao plano.

R3: `photo_closing` vincula marca e CTA da última cena; só aceita
`transparent_overlay`. Fotos/logo do fecho exigem estados numéricos distintos e
curva linear até end, além de M3. No DOM, fotos cover precisam preencher o frame
9:16 sem janela/clipping; logos são img do PNG autorizado, sem fundo, borda,
padding, sombra ou pseudo-elemento em si/ancestrais. CTA dentro do frame,
visível, fonte ≥24px em 720px, branco com sombra preta local. Contrato deliberadamente
restrito; HTML que não permite comprovar essas condições é rejeitado.

A mesma guarda atende render inicial, correções e storyboard. Hash do executor
composto integra a identidade do efeito; falha interrompe antes de upload/aceite.
O renderer mantém seu erro genérico de execução para exceções JS, sem imprimir
HTML/conteúdo. Sem renderer novo, alteração de vídeo, Music/mix, TTS/avatar ou
A5b. R4 adiado para manter a fatia focada. Alterações documentais previamente
preparadas pelo titular foram preservadas.

Validação: 401 unitários, 65 testes Node photo, três integrações PostgreSQL
no banco dedicado `_test` com logins restritos e uma integração Chromium real
(sete cenários sintéticos, sem rede externa) passaram. Cobertura de linhas e
branches 100% no recorte intent/quality/energy/hard; Ruff e formato dos 18
arquivos Python alterados passaram. `make ci` executado com cache local:
bloqueado nas mesmas 66 ocorrências de lint preexistentes. Mypy dirigido
(12 arquivos) encontrou apenas o erro preexistente de chamada não tipada a
`feedback_context` em motion_context.py. CI integral e cobertura global 100%
continuam pendentes; sem exclusões ou relaxamento de gates.

Limites: são verificações de plano/DOM, não medição perceptiva de energia,
contraste nos pixels, oclusão arbitrária por irmãos ou transparência embutida
no PNG. Placa incorporada ao asset exige revisão do plano, sem editar identidade.
Pendente novo MP4 em ensaio autorizado e revisão audiovisual do titular; sem
chamada paga, novo MP4 ou aceite E2E nesta implementação.

## 18/11/2026 — ensaio v8 Café Aurora: gaps R1–R4 (só docs)

Documentado diagnóstico de `versao-1 (8).mp4` (regressão Stories; energia pior
que v7; placa creme; ~35–40% vs propaganda incrível) e backlog R1–R4
(enforcement hard) em
[motion-ensaio-cafe-aurora-v8-gaps-2026-11-18.md](design/motion-ensaio-cafe-aurora-v8-gaps-2026-11-18.md),
com prompt para outro chat. Sem código, chamada paga ou aceite E2E.

## 18/11/2026 — photo Q1–Q3: cover por cena e energia densa

Implementado por autorização posterior ao diagnóstico v7. Novas capturas usam
intent/regras photo v8, skill `instagram-reel-photo-v19` e repertório default
`business-reel-v11`, com hashes pinados. Q1 reforça cover 9:16 em TODAS as
cenas fotográficas; seleção deve priorizar fotos enquadráveis. Contain+blur é
exceção rara, documentada por cena com asset, região essencial, alternativas e
margem; várias exceções exigem rever seleção/composição. Crop v5 prevalece.
Sem campo estruturado de layout, Q1 é instrução e exemplo, não gate geométrico.

Q2 mantém velocidade/amplitude O2, reduz lacunas globais para ≤500 ms e exige
união de intervalos energéticos ≥80% de CADA cena fotográfica, sem contar
sobreposição duas vezes. Energia de outra cena não compensa cena parada.
Overlays text/graphic relacionados na mesma cena continuam disponíveis para
crop restrito. M3 e suas exigências de fecho continuam; N2/O2 históricos não
mudam. O gate verifica declarações, não execução ou visibilidade nos pixels.

O exemplo v11 acrescenta `makePhotoSceneMotion` para cada cena, inclusive miolo:
cover e transform linear durante a leitura, estados/tempos vindos do plano,
seek absoluto/reversível. `preparePhotoBrandOverlay` prepara marca/wrapper
transparentes e contraste do CTA. Q3 proíbe placa/card também em ancestrais e
pseudo-elementos; scrim local pertence à foto. PNG com placa incorporada pede
revisão do plano, não alteração da identidade. CTA separado da saída; fotos e
logo continuam em movimento até end. Helpers exigem adaptação/instanciação em
scene_init e chamada em seek; não são auto-injetados nem gates DOM/pixels.

Preservados snapshots anteriores, seleção explícita, vídeo, Music/mix e renderer,
além das alterações documentais já preparadas pelo titular. Q4 adiado para
manter a fatia focada; sem TTS/avatar, A5b ou chamada paga.

Validação: 273 unitários, 21 testes Node dos exemplos photo e três integrações
PostgreSQL dedicadas `_test`, com logins restritos, passaram. Intent/quality/energy
com 100% de linhas e branches no recorte. Ruff/lint e formato dos arquivos
alterados passaram. `make ci` executado e bloqueado nas 66 ocorrências de lint
preexistentes. Mypy dirigido encontrou o erro preexistente de chamada não tipada
a `feedback_context` em motion_context.py; CI integral e cobertura global 100%
não estabelecidos, sem exclusões ou gates relaxados.

Pendente: novo MP4 em ensaio autorizado e revisão audiovisual do titular para
comprovar cover no miolo, movimento perceptível, logo sem placa e CTA legível.
Não há aceite E2E nem comprovação perceptiva nesta implementação.

## 18/11/2026 — ensaio v7 Café Aurora: gaps Q1–Q4 (só docs)

Documentado diagnóstico de `versao-1 (7).mp4` (energia melhor; miolo blur;
logo em placa creme; mix fraco) e backlog Q1–Q4 em
[motion-ensaio-cafe-aurora-v7-gaps-2026-11-18.md](design/motion-ensaio-cafe-aurora-v7-gaps-2026-11-18.md),
com prompt para outro chat. Sem código, chamada paga ou aceite E2E.

## 18/11/2026 — photo O1–O3: continuidade e magnitude declarada

Implementado por autorização posterior ao diagnóstico v6. Novas capturas usam
intent/regras photo v7, skill `instagram-reel-photo-v18` e repertório default
`business-reel-v10`, com hashes pinados. O1 exige cover 9:16 em cada cena,
inclusive miolo/fecho; contain+blur só por inviabilidade de crop documentada
por cena (região essencial, alternativas e margem). Exceção não se propaga às
outras cenas. Crop v5 continua prevalecendo sobre bleed/energia.

O2 endurece apenas v7: transform linear precisa, no mesmo eixo, de velocidade
de scale ≥0,02/s **e** amplitude ≥0,04, ou pan ≥1 ponto percentual/s **e**
amplitude ≥2 pontos percentuais. Mantém união global, lacunas ≤2500 ms,
overlays text/graphic relacionados na mesma cena e gates M3. Pulsos abaixo
da amplitude não contam; snapshots v6 mantêm os mínimos anteriores. O exemplo
v10 amplia KB, conserva seek absoluto/reversível e mantém CTA separado do
wrapper que sai. Exige adaptação ao crop/plano, instanciação em scene_init e
chamada em seek; não é auto-injetado.

O3 reforça PNG overlay sobre foto, wrapper transparente sem placa/card creme,
CTA com contraste local durante todo percurso e movimento de foto/logo até
end. Não existe campo estruturado de layout no schema atual: O1/O3 são regras
de planejamento/implementação e exemplo, não gates geométricos/DOM/pixels.
O2 mede declarações, não visibilidade ou energia percebida no MP4.

Preservados snapshots históricos, vídeo, Music/mix, renderer e alterações
documentais já preparadas pelo titular. O4 adiado para manter esta fatia
focada; sem TTS/avatar, A5b ou chamada paga.

Validação: 229 unitários, 16 testes Node de exemplos photo e três integrações
PostgreSQL dedicadas `_test` com logins restritos passaram. Intent/quality/energy
com 100% de linhas e branches no recorte. Ruff dos arquivos alterados passou.
`make ci` executado: bloqueado nas 66 ocorrências de lint preexistentes; CI
integral e cobertura global 100% não estabelecidos. Sem exclusões ou gates
relaxados. Pendente: novo MP4 autorizado e revisão audiovisual do titular;
esta implementação não declara aceite E2E nem melhoria perceptiva comprovada.

## 18/11/2026 — ensaio v6 Café Aurora: gaps O1–O4 (só docs)

Documentado diagnóstico de `versao-1 (6).mp4` (cover na abertura; miolo blur;
energia fraca entre trocas; logo em placa creme; mix fraco) e backlog O1–O4 em
[motion-ensaio-cafe-aurora-v6-gaps-2026-11-18.md](design/motion-ensaio-cafe-aurora-v6-gaps-2026-11-18.md),
com prompt para outro chat. Sem código, chamada paga ou aceite E2E.

## 18/11/2026 — photo N1–N3: cover real, energia declarada e marca sem placa

Implementação autorizada após o ensaio v5. Novas capturas usam intent/regras
photo v6, skill `instagram-reel-photo-v17` e default `business-reel-v9`, com
hashes pinados. Cover 9:16 é o default desde o gancho; janela landscape com
barras blur não é default permitido. Contain sobre fundo fotográfico exige
inviabilidade de crop e justificativa da região essencial, alternativas e margem
em composition/development. Protagonista continua precedendo bleed e movimento.
Logo PNG âncora e CTA são overlays sobre foto, com scrim local, sem placa creme;
micro-movimento até end. N1/N3 são instruções de plano/implementação e exemplo,
não gates geométricos ou inspeção de pixels.

N2 acrescenta gate somente ao intent v6: estados numéricos canônicos
`scale=1.04 x_pct=0 y_pct=0`, curva linear, velocidade média declarada de scale
≥0,01/s OU pan em um eixo ≥0,5 ponto percentual/s. Une intervalos energéticos
no plano inteiro; lacunas >2500 ms geram `MOTION_PHOTO_ENERGY_REQUIRED`, inclusive
começo/fim e fronteiras entre cenas. Prosa diferente, estados iguais, microdrift,
gaps ou fragmentação de beats/cenas não reiniciam a janela. Fotos com crop
restrito podem coordenar overlays text/graphic via related_element_ids na mesma
cena; logo isolada não substitui energia fotográfica. Isso mede declarações,
não execução/visibilidade: não é A5b nem garantia de movimento no MP4.

Gates M3 mantidos para v4/v5/v6, inclusive movimento de todas as fotos/logo no
fecho. O exemplo v9 reforça KB no miolo e mantém seek absoluto/reversível;
exige adaptação ao crop/plano, instanciação em scene_init e chamada em seek.
Intent v1–v5, skill v16 e repertório v8 mantêm bytes/semântica e replay; seleção
explícita continua respeitada. Vídeo, Music/mix e renderer preservados. N4 adiado
para manter a fatia focada. Sem TTS/avatar, chamada paga ou alteração de run antiga.

Validação: 217 unitários, 13 testes Node e três integrações PostgreSQL dedicadas
`_test` com runtime restrito; intent/quality/energy com 100% de linhas e branches
no recorte. Ruff dos arquivos alterados passou. `make ci` executado e bloqueado
nas mesmas 66 ocorrências de lint preexistentes; CI integral e cobertura global
100% não estabelecidos. Sem exclusões ou relaxamento de gates.
Pendente: novo MP4 em ensaio autorizado e revisão audiovisual do titular.
Não há aceite E2E nem comprovação de melhora perceptiva nesta mudança.

## 18/11/2026 — ensaio v5 Café Aurora: gaps N1–N4 (só docs)

Documentado diagnóstico de `versao-1 (5).mp4` (crop/logo ok; Stories blur;
miolo ~6,6 s estático; placa creme; mix fraco) e backlog N1–N4 em
[motion-ensaio-cafe-aurora-v5-gaps-2026-11-18.md](design/motion-ensaio-cafe-aurora-v5-gaps-2026-11-18.md),
com prompt para outro chat. Sem código, chamada paga ou aceite E2E.

## 18/11/2026 — viabilidade de crop antes da implementação photo

Run `a0a010f8-6ae0-5baf-9d74-514e1d23d8da` falhou com
`MOTION_PLAN_REVISION_REQUIRED`: o implementador declarou que cover 9:16,
foco 22%/50% e scale 1.04→1.112 cortariam xícara/pires, contrariando o plano.
Isso é diagnóstico do modelo, não inspeção independente dos pixels.

Correção: novas capturas usam intent/regras photo v5. Preservação do protagonista
precede full-bleed; planejamento deve avaliar proporção, região essencial e
margem durante todo zoom/pan. Object-position não recupera área perdida por cover.
Reduzir movimento, escolher outra foto autorizada ou justificar foto principal
em contain sobre fundo fotográfico full-frame; sem voltar ao cartão creme.
A orientação precede exemplos numéricos genéricos; não fixa crop da foto real
sem inspeção e não autoriza o implementador a modificar um plano aprovado.
Skill v16/repertório v8 e snapshots v4 permanecem intactos. Gates M1–M3 mantidos
para v4/v5; vídeo, Music/mix e renderer inalterados. Sem gate geométrico/A5b.

109 unitários e três integrações PostgreSQL `_test` passaram; intent/validador
com 100% linhas/branches no recorte. Ruff passou. `make ci` segue bloqueado
nas 66 ocorrências de lint preexistentes. Execução falha não foi reescrita nem
retomada. Sem chamada paga, novo MP4 ou aceite E2E; próxima geração requer
nova captura e revisão visual para comprovar o enquadramento.

## 17/11/2026 — implementar photo M1–M3 (v4/v16/v8)

Novos intent/skill/repertório pinados reforçam full-bleed/overlay e logo âncora
(36% no exemplo; mínimo orientado 28%). Serviço valida holds contínuos de até
2500 ms e fotos/logo com transforms distintos, sem gaps, de handoffEnd até end.
Tempos derivados do plano; sem janela fixa ou limite arbitrário para cenas vivas.
Contratos antigos e vídeo preservados; Music/mix (M4) não alterados.

286 unitários, 10 Node e três integrações PostgreSQL `_test` passaram. Intent e
validador com 100% de linhas/branches; Ruff/formato local aprovados. `make ci`
parou nas 66 ocorrências de lint preexistentes; cobertura/CI global pendentes.
Sem A5b, auto-injeção, mudança de renderer, TTS/avatar ou chamada paga.
Acabamento full-bleed, legibilidade e energia ainda exigem novo MP4 autorizado
e revisão do titular. Não há aceite E2E.

## 17/11/2026 — ensaio v4 Café Aurora: gaps M1–M4 (só docs)

Documentado diagnóstico de `versao-1 (4).mp4` (logo mínima no fecho; ~82% quase
estático; cartaz editorial; fecho morto; mix fraco) e backlog M1–M4 em
[motion-ensaio-cafe-aurora-v4-gaps-2026-11-17.md](design/motion-ensaio-cafe-aurora-v4-gaps-2026-11-17.md),
com prompt para outro chat. Sem código, chamada paga ou aceite E2E.

## 17/11/2026 — photo L1–L3: logo, ritmo do fecho e foto dominante

Implementação autorizada pelo titular após o diagnóstico v3. Novas capturas
photo de produção usam `motion-photo-intent-v3`, `instagram-reel-photo-v15`
e repertório default com staging `business-reel-v7`, com hashes pinados.
Quando `assets/logo.png` existe no pacote, o plano deve conter elemento
`role=image` com esse asset; ausência ou substituição por texto resulta em
`MOTION_PHOTO_LOGO_REQUIRED`, antes de implementar. O inventário de planejamento
inclui `brand_logo` e seu preview, além das até quatro fotografias. A logo não
conta como foto para a relação `photo_dominant` do staging.

Contrato/skill/regras orientam holds de leitura ≤ ~2–2,5 s, full-bleed 9:16
com cover/foco protegido, overlays legíveis e inset somente com intenção
justificada. No fecho/handoff, pelos tempos do plano, fotos/díptico mantêm KB e a logo mantém
micro-movimento de escala. O exemplo v7 mostra `<img src="assets/logo.png">`,
recebe `closingPhotos` fora do wrapper que sai e anima ambos até o fim.
Refinamento solicitado: removida a janela fixa do intent/skill/regras do
repertório. Com logo no pacote, o contrato exige que o HTML do fecho renderize
`<img src="assets/logo.png">` visível; só declarar no plano não basta.
Hashes da fatia L1–L3 em desenvolvimento atualizados; versões históricas intactas.
A exigência de HTML é instrução de implementação, não novo gate de inspeção DOM.
Validação do refinamento: 81 testes focados passaram, incluindo payload de
planejamento/implementação e integridade dos hashes; intent com 100% de
linhas/branches. Ruff/formatação passaram; make ci repetido segue com 66
ocorrências de lint. Sem chamada paga, novo MP4 ou aceite E2E.
Exige adaptação, instanciação em scene_init e chamada em seek absoluto;
não é auto-injetado nem um storyboard fixo. Ritmo/composição são orientação
forte, não gates A5b nem prova de visibilidade no MP4.

Intent v1/v2, regras v1/v2, skill v14 e repertório v6 continuam íntegros para
replay; snapshots capturados não são migrados. Vídeo conserva skill v13 e
default v5; seleção explícita de repertório permanece respeitada. Nenhuma
mudança de Music/mix, renderer, TTS/avatar ou chamada paga.

Validação desta fatia: 254 testes unitários passaram (contratos, plano,
loader, payload do provedor, staging, skills/repertório e replay); intent com
100% de linhas/branches no recorte. Cinco testes Node passaram, incluindo
fecho 11–15 s e seek reverso determinístico. Três integrações PostgreSQL
lab/WhatsApp passaram no banco dedicado `_test`, com roles restritas.
Ruff/check de formato dos 11 arquivos Python alterados e diff-check passaram.
`make ci` executado com cache local permitido parou nas mesmas 66 ocorrências
de lint já documentadas; CI global e cobertura global 100% não estabelecidos.
Mypy global também falhou (183 erros em 31 arquivos); não é declarado verde.
Nenhuma exclusão de módulos ou relaxamento de gates. Pendente: novo MP4 de
ensaio autorizado e revisão visual/escuta do titular. Sem aceite E2E.

## 17/11/2026 — ensaio v3 Café Aurora: gaps e backlog L1–L4 (só docs)

Documentado diagnóstico de `versao-1 (3).mp4` (melhoria parcial vs v2; holds/
fecho frios; marca tipográfica sem logo PNG) e backlog L1–L4 (logo obrigatória,
ritmo/fecho, full-bleed, mix) em
[motion-ensaio-cafe-aurora-v3-gaps-2026-11-17.md](design/motion-ensaio-cafe-aurora-v3-gaps-2026-11-17.md),
com prompt para outro chat. Sem código, chamada paga ou aceite E2E.

## 17/11/2026 — eliminar conflito de instruções photo antes do ensaio

Revisão confirmou que o scaffolding P1–P3 ainda enviava permissões antigas:
“sem exigir movimento contínuo”, “sem exigir zoom ou scale” e “movimento suave
quando pedido”. Novas capturas usam `motion-staging-photo-v2` e
`PHOTO_MOTION_RULES_V2`, inclusive na política do executor, com Ken Burns contínuo
nos holds. Schema do provedor e validação reconhecem photo v2; photo v1 mantém
texto, semântica e replay originais. Vídeo conserva o staging genérico v1.
Não reescrever snapshots já capturados para corrigir o prompt: o ensaio deve
partir de nova captura. Skill photo v14, intent v2 e repertório v6 permanecem.

Validação: 110 testes no recorte AI/photo/staging passaram, com 100% de linhas
e branches em staging/intent; três integrações lab/WhatsApp passaram no banco
exclusivo `_test`. Regressões verificam o payload completo de planejamento e
implementação sem as três frases, regras no modo silencioso sem staging,
schema photo v1/v2 versus vídeo e preservação de snapshots históricos. Ruff
passou; `make ci` segue bloqueado pelas 66 ocorrências de lint preexistentes.
Cobertura global não estabelecida. O recorte inicial photo/staging teve 86
passes (sobrepõe o recorte de 110; não somar as contagens).

Esta é correção da consistência do prompt, não garantia de acabamento visual.
Helper continua exigindo adaptação/chamada pelo modelo. Sem chamada paga,
novo MP4, aceite E2E, A5b ou alteração de Music/renderer. Próxima evidência:
MP4 de ensaio autorizado e escuta/visual do titular.


## 17/11/2026 — photo P1–P3: holds vivos, texto temporal e handoff

Implementada a direção photo versionada `motion-photo-intent-v2`: Ken Burns
contínuo durante leitura, entrada/saída tipográfica com deslocamento e stagger,
saída antes da passagem e scale na entrega à marca. A orientação de evitar
~2 s sem mudança perceptível não é gate A5b. Tempos, materiais e hash do plano
continuam preservados; o intent de implementação usa a versão capturada.

Novas capturas photo usam `instagram-reel-photo-v14` (derivada localmente da
v13) e, com staging/default, `business-reel-v6` (extensão local da v5), ambos
pinados por SHA-256. O exemplo `makePhotoReelMotion` deve ser adaptado/instanciado
em scene_init e chamado em seek absoluto: pan/scale contínuo, texto temporal e
handoff usam wrappers separados. Não há auto-injeção de helpers. v13/v5 e
intent v1 permanecem íntegros para snapshots históricos; vídeo mantém v13/v5.
Repertório explicitamente escolhido continua respeitado. Nenhuma leitura dos
repos externos, chamada paga, troca de renderer, tarifa/credencial ou mix Music.

Validação: 135 unitários focados passaram; intent com 100% de linhas/branches.
Quatro testes Node provaram mudança nos holds, stagger/saída, escala, limites e
seek reverso determinístico. Três integrações PostgreSQL passaram no banco
exclusivo `_test`, incluindo snapshots de lab/WhatsApp com roles restritas.
Mais 83 testes de adapters passaram. Ruff/check de formato dos arquivos alterados
passaram. `make ci` parou no lint global (66 ocorrências).
A ampliação para contexto teve 18 falhas nas fixtures de feedback, reproduzidas
com os módulos de produção de HEAD em cópia isolada (18 falhas/19 passes);
o recorte ampliado atual teve 154 passes/18 falhas. Mypy sem cache apontou
cinco erros em trechos não alterados de context/inputs/AI, também presentes
na cópia de HEAD. Cobertura global 100% não
foi estabelecida. Não excluir módulos nem relaxar gates para declarar CI verde.

Pendente: novo MP4 e escuta/visual do titular para aceite E2E. Testes de estado
não comprovam acabamento comercial nem ausência perceptiva de congelamento.
P4/P5, A5b, TTS/Voice e avatar permanecem fora desta fatia.


## 17/11/2026 — backlog motion pós-ensaio Café Aurora (só docs)

Documentado diagnóstico do MP4 `versao-1 (2).mp4` e backlog P1–P5 (Ken Burns,
tipografia cinética, scale/handoff, ritmo, mix) em
[motion-melhorias-pos-ensaio-cafe-aurora-2026-11-17.md](design/motion-melhorias-pos-ensaio-cafe-aurora-2026-11-17.md),
com prompt pronto para outro chat. Esclarecido que skills/repertório em
runtime são snapshots locais pinados; os repos
`meu-braco-direito-skills` e `meu-braco-direito-motion-sources` não são lidos
ao vivo. Sem código, A5b, chamada paga ou aceite E2E.

## 17/11/2026 — lab SSE como fonte de atualização e worker recarregado

Frontend remove polling permanente de run/checkpoints/results. SSE invalida
projeções por tipo de evento, agrupadas em 200 ms; parciais e heartbeat não
consultam snapshots. Conexão/reconexão reconcilia snapshots; fallback de 15 s
somente desconectado e não terminal. Checkpoints só fazem fallback quando há
decisão pendente. Revogação/expiração de sessão interrompe acompanhamento.

Diagnóstico do run fb4c0836-6636-58e4-8533-1233d76cf441: snapshot persistido
com review_checkpoints/storyboard=true e automatic_plan=false. API iniciada
15h46, mas worker desde 15h08 ainda carregava código anterior à mudança de
15h43. Worker recarregado (PID 54401) após verificar zero runs queued/running
do lab. Snapshot pausado não alterado, sem aprovação fictícia, retomada ou
chamada paga. Novo reel usa construção automática e aprovação final mantida.

Validação frontend: sete testes focados passaram, incluindo componentes reais
sem polling por 30 s conectados, fallback/reconexão e isolamento por run.
Três testes de descoberta em CreationLabPage.test.tsx falharam na execução mais
ampla; suíte global não está verde. Aceite manual na UI permanece pendente.


## 17/11/2026 — lab: construção automática, aprovação somente da peça pronta

Por solicitação explícita do titular, esta decisão substitui Q5b/A2: novos reels
do lab não exigem aprovação intermediária de plano, render ou storyboard. Fotos
usam planned_photo_request(human_review=False), como WhatsApp: planejamento e
validação automáticos antes de implementar. Vídeos seguem o caminho produtivo
automático, inclusive em drafts antigos ainda não iniciados. Não são emitidos
eventos fictícios de aprovação. Aprovação final approve-piece, RLS, Music,
reservas, revisão e integridade permanecem; nenhuma geração paga nesta mudança.

Frontend remove a galeria de frames e seus downloads. Checkpoints legados e
perguntas de outros formatos permanecem compatíveis. Runs já iniciados conservam
snapshot/contrato original: não foram migrados, retomados ou cobrados. Para usar
o novo comportamento, reiniciar API/worker e iniciar um novo reel. Frames
internos de revisão automática continuam necessários e não são aprovação humana.

Validação: 15 testes unitários (planejamento photo e snapshots de vídeo) e três
de integração photo lab/WhatsApp passaram no banco dedicado _test. TypeScript
do frontend e Ruff da fatia passaram. Make ci bloqueado no lint global com 66
ocorrências. Aceite UI/MP4 e cobertura global permanecem pendentes.


## 17/11/2026 — leituras concorrentes do storyboard no lab

Correção da contenção nas consultas de frames, checkpoints e resultados: essas
leituras usam advisory lock compartilhado por run; mutações mantêm o lock
exclusivo padrão. A decodificação dos payloads ocorre após encerrar a transação,
sem manter lock/conexão durante essa etapa. RLS, autorização/auditoria e a
rechecagem de expiração/bytes antes de liberar o frame permanecem vigentes.

O relato do run `1095bbe0-ffc8-5242-8e5f-9ca0ec3ad36d` contém DBAPIError em
leituras simultâneas, mas não SQLSTATE; portanto a atribuição dos 500 à contenção
é hipótese sustentada pelo caminho exclusivo encontrado, não traceback conclusivo.
Não houve regeneração, mudança de orçamento ou chamada paga. Reiniciar a API
e reabrir o mesmo run para confirmar a correção na UI; aceite E2E segue pendente.

Validação: cinco testes unitários de frame (sucesso, expiração, ausência, índice
e bytes alterados); regressão PostgreSQL dedicada verifica leitores simultâneos,
escritores exclusivos, auditoria e revogação RLS. Ruff dos arquivos alterados
passa. Make ci segue bloqueado no lint global (66 ocorrências); cobertura global
100% e aceite UI não foram estabelecidos nesta rodada.


## 17/11/2026 — implementação photo: logo não consome limite de fotos

Após aprovação do plano, o run `f9c135c7-c258-502a-8361-4fc5f2f5ccff` falhou
com `MOTION_AI_ASSET_PREVIEW_INVALID` antes do envio da implementação ao modelo.
O checkpoint continha quatro previews de fotos; o plano usava duas dessas fotos
e o logo. O resolvedor preserva previews disponíveis e acrescenta o logo previsto,
produzindo cinco. O adapter aplicava o limite de quatro sem separar identidade
visual de fotografias da coleção.

Correção: permitir um preview adicional somente com ID `assets/logo.png`.
Mantido limite de quatro materiais e até dois previews de ilustrações quando
habilitadas, mais um logo. Preservadas verificações de asset PNG autorizado,
hash do preview e unicidade. Não descartar fotos, alterar plano ou desativar a
validação para passar. O schema, o plano aprovado, Music e orçamento não mudam.

Validação: 124 testes locais passaram, incluindo preparação real do manifesto
seguida do builder com quatro fotos + logo, além de preview extra, duplicata,
logo não autorizado e hash inválido. Ruff passou; `make ci` continua bloqueado
por 70 ocorrências no lint global. Worker do lab atualizado após conferir que
não havia geração ativa/pendente. Sem geração paga nesta investigação.
O run falho foi preservado; o fluxo atual do lab não retoma checkpoint consumido
de run failed por novo clique de aprovação. Aceite UI/MP4 permanece pendente.


## 17/11/2026 — correção do launcher após reinício não resolver o conflito

Correção do diagnóstico operacional anterior: o titular reiniciou a API, mas o
novo processo ainda recebeu do ambiente de debug os mesmos renderer/tarifa
antigos. Portanto, simplesmente reiniciar não era suficiente. Nenhuma mudança
no cadastro ou plano explica este conflito. A validação completa
`LabMotionRequests.current` do run `f9c135c7-c258-502a-8361-4fc5f2f5ccff` passou
com o `.env` vigente, sob escopo RLS e rollback, sem enviar decisão.

A configuração VS Code `Meu Braço Direito: API (FastAPI)` agora usa
`app.entrypoints.api_debug`, que exige o `.env` local e carrega seus valores com
precedência sobre exports herdados antes de iniciar Uvicorn/importar Settings.
Isso se limita ao launcher explícito de desenvolvimento: precedência de ambiente
na API de produção/worker e proteção de fingerprint permanecem inalteradas.
Não gravar o novo contexto sobre o antigo nem afrouxar aprovação para contornar
incompatibilidades reais. Titular deve parar/iniciar pela configuração corrigida
e aprovar o mesmo plano. Sem novo run, nova aprovação automática ou gasto.

Validação: três testes passaram, cobertura de linhas/ramos de 100% no launcher,
incluindo ambiente herdado antigo, arquivo ausente e entrada como módulo.
Ruff/format passaram. O teste de contexto real não alterou o run. CI global
continua com pendências anteriores de lint; aceite UI/E2E segue pendente.
A mensagem genérica de cadastro duplicado no frontend continua inadequada para
este 409 e não deve ser interpretada como evidência de negócio duplicado.


## 17/11/2026 — aprovação bloqueada por ambiente antigo da API

O checkpoint photo permaneceu `awaiting_approval` após dois cliques com
`MOTION_CONTEXT_CHANGED`. Verificação sob RLS confirmou fingerprint íntegro e
recaptura idêntica com o `.env` vigente: nenhuma divergência no plano/material.
A comparação allowlisted do processo API na porta 8000 identificou dois overrides
antigos em memória: renderer `sha256:e9884862762529bf49086fb579676a7be15a108a5ac1bb88c7c0f44496a6bf51`
e tarifa de entrada IA `2000000` micros/milhão. Plano e `.env` atual usam renderer
`sha256:33f0703c51d90bf69f30c359e8eb71fa68a98b10b568265966c3c8d5025c080a`
e tarifa `2500000`, já configurada antes desta investigação.

A proteção de contexto está correta: não remover a conferência nem reescrever
fingerprint/checkpoint para contorná-la. Necessário parar/iniciar o backend pelo
launcher do titular, que carrega `.env`; refresh do navegador não atualiza o
ambiente do processo. Depois, aprovar o mesmo plano, sem recriar a geração.
O processo de backend do titular não foi encerrado pelo agente. Worker do lab já
usa configuração vigente. Sem alteração de tarifas, aprovação programática,
retry pago ou edição do run nesta investigação. Não houve mudança de código;
validação foi comparação de contexto e ambiente, somente leitura.

A mensagem de cadastro duplicado vem do fallback HTTP 409 do frontend e não
representa este caso; não há evidência de negócio duplicado. Aceite E2E permanece
pendente até o titular reiniciar o backend e continuar a aprovação.


## 17/11/2026 — correção de cobertura do plano photo no schema do provedor

Ensaio posterior superou a etapa Music (`music_v2_5`, efeito recebido) e falhou
no plano com `MOTION_QUALITY_COVERAGE_INVALID`. Inspeção local do trace confirmou:
os oito requisitos esperados estavam presentes, com disposition e referências
válidas, mas o modelo adicionou `brief_alignment`, `motion_role` e
`narrative_progression`. Esses são checks de revisão, não requisitos adicionais
de `audiovisual.functions`. O schema genérico anterior aceitava IDs livres e até
24 entradas, embora o validador exigisse exatamente o conjunto do contrato.

O schema enviado ao provedor agora deriva os IDs permitidos de
`quality_contract.requirements`, fixa disposition em `satisfy_requirement` e
limita min/max de entradas ao total exigido. `planning_input.quality_coverage`
explicita uma entrada por ID e separa checks de revisão. Modelos/schemas Pydantic
compartilhados e snapshots anteriores não são mutados; sem quality_contract,
a projeção histórica permanece livre. Unicidade e referências continuam
verificadas no servidor. Não apagar extras de respostas existentes nem relaxar
a validação; isso é integridade de contrato, não gate estético A5b.

Validação: 90 testes focados passaram (schema/provider real com transporte fake,
qualidade, geração e regressões A2/A3/A5a). Regressão sintética reproduz os três
IDs extras; testes mantêm rejeição de duplicatas/referências inválidas e garantem
que o schema compartilhado não muda. Ruff/format dos arquivos alterados passaram;
`make ci` continua bloqueado por 70 ocorrências no lint global. Sem retry pago,
reset do run, edição do plano armazenado ou mudança de orçamento/cache/ledger.
Worker do lab atualizado após verificar ausência de geração ativa/pendente.
Aceite UI/MP4 e escuta humana continuam pendentes; novo ensaio é iniciado pelo titular.


## 17/11/2026 — falha Music no ensaio: diagnóstico seguro de HTTP

O ensaio do titular chegou à geração `music_v2_5` e terminou `run.uncertain`
com `MOTION_MUSIC_PROVIDER_FAILED`; reserva Music de US$ 0,10 permanece incerta.
O adapter anterior descartou status/corpo HTTP, impedindo determinar a causa
retrospectivamente. Não houve retry, geração diagnóstica, reset de run/cache ou
liberação de reserva. Não presumir cobrança nem ausência de cobrança.

Consulta gratuita `GET /v1/user/subscription` retornou HTTP 401 com categoria
`missing_permissions`: falta permissão para essa consulta. Isso não comprova
falta de permissão Music; titular deve verificar a permissão de geração na chave.
Contrato de compose revisado na documentação oficial; causa original permanece
não confirmada, sem atribuí-la a formato/modelo/plano por inferência.

Adapter agora conserva códigos estáveis `MOTION_MUSIC_HTTP_<status>` e sufixos
somente de categorias em allowlist (permissão/chave/quota/formato etc.). Leitura
de erro limitada a 16 KiB; texto livre, headers e secrets não são persistidos
nem exibidos. O código seguro percorre o tratamento de erro existente até o
trace. Falhas de transporte continuam incertas; nenhuma repetição automática.
A correção melhora o diagnóstico de respostas futuras, não recupera a resposta
perdida nem resolve a causa do provedor por si só.

Validação: 47 testes locais passaram, cobertura de linhas/ramos de 100% no
adapter; ruff/format passaram. Sem gasto nesta investigação. Orçamentos, cache,
ledger e estado do run preservados. CI global mantém pendências anteriores.


## 17/11/2026 — preparação operacional para aceite A1–A5a

Titular autorizou rebuild local/digest e, em confirmação explícita, Music:
reserva `100000` micros (US$ 0,10), tarifa `150000` micros/min (US$ 0,15/min),
teto mensal `1000000` micros (US$ 1). Valores aplicados somente no `.env`;
orçamentos OpenAI preservados. Flag Music/direitos já autorizadas permanecem on.
Nenhuma chamada paga foi feita nesta preparação; gasto começa com ensaio do titular.

Migração **somente 0133_motion_music** aplicada ao banco local do lab, antes em
0132; tabela presente com RLS e FORCE RLS. Sem limpeza, dados de teste ou migração
para outras revisões nesse banco. Renderer reconstruído com contexto isolado,
dependências locais e build sem rede; `.env` usa `sha256:33f0703c51d90bf69f30c359e8eb71fa68a98b10b568265966c3c8d5025c080a`.

Novas gerações e ledger usam `music_v2_5`; cache existente continua reutilizável.
Fontes verificadas: [modelo vigente](https://elevenlabs.io/docs/overview/capabilities/music)
e [preço API](https://elevenlabs.io/pricing/api). O preço é referência de configuração,
não reconciliação de fatura. Testes locais do adapter/serviço: 37 passaram;
Ruff/format dos arquivos alterados passaram. CI global continua com pendência
anterior de lint; não declarar verde nesta rodada operacional.

Verificação local concluída: a imagem nova produziu MP4 sintético de 2s,
20 frames de evidência decodificados e `music_integrity` com áudio de 2000ms,
além de pico não vazio. Artefatos locais em `.local/reel-acceptance-20261117/`.
Isso valida integração técnica, não qualidade artística ou escuta de ElevenLabs.
Worker dedicado do lab reiniciado com virtualenv/código/configuração novos e
poller de atividades confirmado no Temporal. Nenhum pedido de geração foi enviado;
os eventos pendentes encontrados eram `creation_lab.piece_approved`, fora do
conjunto consumido pelo worker do lab. Backend/frontend ficam para o titular iniciar.

Checklist do titular: iniciar backend/front após esta atualização e criar **novo**
ensaio Café Aurora (não retomar snapshot antigo). Usar fotos autorizadas e 15s.
Conferir/aprovar plano no lab: fotos/relações, leitura, handoffs, SFX justificado
ou omissão explícita. No MP4 ouvir trilha/fades, conferir leitura/progressão e
adequação dos efeitos; inspecionar `music_integrity`, `audio_measurements` e
`photo_metrics` no diagnóstico. Depois repetir calmo/energético/poucas fotos.
Cache pode evitar nova geração Music; não presumir três cobranças. Aprovação
humana ainda pendente; A5b/TTS/avatar fora do escopo e sem limiares estéticos.


## 17/11/2026 — A5a: SFX opcionais no planejamento photo compartilhado

Novos photo reels montados por `planned_photo_request` (lab e WhatsApp) passam
`sound_library_id=public-cc0-v1` ao caminho audiovisual autorizado. O loader
carrega os dois arquivos locais com hashes fixados: `coffee-pour` e `cup-contact`.
Nenhum download, catálogo de trilha ou escolha de faixa pelo cliente foi criado.
Photo reel sem esse planejamento/seleção não carrega a biblioteca. Pedidos de
silêncio reconhecidos pela política existente A1 (inclusive sem música/trilha)
ficam sem SFX; pedidos históricos sem biblioteca não são promovidos implicitamente.

Cada candidato exige seleção justificada em `audiovisual.sounds` ou omissão
explícita com motivo em `omitted_sounds`. Seleção exige hash autorizado, ação,
elemento/beat não estático e intervalo compatíveis; não é obrigatório usar efeitos.
As regras capturadas esclarecem que servir/contato são representações editoriais
planejadas, nunca prova de ação/som ocorrido dentro da fotografia. Ausência de
justificativa ou de ação exige omissão, não invenção de movimento na foto.

O mix existente adiciona `role=effect` e conserva a faixa ElevenLabs `role=music`
integralmente. SFX não substituem Music nem preenchem a duração para disfarçar
sua indisponibilidade. Com Music off/sem reserva, efeitos pontuais justificados
continuam opcionais; omitir ambos mantém silêncio. A1–A4, aprovação humana do
lab, validação automática WA, orçamento sem auto-upgrade, staging photo, intent,
diagnósticos informativos e `MOTION_RENDER_MUSIC_INVALID` permanecem preservados.

Validação: 174 testes unitários focados passaram, incluindo A1–A4 e A5a,
com 100% de cobertura de linhas/ramos em `motion_photos` e `motion_sound_library`.
Ruff/format dos seis arquivos Python alterados e mypy dos dois serviços acima
passaram. A primeira execução detectou um import em escopo incorreto, corrigido
antes da repetição. Seis testes de integração PostgreSQL `_test` passaram
(photo lab/WhatsApp, cache/ledger Music e decode sintético, sem API externa). `make ci` continua bloqueado no lint global
(70 ocorrências fora desta fatia); não há CI global verde nem aceite E2E.

Não houve rebuild, chamada paga, download, mudança de tarifa/reserva/`.env` ou
migração operacional. Aceite E2E/escuta continua pendente. Próxima rodada exige
autorização operacional para rebuild do renderer, configurar reserva/tarifa/teto
Music, verificar migração 0133/modelo Music vigente e ensaiar UI/MP4 com escuta.
A5b só após amostra e calibração humana; TTS/Voice/avatar fora desta mudança.


## 17/11/2026 — A4: diagnóstico informativo e integridade da música no MP4

Photo reels persistem `motion-photo-diagnostics-v1` em `diagnostics.photo_metrics`,
no recibo durável do render e na versão criptografada, disponível no diagnóstico
do lab. Diferença média normalizada de pixels RGB (amostras reduzidas a 64×64)
e percentual de pares quase estáticos (< 0,01) são **descritivos**, nunca gates.
Os tempos amostrados acompanham os valores: percentual de pares não significa
percentual da duração nem prova de movimento contínuo. Variedade de transições
conta descrições distintas do plano, não efeitos observados. Força narrativa
registra quantidade de momentos declarados e fica **sem score**, dependente de
calibração humana. Sem pares suficientes, medidas visuais são nulas.

Essas métricas ficam fora da entrada de revisão/correção automática, impedindo
que sejam convertidas em requisito de aprovação. Holds, peças calmas e frames
idênticos continuam permitidos. Não há A5b, SFX, TTS/Voice ou avatar nesta fatia.

Integridade: o renderer mantém validação/decode de MP4, codec, resolução, fps,
duração e contagem de frames. Com trilha autorizada de papel `music`, exige uma
stream de áudio cobrindo o término planejado (tolerância técnica de 25 ms) e pico
não vazio medido no áudio decodificado. O serviço exige esse comprovante antes
do upload; falha estável `MOTION_RENDER_MUSIC_INVALID`. Não há mínimo estético de
volume: sinal baixo válido passa. A medida é do mix, não prova de atribuição de
cada fonte. Material, contratos e orçamento continuam nos validadores existentes.
Silêncio autorizado por A1 off/sem reserva continua válido.

**Operação:** é necessário reconstruir/usar a imagem do renderer com esta mudança
antes do ensaio com Music; imagens anteriores sem comprovante de integridade da
trilha serão recusadas pelo serviço. Nenhuma imagem foi publicada/reconfigurada,
nenhuma chamada paga, migração do lab ou alteração de `.env`/tarifa/reserva ocorreu.
Persistem: reserva/tarifa/teto Music, verificar migração 0133 no lab, verificar
`music_v2_5` antes da primeira geração paga e obter teto explícito. A1–A4 não
estão aceitos E2E: falta ensaio UI/MP4, avaliação visual e escuta humana.

Validação: 127 testes unitários focados passaram (A1–A4, orquestração e correções),
com 100% de linhas/ramos no novo serviço de diagnóstico. Os 190 testes Node do
renderer passaram com 100% de linhas/ramos/funções, incluindo sinais sintéticos
FFmpeg e regressões de MP4 inválido, áudio ausente/vazio/curto. Seis integrações
PostgreSQL `_test` passaram (cache/ledger Music e photo lab/WhatsApp). Ruff/format
dos arquivos Python alterados e mypy do novo serviço passaram. `make ci` continua
bloqueado no lint global: 70 ocorrências fora dos arquivos desta fatia; não há
CI global verde nem afirmação de cobertura global de 100%.


## 17/11/2026 — A3: implementação visual e tipografia pela intenção

Novos planos photo capturam `motion-photo-intent-v1` no serviço compartilhado.
O contrato orienta planejamento, implementação e revisão/correção por progressão
perceptível, hierarquia/contraste/quebras de texto e tempo de leitura, além de
handoffs justificados por origem, travessia e destino. Holds podem sustentar
leitura ou contemplação; não há obrigação de scale, zoom, MotionV1, efeitos,
quantidade de cortes ou CTA. Sem novos gates estéticos ou métricas A4.

Na implementação, `photo_implementation_intent` projeta os tempos, beats de texto,
direção, desenvolvimento e transições do plano validado, vinculado ao seu hash.
A projeção não replaneja nem altera áudio. O contrato fica no snapshot; replay
anterior sem A3 não ganha regras novas. Lab mantém checkpoint humano e WhatsApp
validação automática de A2; trilha/cache A1 permanecem intactos.

Validação local: 13 testes unitários A2 passaram. A suíte focada A2/A3/staging
passou com 42 testes e cobertura de linhas/ramos de 100% no novo serviço A3.
A integração A2 revelou fixture sem chave de criptografia; adicionada chave
sintética efêmera, sem credencial real. Repetição: 3 testes de integração passaram
no PostgreSQL dedicado `_test` (isolamento das fotos e origens lab/WhatsApp).
Ruff dos arquivos alterados passou. `make ci` parou no lint global (70 ocorrências);
o gate global continua pendente e não equivale à cobertura localizada.

Sem chamada paga, alteração de tarifa/reserva, migração do banco do lab ou
mudança no `.env`. A1/A2/A3 não estão aceitos E2E: faltam ensaio UI com plano e
MP4, progressão/leitura verificadas e escuta humana. Music segue dependente da
configuração de reserva/tarifa/teto e autorização explícita de gasto; migração
0133 operacional e escolha do modelo Music vigente continuam pendentes de
verificação na rodada própria. A4/A5, TTS/Voice e avatar fora desta mudança.


## 17/11/2026 — A2: planejamento photo compartilhado; testes adiados pelo titular

Escopo final desta rodada: **somente A2**, conforme a última instrução do
titular. A3–A5, TTS/Voice, avatar e gates estéticos não foram implementados.
O titular dispensou merge como pré-requisito, confirmou plano ElevenLabs
Starter+ e chave local e autorizou Music no `.env`. Foram habilitadas somente
as flags de execução Music e confirmação de direitos; credencial, tarifas e
orçamentos preservados. Sem reload de worker, migração operacional, chamada
paga ou teste de ponta a ponta. A ativação local da flag não comprova que os
outros requisitos de execução estejam configurados.

Novos photo reels do fluxo compartilhado por lab/WhatsApp usam preparação
vinculada às fotografias autorizadas, plano audiovisual separado do código e
contratos versionados `proposed-photo-output-v1`, `motion-photo-quality-v1` e
`motion-staging-photo-v1`. `photo_dominant` exige fotografia autorizada como
protagonista; `integrated` exige uma fotografia autorizada no conjunto visual.
`graphic` continua disponível para cenas gráficas, sem classificar toda foto
como grafismo. Não se aceita `recording_dominant` no contrato photo nem se
inventa vídeo, voz ou transcrição. Schema enviado ao modelo fixa versão e
relações válidas do contrato; snapshots antigos conservam seus contratos.

A origem do pedido, não o modo da UI, define a aprovação: lab sempre captura
checkpoint humano de plano (inclusive modo “automatic”); WhatsApp usa
`automatic_plan` e implementa após os validadores compartilhados, sem emitir
`motion.plan_approved`. O plano continua imutável na implementação. Esta
mudança cobre novos pedidos de fotos; não reescreve tentativas históricas.

Admissão photo exige capacidade para plan + implement + review e os pares
correct/review configurados: `(3 + 2*max_corrections) * reserva`. Antes de
implementar, revalida o saldo para implementação/revisões/correções e imagens
declaradas. Insuficiência produz `MOTION_CONSTRUCTION_BUDGET_REQUIRED`; nenhum
teto é ampliado. A seleção/cache/mix de ElevenLabs Music permanece em A1.
Não foi habilitada biblioteca Freesound para novos pedidos nesta fatia.

Validação desta rodada: revisão de código, Ruff e formatação dos arquivos
alterados; `git diff --check`. Adicionados testes unitários de semântica,
schema, orçamento e roteamento lab/WhatsApp, mais integração do assembler
compartilhado com anexos privados/RLS. **Testes não executados**, por instrução
expressa do titular; não há resultado novo de cobertura, CI ou aceite de A2.
Pendentes: executar os testes da fatia/CI e ensaio de ponta a ponta posterior,
com teto explícito antes de qualquer chamada paga; avaliar plano e MP4 pela
UI. Os resultados antigos de A1 abaixo são evidências históricas separadas.

## 17/11/2026 — A1 implementada: Music privado, execução desativada

Autorização desta rodada: implementar somente A1. Adapter ElevenLabs Music
(`music_v1`, instrumental, MP3, uma tentativa, resposta limitada a 1 MiB),
seleção determinística de mood por pedido/fatos confirmados e cache interno
criptografado em PostgreSQL. Cache por negócio + mood + duração, com hash e
vínculo à operação; sem catálogo ou escolha/download de faixa pelo cliente.
Freesound continua reservado ao caminho existente de SFX. A2–A5, TTS e avatar
não fazem parte desta mudança.

O serviço compartilhado prepara a trilha e a reutiliza nas retomadas de plano,
storyboard e recuperação. Mix `motion-audio-v2`: volume 0,18, fade-in 500 ms,
fade-out 800 ms; preserva música quando o caminho existente acrescenta SFX.
Gera pelo menos 15s e cobre a duração do reel (até 60s); não inventa vídeo-fonte.
Novos snapshots usam política `elevenlabs-music-v1`; os antigos conservam o
caminho de biblioteca capturado.

Flag `elevenlabs_music_execution_enabled=false`, chave SecretStr, confirmação
explícita de direitos comerciais, tarifa e reserva/teto mensal inicialmente
zero. O teto Music é por tenant/mês UTC, compartilhado entre lab e produção;
os limites de pedido e o ledger administrativo/comercial continuam aplicáveis.
Reservas são duráveis antes da API; valor estimado não é tratado como fatura.
Falha incerta mantém hold e impede repetição automática. Cache/mês usam RLS,
login restrito, auditoria/outbox e transações curtas sem rede sob locks.
Pedido de silêncio ou configuração/orçamento indisponível mantém silêncio com
status interno; áudio selecionado vazio, alterado ou curto falha explicitamente.

Migração `0133_motion_music` aplicada somente ao banco dedicado `_test`.
Nenhuma leitura/exposição de chave real, chamada paga, download Freesound,
ativação de flag, reload de worker ou migração do banco do projeto.

Validação: 40 testes A1 aprovados com provider fake, HTTP simulado, cache/RLS,
concorrência do teto mensal, ledger real e MP4 sintético de 15s produzido pelo
mixer de produção. Áudio final decodificado com duração, energia não nula,
fades e ausência de clipping verificados. Módulos novos com 100% linhas/branches.
O CI global permanece bloqueado: `make ci` para em 74 erros de lint; mypy
aponta 183 erros em 31 arquivos. Suíte ampliada de motion: 1.395 passaram e
19 falharam; as mesmas 19 falhas foram reproduzidas carregando o código de
`motion_context.py` do HEAD (sem substituir arquivos do workspace). Os oito
testes Node do mixer passaram. Não declarar cobertura global de 100% nem
mudança pronta para merge.

Pendente: resolver gates globais; migração operacional planejada; confirmar com
o titular chave local, plano Starter+/direitos e teto antes de qualquer ensaio
pago. Escuta/aceite de trilha real ElevenLabs e avaliação criativa do MP4 ainda
não realizados. A prova sintética verifica integração, não qualidade musical.
Contrato HTTP consultado: https://elevenlabs.io/docs/api-reference/music/compose
(não confirma preço, assinatura ou autorização de geração).

## 17/11/2026 — trilha photo reel: ElevenLabs Music (decisão)

- Decisão do titular: trilha via ElevenLabs Music (gerar + cache interno;
  cliente não escolhe faixa); Freesound CC0 só para SFX; Voice/clonagem depois.
- Registrado em `docs/DECISIONS.md`, PROJECT, SDD, BL04 e no plano A1 de
  [motion-plano-reels-15s-foto-2026-11-17.md](design/motion-plano-reels-15s-foto-2026-11-17.md).
- `.env.example` documenta o nome previsto da chave local.
- Sem integração de adapter, sem chamada paga e sem commit de segredo neste ato.

## 17/11/2026 — plano documentado: reels 15s de fotos (A0–A5 + TTS)

- Publicado
  [motion-plano-reels-15s-foto-2026-11-17.md](design/motion-plano-reels-15s-foto-2026-11-17.md)
  com fatias A0–A5, fatia N (TTS), aprovações lab/WA, custo e checklist A0.
- Decisões da entrevista do titular registradas (Q1–Q7): só documentação agora;
  A0 manual; candidatos CC0 antes de pinagem; silêncio sob pedido/inelegível;
  checkpoint de plano no lab; WA automático; TTS como fatia extra; teto ≤ US$ 5
  para a primeira prova paga futura.
- Sem código, download, render, worker reload ou geração paga neste ato.
  PROJECT, SDD e BL04 apontam para o plano. Execução de qualquer fatia exige
  OK explícito posterior.

## 17/11/2026 — schema de geração respeita habilitação de staging

Tentativa af31c6b3-b273-5871-a2f5-64e0cab96944 falhou com
MOTION_STAGING_UNEXPECTED. Trace autenticado mostrou contexto sem staging_contract,
schema permitindo MotionStaging ou null e composição recebida com staging preenchido.
O problema era a divergência entre o schema enviado e o contrato aceito pelo serviço,
não indisponibilidade do renderer nem preparação de arquivos.

Adapter compartilhado agora restringe o campo staging a null quando o contrato não
está habilitado. Mantém schema de staging completo quando habilitado e preserva o
validador de serviço, sem apagar dados da resposta nem liberar contratos ausentes.
Restrição vale para geração e correção; modelos Pydantic reutilizáveis não são
mutados. Orçamentos, efeitos e respostas históricas preservados.

Validação: 102 testes direcionados de adapter, staging e geração passaram, com novas
regressões de geração/correção sem staging e schema habilitado preservado. Ruff e
formatação passaram nos três arquivos alterados. make ci, com cache gravável, parou
no lint preexistente do repositório (76 erros na execução, um E501 local corrigido
sem mudar o texto). Mypy apontou três erros no trecho de streaming não modificado.
CI completo/cobertura 100% e integração PostgreSQL não comprovados nesta intervenção.

Zero execuções queued/running antes do reload; worker PID 30614 confirmado no Temporal.
Sem nova geração paga ou reescrita da tentativa encerrada. Pendente: validação
completa pela UI e resolução dos gates globais; os testes dirigidos não comprovam
qualidade visual nem sucesso de todas as etapas posteriores.

## 17/11/2026 — renderer local atualizado para o contrato de fingerprints

Tentativa 6a8fbec3-5825-5695-8435-cb00af95e687 falhou com
MOTION_RENDER_INVALID_OUTPUT. Trace de render confirmou fingerprint_frames=true.
A imagem configurada continha runner antigo sem frame_fingerprints e sem
instrumentação audio_measurements, incompatível com o adapter atual. Não se
relaxaram as validações de saída ou isolamento.

Construída imagem local com os arquivos atuais de app/assets/motion_html_renderer
sobre a base instalada, usando contexto temporário contendo somente esses arquivos.
Digest validado e configurado no .env local:
sha256:d95f88a43e845795a3f9146b71794db5d29731ec40e356d934e57743507dbcf4.
Sem mudança de código ou orçamento. Zero pedidos queued/running antes da troca;
worker dedicado recarregado e PID 27418 confirmado nas duas filas do Temporal.

Validação: mesma peça sintética silenciosa de 64x64, três quadros, com fingerprints,
falhou com MOTION_RENDER_INVALID_OUTPUT na imagem anterior e passou na nova,
com MP4 de 2.184 bytes e três fingerprints. Os 122 testes existentes do adapter
passaram. Sem chamada paga, migração ou CI integral nesta intervenção; teste real
usou somente conteúdo sintético. A tentativa encerrada não foi reescrita nem
repetida. Pendente: geração completa e avaliação visual pela UI. A compatibilidade
da imagem não era coberta pela verificação anterior de mera disponibilidade.

## 17/11/2026 — tarifa de entrada de motion alinhada à política interna

Tentativa ac4178c1-8634-5811-bdd8-f913e054bf6d falhou com
MOTION_COST_TARIFF_UNDERESTIMATED. A configuração local usava 2.000.000 micros USD
por milhão de tokens de entrada, abaixo do mínimo conservador de 2.500.000 exigido
por validate_tariff (política sol-standard-2026-11-09). Ajustado somente esse
parâmetro no .env ignorado pelo Git. Trata-se de alinhamento à política existente,
não de nova verificação da tabela comercial do provedor. Tarifa de saída, reserva
de US$ 0,85 e orçamento de requisição de US$ 3,70 preservados.

Confirmados zero pedidos queued/running antes da intervenção. Worker dedicado
recarregado; PID 22405 registrado como poller de workflow e atividade no Temporal.
Validados readiness administrativo, tarifa e custo máximo de saída dentro da reserva.
56 testes existentes de motion_budget/motion_effects passaram, incluindo bloqueio
de tarifa inadequada antes da contagem/submissão. Sem alteração de código, CI
integral ou nova geração paga. A tentativa encerrada não foi repetida.

Pendente: nova tentativa pela UI. A admissão de custo total ainda depende da contagem
real de tokens do payload; readiness e tarifa válidos não comprovam geração completa
nem qualidade visual. Verificação operacional anterior não cobria validate_tariff.

## 17/11/2026 — configuração local de motion restabelecida

Após autorização explícita do usuário, adicionadas ao .env local ignorado pelo Git
as opções motion_execution_enabled=true e motion_ai_mode=openai e a conexão
correlator_database_url do login restrito já configurado no worker Docker, adaptada
ao endereço local do PostgreSQL. As três opções estavam ausentes do .env; os valores
desativados vinham dos padrões. Credenciais não foram exibidas nem versionadas.
Orçamentos e tarifas existentes preservados.

Leitura administrativa confirmou zero pedidos queued/running antes do reinício.
Conexão do correlator validada com rolsuper=false e rolbypassrls=false. Encerrado
somente o worker dedicado anterior e iniciado make creation-lab: PID 20119 confirmado
como poller de workflow e atividade. motion_execution_ready(administrative=True)
retornou true e a imagem configurada do renderer está disponível no Docker local.

Sem alteração de código, migração, testes/CI ou geração paga nesta intervenção.
O pedido encerrado ec9ceb40-d0db-52b2-bc14-2e3f3e352ef3 não foi reaberto nem duplicado.
Pendente: nova tentativa pela UI para validar geração completa e qualidade visual.
A inicialização do worker dedicado continua manual via make creation-lab após
reiniciar a máquina; não foi instalado supervisor de processos.

## 17/11/2026 — fila do laboratório sem worker e bloqueio de motion

Diagnóstico operacional do pedido ec9ceb40-d0db-52b2-bc14-2e3f3e352ef3:
estado queued e zero pollers de workflow/atividade na fila exclusiva do laboratório,
embora os contêineres principais estivessem ativos. Iniciado make creation-lab em
processo independente (launcher PID 15923); Temporal confirmou um poller de cada
tipo. O pedido existente saiu da fila e terminou failed com
MOTION_EXECUTION_NOT_CONFIGURED; não foi criado pedido duplicado.

Configuração local lida pelo worker: motion_execution_enabled=false,
motion_ai_mode=disabled e correlator_database_url ausente. Credencial de provedor,
renderer e limites de custo presentes não bastam para habilitar esse fluxo.
Flags de execução paga e credenciais não foram alteradas nesta intervenção.
O worker dedicado precisa ser iniciado separadamente dos contêineres; sua ausência
foi confirmada, mas a causa de encerramento do processo anterior não foi apurada.

Validação operacional por leitura com ator administrativo configurado/RLS e consulta
ao Temporal. Sem alterações de código, migração ou execução de testes/CI. Pendente:
restabelecer a configuração explícita de motion e então solicitar nova tentativa;
o pedido encerrado não foi reescrito ou repetido automaticamente. A qualidade do
reel com fotos continua sem validação por esta intervenção.

## 16/11/2026 — reel por mensagem sem vídeo de entrada

O fluxo produtivo compartilhado por WhatsApp e laboratório aceita pedido de reel
sem vídeo: usa fotos autorizadas do acervo e prioriza imagens anexadas, dentro do
limite existente de quatro fotos. Somente a ausência de fotos disponíveis solicita
um anexo ao cliente. Não é criado um vídeo-fonte fictício. Consentimento, RLS,
contexto/kit confirmado, orçamento por execução, efeitos duráveis, renderer isolado,
revisão e aprovação continuam nos serviços existentes. Feed/story e a preservação
de áudio/duração do vídeo enviado seguem pelos caminhos anteriores.

Decisão de duração: 15 segundos como padrão de produto para reel de fotos, não como
regra universal de mercado. Duração explícita em segundos inteiros é aceita entre
5 e 60; valores conflitantes ou fora do intervalo pedem esclarecimento. O contrato
separa source_asset_id de photo_duration_ms e não admite alinhamento de fala nem
reedição vinculada a vídeo no modo de fotos. O endpoint legado de qualificação
continua exigindo vídeo; o recurso novo pertence à entrada comum por mensagem.

Áudio: usar trilha licenciada disponível, conforme escolha do titular. A seleção
aceita apenas faixa do manifesto local verificado, marcada como música padrão para
reels de fotos, CC0 e suficientemente longa; preserva hash, mistura autorizada e
fades. A biblioteca atual contém apenas efeitos sonoros, logo o resultado atual é
silencioso e registra music_status no contexto/trace. Não se substitui música por
efeito, não se baixa faixa automaticamente e não há chamada paga adicional.

Validação: regressões unitárias adicionadas para duração, separação foto/vídeo,
loader sem leitura de vídeo, ausência de fotos e seleção de música; integração
adicionada para consulta com source nulo e isolamento RLS dos anexos entre ensaios.
Suítes não executadas por instrução do usuário; não houve geração paga. Conferência
estática de sintaxe, formatação, Ruff (sem E501 preexistente nos serviços) e diff.
Worker dedicado recarregado após leitura confirmar zero execuções queued/running;
novo PID 34505 confirmado como poller de atividades do Temporal. Nenhum ensaio
foi retomado automaticamente. Qualidade visual/movimento e percurso
completo permanecem para validação manual pela UI. Curadoria de uma trilha musical
real permanece pendente, sem bloquear a geração silenciosa autorizada.

## 16/11/2026 — worker antigo confirmado e recarregado

As tentativas ed81a554-8eeb-53bb-8cef-a2cf1093ed29 e
fc214884-9d46-5fac-b61f-659c1252e105 continuavam enviando pergunta de formato sem
confirmed_format. Inspeção de processos confirmou API reiniciada às 17h49, porém
worker dedicado iniciado às 16h25, anterior às correções das 17h47. A preparação
local correta não comprovava o código carregado por esse processo persistente.

Leitura autenticada confirmou ausência de execuções queued/running. Encerrado apenas
o worker dedicado antigo e iniciado make creation-lab às 17h51. Novo processo
confirmado como poller da fila de atividades Temporal. Sem alteração adicional de
regra, geração paga ou execução de testes. Ensaios pausados não foram reescritos ou
retomados; continuação manual permanece pendente. Reiniciar apenas a API no VS Code
não recarrega esse worker: mudanças de geração exigem reiniciar também o processo
make creation-lab. Conferir poller ativo antes de repetir ensaios após mudanças.

## 16/11/2026 — formato explícito em conversa reutilizada como pedido novo

Diagnóstico do ensaio e42276d6-1571-51f8-b428-c97de1fe4744: parent_run_id ausente,
texto com pergunta anterior e resposta “Pro feed mesmo” copiados. A correção anterior
cobria apenas continuações vinculadas e não era acionada nesse novo pedido. Não se
atribui o problema a reinício faltante; o escopo da correção era insuficiente.

Agora um pedido raiz com bloco final completo no formato de conversa da UI pode
fornecer resposta inequívoca de formato. Isso não confere proveniência de sistema
ao texto nem autoriza operações: continua sendo conteúdo do solicitante. Resposta
ambígua, negativa, com instruções adicionais ou sem pergunta conhecida mantém a
interpretação normal. Último bloco prevalece; continuações vinculadas ainda usam
a evidência persistida. Sem alteração de orçamento, aprovação ou publicação.

Conferência local da preparação com a mensagem real do ensaio: formato photo e
pergunta format ausente do payload. Nenhuma chamada de provedor ou geração. Ruff,
formatação, sintaxe e diff conferidos; regressões adicionadas, suíte não executada.
Validação completa pela UI pendente. Ensaio pausado não foi reescrito/reiniciado.
API e worker sem reload precisam carregar o código atualizado.

## 16/11/2026 — formato confirmado na resposta de continuação

Ensaio d060263b-c287-55fb-849b-5cbd9e2bb7d8 voltou a pedir detalhes após “Pro feed
mesmo”. Trace bruto mostrou abstenção de formato (unspecified, confiança 0,39);
validação local também encontrava reel nas opções da pergunta anterior concatenada.

Coordenador comum lê a evidência persistida da continuação, separando a pergunta do
sistema da resposta efetiva. Respostas curtas inequívocas a uma única pergunta conhecida
de formato confirmam photo/story/reel. Jev deixa de perguntar formato nesse caso,
recebe confirmed_format e continua avaliando intenção e catálogo. Guarda contra vídeo
não trata alternativas citadas pelo sistema como solicitação do usuário quando há
confirmação explícita. Sem confirmação, proteções anteriores permanecem. Respostas
negadas, ambíguas ou a perguntas diferentes não recebem esse tratamento.

Sem migração, chamada paga extra ou reinício automático da tentativa pausada. Mesmo
caminho para WhatsApp e laboratório. Ruff aprovado em adapter/helper/regressões;
sintaxe e diff conferidos. message_creation mantém E501 preexistentes. Regressões
adicionadas, não executadas conforme orientação. Validação manual pendente; reiniciar
API/worker sem reload antes da continuação. Botão extra de início no laboratório
permanece uma diferença de UI já identificada, não alterada nesta correção.

## 16/11/2026 — pergunta redundante sobre foto já selecionada

Ensaio 7ef01225-dc4c-5cce-b8f4-683498a2dbd7 aguardava envio/escolha de space_photo,
embora o contexto já contivesse a foto de ambiente autorizada. Entrada editorial
agora explicita selected_for_generation e que o arquivo vai ao gerador na etapa
seguinte; modelo não deve pedir reenvio/seleção nem expor nomes técnicos.
Serviço compartilhado resolve perguntas inteiras reconhecidas de envio/escolha da
foto de ambiente somente quando essa referência está selecionada e autorizada.
Perguntas mistas, factuais, de direitos ou materiais ausentes são preservadas.

Resposta original permanece no trace e resolução fica em editorial_questions,
com justificativa e perguntas restantes. Proposta continua passando por validação
factual normal antes da geração. Não há classificador extra, chamada paga adicional,
alteração do prompt visual, composição ou seleção da foto. API/worker sem reload
precisam reiniciar. Ensaio já pausado não foi reescrito nem retomado automaticamente.

Ruff aprovado nos novos serviços, adapter, materiais e regressões; sintaxe/diff
conferidos. Regressões adicionadas, não executadas conforme orientação vigente.
Sem geração ou testes de integração. Validação manual do fluxo permanece pendente.

## 16/11/2026 — proporção da foto na direção visual

Trace do ensaio b496fb2a-dc47-5a9f-a26b-afa6a6e35cc5 confirmou falso positivo em
creative_brief.photo_use: “evitar adicionar elementos gráficos que cubram mais que
20% da foto”. A regra já aceitava a mesma proporção “da imagem”. Foto e fotografia
agora são reconhecidas como dimensões visuais equivalentes somente no briefing
privado. Não autoriza percentuais em texto público nem descontos na direção visual.

Correção no validador produtivo compartilhado; sem mudança de seleção de fotos,
prompt ou kit. Ruff, formatação e diff conferidos. Regressões de cobertura visual,
texto público e desconto adicionadas, não executadas conforme orientação vigente.
Sem nova geração ou alteração do ensaio encerrado. Reiniciar API/worker sem reload;
validação manual da próxima geração permanece pendente.

## 16/11/2026 — seleção conservadora da foto de espaço pelo pedido

Implementado seletor compartilhado por feed/story via mensagem produtiva e laboratório.
Reconhece indicação visual explícita de fachada, balcão, sala/salão ou ambiente/espaço
usando somente space_kind cadastrado. Não interpreta fotos por título e não chama IA.
Sem categoria inequívoca, com negação ou múltiplas categorias, preserva a ordenação
anterior (environment, room, counter, id). Categoria pedida sem foto elegível também
mantém a seleção habitual. Fotos continuam restritas ao negócio, prontas, ativas,
autorizadas e fora de exclusão. Foto anexada mantém precedência no contexto inicial.

Trace de contexto inclui space_photo_selection: categoria pedida, referência e motivo.
Seleção explícita de espaço também prevalece quando o catálogo fornece uma referência
genérica; foto de produto e limites de referências permanecem iguais. Fonte entra no
fingerprint e continua sendo revalidada por versão/hash/direitos. Contextos antigos
sem o novo metadado não falham apenas pela adição do campo. Mudança limitada a peças
estáticas; sem alteração de prompt, kit, modelo, composição, custos ou aleatoriedade.

Validação: revisão estática, sintaxe Python e diff; Ruff aprovado no novo serviço e
regressões adicionadas. creation_lab_images conserva avisos E501 preexistentes fora
dos trechos alterados. Regressões de pedidos explícitos, genéricos, ambíguos e negados
adicionadas, não executadas. Sem testes/build/navegador ou geração paga por orientação.
Validação visual manual pendente. Reiniciar API/worker sem reload antes de nova criação.

## 16/11/2026 — contagem de linhas no briefing do story

Ensaio 21de1a71-4dea-511f-8300-48ff7d464b1d falhou por números 1 e 2 em
creative_brief.hierarchy: “legível em 1–2 linhas”. Evidência privada confirmou
falso positivo tipográfico; formato já era story. Reconhecimento compartilhado
passa a aceitar contagem/faixa de linhas explicitamente ligada a texto ou
legibilidade em orientação privada. Números soltos, quantidades comerciais e
números no texto público continuam sujeitos à comprovação factual.

Alteração em editorial_design_notation, usada pelo fluxo produtivo e laboratório.
Sem alteração do ensaio encerrado, repetição automática, geração paga ou migração.
Ruff/formatação e diff conferidos; sem testes ou navegador conforme orientação.
É necessário recarregar os processos de API/worker antes do próximo ensaio.
Validação manual de nova geração permanece a cargo do usuário.

## 16/11/2026 — custos por tentativa e total do laboratório

Histórico exibe estimativa conhecida por tentativa, quantidade de chamadas sem custo
apurado, reserva dessas chamadas e total comprometido. Orçamento mostra os mesmos
agregados para todo o laboratório/ator, não apenas os cinquenta itens do histórico.
Sumários usam efeitos duráveis, sem ler traces e sem duplicar reservas como despesas.
Ausência de estimativa não vira custo zero: há aviso de parcialidade e reserva separada.
Comprometido mantém a regra conservadora existente; não se liberam reservas nesta fatia.

Leitura autenticada local: estimativa conhecida US$ 0,023722, reservas sem apuração
US$ 2,05 em três chamadas e comprometido US$ 2,474192. Duas imagens recebidas não têm
estimativa persistida; não há confirmação de fatura. Custo final exato permanece
indisponível até apuração do provedor. Sem migração ou chamada paga. Ruff, Prettier e
diff conferidos; sem testes/build/navegador conforme orientação. Validação visual
manual pendente; reiniciar API local sem reload para carregar os campos.

## 16/11/2026 — mensagem original junto da peça em Conteúdos

Cards das peças aprovadas do laboratório e das peças produtivas passam a mostrar
“Mensagem original”. APIs leem a instrução cifrada da execução inicial do mesmo
negócio/origem, preservando o pedido inicial após continuações. Sem vínculo ou texto
disponível, UI informa ausência; não reconstrói a fala a partir do briefing.
Acesso administrativo exclusivo do laboratório e autorização/RLS do produto mantidos.
Sem migração ou geração. Validação: Ruff, Prettier, diff e leitura autenticada das
peças existentes do Café Aurora. Sem testes, build ou navegador conforme orientação.
Conferência visual e jornada produtiva manual pendentes. Backend local sem reload
precisa de reinício pelo operador para disponibilizar os campos novos.

## 16/11/2026 — contraste do botão Ver peça gerada

A regra button-small sobrescrevia o fundo primário sem alterar o texto branco.
O fundo claro agora se aplica somente aos botões pequenos não primários, preservando
fundo roxo e texto branco antes do hover. Alteração compartilhada de CSS, sem mudança
de comportamento. Prettier e diff conferidos; sem testes, build ou navegador conforme
orientação vigente. Conferência visual manual pendente.

## 16/11/2026 — aprovação ausente não significa pendente

Consulta autenticada confirmou aprovação persistida do último ensaio do Café Aurora.
API local em debug estava sem reload e precisa de reinício pelo operador para carregar
o novo campo do histórico. UI passa a distinguir campo ausente de approved=false:
mostra “aprovação não consultada”, evitando pendência falsa em resposta antiga.
Prettier e diff conferidos; sem testes ou navegador. API do operador não reiniciada.

## 16/11/2026 — status no histórico de ensaios

“Seus ensaios” identifica rascunho não iniciado, fila, andamento, espera de resposta,
peça pronta aguardando aprovação, aprovação explícita, erro, resultado incerto e
cancelamento. Aprovação é consultada por tentativa e ator autorizado, sem inferi-la
da conclusão da geração. Lista mantém ordem cronológica, com texto, ícone e cor.
Status recebido pela execução atualiza o cache do histórico; aprovação invalida a
lista. Sem novo polling, migração ou mudança nas regras de criação/publicação.

Validação estática: Ruff, Prettier e diff. Testes e navegador não executados conforme
orientação vigente; conferência manual das situações na UI permanece pendente.

## 16/11/2026 — espaçamento e feedback visível nas peças de teste

Prévia e aprovação recebem separação visual entre legenda, chamada, download e
aceite; Conteúdos exibe cards com padding e data de aprovação. O aviso de revisão
pendente deixa de aparecer após aceite explícito, sem alterar o parecer original.
Feedback privado ganha seção identificada no laboratório e na peça aprovada em
Conteúdos. A listagem administrativa retorna aprovação e comentários da versão,
com o mesmo controle exclusivo de acesso e sem incluir esses dados nas preferências
reais. Salvar avaliação invalida a listagem de testes aprovados na UI.

Validação: leitura autenticada na base local confirmou uma peça aprovada e um
feedback persistido, também retornado pela listagem atualizada. Ruff, sintaxe Python,
Prettier e diff estáticos conferidos. Sem testes, build, typecheck, navegador ou
nova geração, conforme orientação vigente. Conferência visual manual pendente.
Sem migração ou alteração de dados existentes.

## 16/11/2026 — feedback como referência criativa e aprovação privada de testes

Entrevista concluída: comentários livres do cliente devem ser interpretados como
referências flexíveis, não regras fixas. Aceite de teste exige botão explícito;
feedback do laboratório permanece separado das referências reais.

Implementados serviços/API/UI para feedback opcional após aprovação de versão real,
histórico em Preferências de conteúdo, retirada de comentários do contexto e uso
dos doze mais recentes nos próximos pedidos editoriais/motion. Briefing da versão
é disponibilizado quando existente; ausência de contexto não autoriza inferências.
A resposta ao convite WhatsApp tem correlação própria e não inicia ajuste/geração.
Transporte permanece simulado; feedback por mensagem aceita somente texto nesta
fatia. Não houve fine-tuning nem classificação paga adicional.

Aprovar peça de teste registra versão/hash e exibe sua prévia em Conteúdos marcada
Teste, apenas para o administrador autorizado. Sem cópia para tabelas publicáveis,
sem alteração de preferências do cliente e sem aceite automático de peças antigas.
Migração aditiva 0132 aplicada à base local habitual. Leituras autenticadas dos três
negócios e da peça existente confirmadas; worker dedicado recarregado sem execução
ativa. Sem testes, build, typecheck, browser ou geração paga, conforme orientação.
Regressões unitárias adicionadas, não executadas. Jornada manual e provas de RLS/
concorrência permanecem pendentes. Detalhes e limites em
`docs/design/piece-feedback-and-lab-approval.md`.

## 16/11/2026 — preparação de feedback pós-aprovação e testes em Conteúdos

Usuário autorizou duas frentes: feedback ao final de peças aprovadas e exibição
das peças aprovadas de laboratório em Conteúdos com identificação de teste.
Mapeamento e decisões pendentes em docs/design/piece-feedback-and-lab-approval.md.
Entrevista enviada sobre confirmação das preferências, aceite explícito do teste
e eventual aplicação administrativa de preferências vindas de teste. Respostas
não presumidas; implementação dependente aguarda definição.

Aprovação atual é por versão em Conteúdos, separada de publicação. Respostas
WhatsApp hoje encaminham ajustes, exigindo correlação distinta para feedback.
Transporte permanece simulado. Flags selected/simulated existentes não comprovam
aprovação de teste nem isolamento administrativo. Sem alterações de runtime ou
dados, migração, testes ou chamadas pagas nesta preparação.

## 16/11/2026 — prévia visível ao concluir a criação

O ensaio b555466c-c497-5d66-89ed-2683dbbb3aa2 concluiu e persistiu uma versão
PNG selecionada. Leitura pelo serviço autenticado confirmou a listagem e o arquivo
(1.710.257 bytes). A UI mantinha a seleção de prévias vazia e mostrava solicitação
de ajuste antes da imagem, tornando a entrega difícil de encontrar.

A prévia da tentativa atual abre automaticamente uma vez ao disponibilizar a versão,
priorizando a selecionada pelo produto. Depois disso, escolhas manuais são mantidas.
A imagem/vídeo e download vêm antes do formulário de ajuste. O evento de conclusão
oferece “Ver peça gerada”, que leva à seção e pausa a rolagem automática para não
retirar o operador da peça quando o arquivo carregar. Seleção para avaliação recebe
a versão atual como padrão. Comparação de até duas versões continua disponível.

Validação: leitura autenticada de resultado e arquivo existente, revisão estática,
Prettier e diff. Sem testes automatizados, build, typecheck ou navegador, por
orientação vigente. Sem nova geração, custo de IA, mudança produtiva ou reinício
do worker. Recarregar a UI e abrir o ensaio concluído; avaliação visual permanece
pendente. Não é necessário gerar novamente para acessar esta peça.

## 16/11/2026 — margem de segurança e evidência da rejeição numérica

O ensaio `9e6d6c02-277c-5f3d-adfd-df6b4290febb` foi rejeitado por “mínimo 10% de
espaço livre nas bordas” em creative_brief.photo_use. Era instrução de margem,
não número comercial. O reconhecimento anterior de dimensões não cobria espaço
livre/negativo/de respiro ou margem expressa após o percentual. Essas construções
passam a ser reconhecidas somente na direção privada, com as mesmas restrições
de percentual; os números do texto público não recebem essa exceção.

Rejeições editoriais no fluxo comum agora gravam uma evidência privada
editorial_validation antes do encerramento. Para número não confirmado, registra
campo, números residuais e trecho original (limitado a 700 caracteres por campo),
usando a mesma normalização da guarda. Identidade durável deriva do run; evidência
usa a criptografia, autorização e retenção existentes, sem conteúdo nos logs.
O evento trace.recorded dá acesso pelo botão de dados da etapa na UI existente.
Sem nova chamada de IA, retry ou alteração do histórico anterior.

Validação: leitura do trace, revisão, Ruff, sintaxe Python e diff; regressões
adicionadas para margens e diagnóstico por campo, não executadas por orientação
vigente. Sem suíte, build, typecheck ou geração paga. Worker recarregado após
confirmar ausência de execução ativa/na fila. A confirmação funcional permanece
pendente; o reconhecimento é lexical e ainda pode ter limitações de linguagem.
Sem migração ou alteração das reservas anteriores.

## 16/11/2026 — medidas de layout na pré-validação editorial

O ensaio `10690259-4350-55b7-8b79-dbe7c40a162c` recebeu os novos rótulos sem
códigos e voltou a falhar por `20–25% da altura` em creative_brief.photo_use.
Isso especifica a faixa de texto, não um valor comercial. A guarda de números
continuava estreita para medidas legítimas de composição.

O reconhecimento de direção privada passa a tratar famílias de medidas: intervalos
com hífen/travessão ou “a”, proporções percentuais explicitamente associadas a
dimensões visuais, propriedades de layout, pixels, pontos tipográficos, rem e
canvas com dimensões em pixels. Percentuais visuais são limitados a 0–100 por
extremo. Percentual isolado, desconto, quantidade de produtos, preço, prazo e
número desconhecido continuam sujeitos à evidência factual. A exceção nunca se
aplica ao texto público. A regra permanece lexical, sem promessa de compreensão
semântica completa ou eliminação de todos os falsos positivos.

Validação: leitura do trace, revisão estática, Ruff, sintaxe e diff. Regressões
adicionadas para proporção com intervalo, tipografia, dimensões, descontos,
quantidades, prazos e ausência de exceção no texto público; não executadas por
orientação vigente. Sem suíte, build, typecheck ou geração paga. Worker dedicado
recarregado após confirmar ausência de execução ativa/na fila. Nova geração e
conferência visual permanecem pendentes na UI. Histórico e reservas preservados;
sem migração, alteração de dados comerciais ou repetição automática de chamada.

## 16/11/2026 — referências de materiais sem códigos no briefing

O trace do ensaio `90f3d486-8da6-54cb-ad76-cdffa49d2fcf` mostra feed, acervo e
resposta editorial sem perguntas, mas a direção cita `Ambiente ilustrativo de
referência 2` sem o sufixo de proveniência. A guarda só reconhecia o título
completo e rejeitou o número 2. A correção anterior ficou incompleta; não havia
preço, desconto ou quantidade comercial nesse trecho.

Novos briefings usam rótulos de materiais por papel, sem nomes técnicos ou códigos
numéricos, preservando a declaração de imagem ilustrativa. Os títulos originais,
proveniência, IDs e hashes permanecem no snapshot privado, e a geração continua
usando os mesmos arquivos verificados. Ausência da declaração de ilustração não
comprova autenticidade da foto. O reconhecimento de títulos de snapshots antigos
aceita o nome exato anterior ao separador de proveniência, com limites de palavra:
referência 2 não autoriza referência 25, 3 ou o número isolado. Textos públicos
mantêm a checagem integral; não foi relaxada a validação de dados comerciais.

Validação: inspeção do trace, revisão estática, Ruff, sintaxe Python e diff.
Regressões acrescentadas para abreviação autorizada, identificadores diferentes
e preservação do caráter ilustrativo; não executadas conforme pedido vigente.
Sem testes, build, typecheck ou geração paga. Worker dedicado recarregado após
conferir ausência de execuções running/queued. A validação funcional continua
pendente de nova tentativa pela UI. Sem migração ou alteração do ensaio anterior.

## 16/11/2026 — rolagem acompanhando a execução

A UI acompanha automaticamente o final da execução quando chegam eventos, texto,
perguntas ou resultados, incluindo mudanças de altura após carregar imagens.
O rascunho ainda não iniciado não desloca a página automaticamente. Subir para
ler, abrir detalhes/trace ou focar um campo pausa o acompanhamento. Voltar ao final
rolando para baixo ou usar “Acompanhar atualizações” retoma. Trocar de tentativa
reinicia o comportamento. A rolagem é imediata, sem animações concorrentes durante
streaming, e não transfere o foco de teclado para os novos eventos.

Implementação somente no front, usando MutationObserver/ResizeObserver e um frame
agendado por atualização, com limpeza ao desmontar. Não há polling, endpoint novo,
mudança de orçamento ou reinício de worker. Validado por revisão, Prettier e diff;
sem testes automatizados, build, typecheck ou browser conforme orientação vigente.
Conferência de rolagem e pausa no navegador permanece com o administrador.

## 16/11/2026 — diagnóstico da rejeição editorial e números de direção visual

O ensaio `8fdec608-ab96-5723-a6f9-7f0451d49f48` já usou photo/feed, logo e foto
de ambiente, sem perguntas editoriais. A resposta completa foi recebida; a geração
da imagem não iniciou. A guarda lexical rejeitou números do título da foto
(`referência 2`, `Pexels 31777028`) e `85% opacidade` na direção privada. A legenda
também continha `hoje`, expressão temporal sem respaldo no único fato citado.

A pré-validação distingue títulos exatos dos materiais autorizados fornecidos pelo
servidor e notação de opacidade entre 0 e 100% na direção privada. Essas exceções
não autorizam números no texto público, nem preços, descontos ou datas. Mantém
restrições de temas, fontes e canais. O prompt orienta convites sem data quando
não houver evidência temporal, sem transformar essa escolha criativa em pergunta,
e exige frases completas dentro dos limites dos campos. Não houve corte/reparo
automático nem aceitação retroativa da resposta anterior.

A guarda passa a devolver causa estável: formato, referência factual, conteúdo
incompleto, texto interno exposto, tema evitado, CTA não confirmado, número ou
alegação sem confirmação. O fluxo comum persiste esse código no estado final e a
UI o explica. O wrapper booleano permanece para chamadas existentes. O ensaio
histórico mantém EDITORIAL_RESULT_UNCERTAIN; não há reescrita do trace ou ledger.
A guarda continua lexical e não prova verdade semântica nem qualidade comercial.

Validação: leitura do trace local, revisão estática, Ruff/Prettier, sintaxe e diff.
Regressões adicionadas para títulos autorizados, opacidade e ausência de autorização
para números/alegações públicas; não executadas conforme orientação vigente.
Sem suíte, build, typecheck, browser ou chamadas pagas. Worker dedicado recarregado
após conferir ausência de execuções running/queued. Nova geração pela UI e avaliação
visual permanecem com o administrador. Sem migração e sem retry automático.

## 16/11/2026 — acompanhamento contínuo e recarga do worker local

Acompanhamento administrativo passa a mostrar ícones por evento e indicador animado
somente no último evento de processamento enquanto o estado é running. Fila, espera
por resposta, interrupção e registro têm indicações distintas; animação respeita
preferência de movimento reduzido. O trace abre dentro do evento clicado, com botão
expandir/recolher, sem levar o operador ao final da página. Perguntas e revisões
ficam na sequência do histórico, e resultados/ajustes vêm depois. Checkpoint SSE
invalida imediatamente status e perguntas existentes, sem novo temporizador.

A tentativa `92145155-255f-57e9-8ed6-e175e91a670c` ainda foi executada pelo worker
antigo: trace confirma formato story, apenas logo e ausência de available_materials
e das instruções novas. O processo anterior estava ativo desde 15h11; foi encerrado
após leitura confirmar ausência de execuções running/queued. Worker dedicado foi
reiniciado com o código atual, sem disparar geração. Ensaios anteriores não foram
reescritos nem retomados automaticamente; a próxima validação exige novo ensaio.

Orientação editorial compartilhada reforça que não se pede asset ID/UUID ao cliente,
nem reconfirmação do destino já cadastrado pelo titular. O processamento conserva
as verificações reais de autorização de material; dados cadastrados não autorizam
publicação automática. Escolhas criativas opcionais não devem bloquear a peça.

Validação: inspeção do trace persistido e processo local, revisão de alterações,
Prettier, Ruff, sintaxe Python e diff. Sem testes automatizados, build, typecheck,
validação de navegador ou chamadas pagas, conforme orientação vigente. Qualidade
da próxima resposta e da UI continua pendente de validação manual pelo administrador.
Sem migração ou mudança de autorização/orçamento. O laboratório permanece exclusivo
do administrador; as orientações de criação valem para a entrada comum do produto.

## 16/11/2026 — feed institucional, acervo e perguntas essenciais

Diagnóstico da execução local `297abe95-bf8c-5c24-8727-fdb2170df894`: a mensagem
pedia explicitamente post pro feed, mas a interpretação retornou formato nulo.
O fallback de texto assumiu story. Sem produto selecionado, o contexto continha
somente o logo; a seleção de fotos dependia do catálogo. O editorial perguntou
por foto, escolha opcional de item e restrições hipotéticas de composição.

No serviço comum de mensagens (WhatsApp e laboratório), uma solicitação textual
inequívoca de post/foto/imagem para feed recupera uma abstenção do interpretador.
Negação e menção concorrente a vídeo/story/reel/carrossel não usam essa recuperação.
Texto sem formato resolvido pede esclarecimento em vez de assumir story. Formatos
positivamente classificados continuam sujeitos às validações existentes.

O snapshot visual passa a capturar uma foto de ambiente autorizada, ativa e pronta,
sem exclusão em andamento, quando não há foto anexada e existe espaço no limite.
Seleção determinística prioriza environment, room e counter; não é ranking visual
por IA. ID, versão, hash e título integram o snapshot e sua revalidação. Pedidos
institucionais conservam essa fonte mesmo sem item de catálogo. O editorial recebe
os papéis/títulos dos materiais disponíveis também nessa situação, sem URLs internas.
A geração recebe a imagem e verifica o hash. O prompt exige perguntas apenas para
lacunas factuais essenciais, aplica logo/layout do kit e delega posicionamento ao
briefing; não exige escolher produto para um convite institucional. Isso não afirma
que o modelo jamais fará uma pergunta inadequada; qualidade continua sujeita à revisão.

Leitura da base e do armazenamento confirmou os três logos existentes vinculados
aos kits, prontos/autorizados e com hash íntegro. Cada negócio possui oito fotos
ativas/prontas, duas de ambiente. Não foi necessário criar ou substituir logos.
Fotos demonstrativas continuam sendo ilustrativas, conforme cadastro.

Validação: consulta local de diagnóstico, leitura dos três arquivos de logo,
revisão de código, Ruff, sintaxe e diff. Regressões unitárias adicionadas para feed,
ambiguidade, ausência de formato e preservação das fontes sem catálogo. Sem executar
testes, build, typecheck ou geração paga por orientação do usuário. Não há migração
nem reescrita do ensaio anterior. Reiniciar o worker para carregar os serviços e
iniciar novo ensaio pela UI; validação funcional permanece com o administrador.

## 16/11/2026 — encerramento das consultas após a execução

Consultas de status/resultados param nos estados completed, failed, uncertain e
cancelled. Há uma atualização final de resultados, checkpoints, anexos, histórico
e orçamento para não perder dados confirmados na transação de encerramento.
Checkpoints param junto do status; histórico/orçamento deixam de ter temporizador.
Anexos usam uma chave compartilhada entre componentes e só são consultados
periodicamente enquanto há upload aguardando confirmação. Erros de consulta
não mantêm intervalos indefinidos; ações explícitas conservam atualização/refetch.

SSE drena o replay antes de emitir stream.finished e encerrar, incluindo a corrida
em que o estado final é confirmado entre a leitura de eventos e a de status. O
cliente fecha o leitor, não reconecta após o fim e não reabre a conexão apenas
porque o token foi renovado. Reabrir uma execução faz uma nova leitura finita.
Foco/reconexão não reativam as consultas do ensaio concluído. O temporizador de
acesso foi removido; conferência de acesso na entrada/foco e autorização em cada
requisição continuam vigentes. Consulta de trace/download e feedback continuam
acionados pelo usuário; retenção de trace continua independente do SSE.

Validação: revisão de temporizadores, callbacks e fechamento do stream; formatação,
sintaxe e diff. Adicionado teste de regressão do encerramento SSE para os quatro
estados finais, não executado. Sem suíte, build, typecheck ou geração paga, conforme
orientação vigente. Validação na aba Network do navegador permanece manual.
Sem migração e sem mudança no worker ou no processamento da peça.


## 16/11/2026 — acompanhamento explicado e limite da resposta editorial

O primeiro ensaio de feed parou antes da geração da imagem: o trace persistido
mostra resposta editorial `incomplete`, motivo `max_output_tokens`, com saída de
1.200 tokens (512 de raciocínio) e JSON interrompido. Não foi falha de geração de
imagem. O erro genérico escondia a causa.

Pedidos editoriais de peça completa passam a permitir 4.096 tokens; pedidos
legados simples conservam 1.200. A estimativa anterior à chamada usa o limite do
próprio payload. Para o pedido observado, o limite calculado de 11.091 USD micros
cabe na reserva configurada de 50.000, sem mudar teto ou configuração de custo.
Resposta truncada com uso informado é registrada como retorno recebido, porém
não aceito, e encerra a execução com `EDITORIAL_OUTPUT_LIMIT_EXCEEDED`. Não há
retry automático nem uso de JSON parcial. Reservas permanecem conservadas.

A UI explica ação, retorno e próximo passo em cada estágio, destaca a situação
atual e guarda códigos nos detalhes técnicos. Resposta registrada não significa
validada. Reserva acumulada não é apresentada como fatura confirmada. Para falha
histórica genérica, GET pode apresentar diagnóstico específico derivado do trace
não expirado; estado, efeitos e custos históricos não são reescritos.

Validação: leitura de metadados/uso do trace existente, cálculo local do limite,
revisão e formatação/sintaxe. Teste de regressão adicionado, não executado. Sem
suíte, build, typecheck ou novas chamadas pagas, mantendo a orientação do usuário.
O novo limite precisa de confirmação funcional em uma nova tentativa autorizada
pela UI; não garante sozinho qualidade editorial ou visual. Sem migração.


## 16/11/2026 — entrada comum de criação para laboratório e WhatsApp

Novas mensagens dos dois canais usam `MessageCreation` e o mesmo workflow Temporal
para interpretar intenção/catálogo/formato, pedir informações, gerar feed/story ou
encaminhar reel ao orquestrador produtivo. A UI nova remove formato/modo e aprovações
criativas exclusivas. Respostas/ajustes compartilham composição e saldo restante;
anexos podem ser substituídos antes do início, com histórico preservado.

Migrações aditivas 0130/0131 aplicadas somente à base local habitual. Origem imutável,
RLS por execução/proprietário e dependência exclusiva na API mantêm o laboratório
privado. Produto reserva atomicamente no ledger comercial, com permissões por execução
e estimativas de exposição separadas de faturas, e mantém plano/consentimento; laboratório
usa seu teto administrativo. Peças produtivas entram na revisão existente; perguntas
e resultados têm recibos locais explicitamente simulados. Sem envio externo ou
publicação. Trace mantém sete dias; arquivos e custos permanecem.

Rascunhos anteriores devem ser copiados como novo pedido. Workflows anteriores e
continuações produtivas antigas preservam o caminho legado via patches Temporal.
O teto informado na UI é único por peça: transcrição, interpretação, imagem e vídeo
consomem o mesmo saldo. A reserva de áudio é calculada internamente pela duração
e tarifa documentada, sem configuração de um orçamento adicional. Documentado em `docs/design/shared-message-creation-flow.md`.

Validação: revisão, sintaxe, lint de símbolos, formatação, migração local e carga do
worker dedicado. Testes de encaminhamento/isolamento adicionados, mas **não
executados**, seguindo a instrução do usuário. Sem build/typecheck, CI ou geração
paga; qualidade visual e equivalência funcional ainda dependem do aceite manual.
Limites semanais por formato e melhorias de motion ficam para a próxima etapa.


## 16/11/2026 — unificação de mensagens autorizada, em andamento

O usuário exige o mesmo processamento para produto e laboratório e autorizou
integrar reels à entrada produtiva junto de feed/story. Extraída a coordenação de
`ContentCandidateActivities` para `ContentCreationService`, mantendo atividades,
contratos e comportamento atual; publicação permanece no adaptador de saída.

Esta é uma preparação estrutural, não a conclusão da feature: a entrada produtiva
ainda está limitada a feed/story e o laboratório ainda possui o caminho de imagens
separado. Faltam entrada normalizada, ligação de reels, coordenador comum, persistência
privada/financeira, retomadas e UI sem decisões criativas exclusivas. Decisões de
privacidade, orçamento administrativo e não publicação continuam vigentes.

Revisão de código e formatação somente; sem testes, geração paga, migração ou
reinício de serviços. Não afirmar equivalência integral enquanto houver esses
caminhos concorrentes. Evidências e critérios em [fluxo único](design/shared-message-creation-flow.md).


## 16/11/2026 — retirada da seleção manual de fotos do laboratório

Por decisão do usuário, o ensaio não possui mais uma escolha manual de fotos do
acervo. Removidos seletor da UI, contrato/endpoint de seleção e cópia de escolhas
para continuações. O contexto retorna informações do negócio, sem listar fotos
para escolher. Anexos da mensagem continuam privados e disponíveis.

Posts/stories vinculados a um item recuperam as referências de produto/ambiente
do `selected_catalog_snapshot` produtivo, depois da confirmação do catálogo, com
revalidação de versão/hash antes dos efeitos. Sem item associado não se escolhe
um produto arbitrário: permanecem os anexos e a marca. Reels usam a seleção padrão
do `MotionContext` produtivo (até quatro fotos elegíveis, ordenadas por id), com
leitura administrativa sem row-lock de escrita; não é ranking semântico. Anexos
explícitos têm prioridade dentro do limite. Não foram adicionadas regras de
seleção visual por IA.

Registros antigos de seleção permanecem apenas para histórico/exportação; novas
execuções e continuações não os consomem. Ensaios de imagem anteriores com escolhas
fixadas podem exigir nova tentativa por mudança de contexto, em vez de alterar
silenciosamente uma execução já iniciada. Nenhuma migração ou alteração no acervo.

Validação: revisão dos caminhos de captura, catálogo, retomada e geração, formatação
e conferência do diff. Não executados testes automatizados, build, typecheck ou
gerações pagas, conforme instrução vigente. Reiniciar API e worker do laboratório
para carregar o backend atualizado. Esta decisão substitui as descrições anteriores
de seleção manual do acervo.


## 16/11/2026 — base local com três negócios demonstrativos

Limpeza da base local habitual autorizada sem backup: preservada a conta admin
com senha/MFA/sessões e substituídos dez negócios antigos por Café Aurora, Ateliê
Lia Nails e Vértice Seminovos. Há quatro contas, três organizações e um único
administrador. Cada cenário tem seis itens, uma promoção, oito fotos ilustrativas,
contexto, endereço, marca própria no kit-base existente, aceite de IA e cortesia.
Quatro perfis de referência foram indicados; não houve análise paga de feeds.

O admin tem vínculo explícito de proprietário nas três organizações e alterna no
seletor existente em **Ver meu espaço → Organização**. Catálogo/acervo/referências
ficam em **Sobre meu negócio**; marca em **Kits visuais**. Nenhuma visão detalhada
foi adicionada ao laboratório, e clientes continuam sem acesso a ele. Fixtures
`.test` não receberam senha nem e-mails: o acesso solicitado é pela conta admin.

Carga pelos serviços com RLS/auditoria/outbox, retomável por identidade de operação;
reset protegido por ambiente, base loopback e revisão de schema. Leituras de sessão,
laboratório e serviços confirmaram seleção e dados dos três cenários. Sem suíte de
testes, build, typecheck ou geração paga, conforme pedido. Worker exclusivo do
laboratório reiniciado; consumidores gerais permaneceram parados.

Limitações documentadas: um kit-base com três personalizações, acervo de fotos
(vídeo para reels ainda é anexo do pedido), referências sem aprendizagem executada,
atributos de veículos em texto livre e integrações externas não conectadas. Origem
das fotos registrada no manifesto; preços/endereços/estoque fictícios. Infraestrutura
de objetos não foi apagada indiscriminadamente. Ver [cadastros, navegação, evidências
e manutenção](demo-businesses.md).


## 16/11/2026 — respostas, ajustes e teto pela UI

Esta entrada substitui as limitações de continuidade e orçamento das entradas
anteriores. O teto obrigatório é informado na UI por ensaio. Ajustes e respostas
usam o saldo do teto original, sem renová-lo. O teto global é opcional: zero em
`creation_lab_budget_usd_micros` significa ausência desse limite adicional, e não
execução desabilitada. A habilitação técnica independente é
`creation_lab_execution_enabled`, falsa por padrão. A identidade administrativa
exclusiva, consentimentos, reservas antes de efeitos e o limite por ensaio continuam
obrigatórios. Não altera planos, saldos ou quotas comerciais.

- Perguntas de intenção/editorial suspendem a criação e aparecem na UI; aprovar
  um checkpoint com perguntas é recusado. Responder prepara uma continuação no
  mesmo histórico, conservando pedido original, anexos e seleção do acervo.
- “Preparar ajuste” existe na revisão e na peça concluída. Cada tentativa tem
  identidade própria, referência à anterior e ao ensaio raiz; não reaproveita a
  identidade de uma chamada paga. Há uma única continuação por tentativa, no
  máximo dez tentativas e 4 mil caracteres para o pedido composto. Uma chamada
  não resolvida impede continuação. O operador revisa e inicia a nova tentativa
  pela UI; enviar feedback isolado continua sem autorizar geração.
- Peças de tentativas do mesmo ensaio podem ser comparadas na UI. Downloads e
  feedback usam a tentativa proprietária. Cada tentativa conserva seu trace,
  custos e pacote exportável; só o trace expira sete dias depois do seu término.
- Catálogo deixa de ser obrigatório para imagens. Sem correspondência, um pedido
  de criação identificado pode usar fatos vigentes e marca confirmada, com regras
  factuais/CTA compartilhadas. Não cria um item fictício nem transforma texto do
  modelo em fato. O laboratório apresenta essa base para confirmação; informações
  essenciais pendentes viram perguntas. No produto, o briefing institucional é
  recapturado antes de efeitos e respeita a validade dos fatos.
- A jornada produtiva WhatsApp passa a vincular respostas a uma pergunta citada e
  `Pedir ajustes: ...` com observação à entrega anterior. O material recebido
  continua sendo a identidade durável do workflow; ligação, autorização e auditoria
  são persistidas. Pedido composto e proveniência são compartilhados pelas etapas
  de briefing, editorial e geração visual. Uma mensagem nova sem referência não
  é presumida como resposta. O comando sem observação registra a decisão existente,
  sem inventar um ajuste. A entrega de candidatas continua simulada: isto não
  conclui a integração externa do WhatsApp nem a publicação real.

Migrações aditivas 0128 e 0129 aplicadas somente ao banco local de desenvolvimento.
O runtime `app.entrypoints.creation_lab` usa Temporal e o relay existente filtrado
para eventos do laboratório, em fila exclusiva. `make creation-lab` inicia esse
serviço persistente; os pedidos são feitos pela UI. Configuração local preparada
com credenciais existentes e imagem do renderizador já instalada. Worker exclusivo
iniciado após leitura confirmar zero execuções/etapas aprovadas pendentes; nenhum
consumidor antigo foi reiniciado por esta alteração. Flags produtivas não são
habilitadas pelo adaptador administrativo.

Revisão de código e formatação Ruff/Prettier realizadas. **Não executados testes,
CI, typecheck, build, QA em browser ou geração paga**, conforme pedido do titular.
A validação ponta a ponta será feita por ele pela UI. Não há alegação de qualidade
estética validada. Limites semanais por formato e melhorias dos motions permanecem
na etapa posterior combinada.

## 16/11/2026 — integração da execução privada do laboratório

Implementada a ligação da UI às etapas produtivas: início idempotente, fila via
outbox/Temporal, confirmação de catálogo, checkpoints, cancelamento, peças privadas,
comparação/feedback e pacote de execução. Migrações aditivas 0125–0127 aplicadas
somente ao banco local de desenvolvimento. Esta entrada substitui o estado de
integração pendente das entradas anteriores, sem declarar validação operacional.

Decisão confirmada nesta continuação: para posts/stories, o modelo sugere o produto
ou serviço a partir da mensagem e o administrador confirma antes da geração.
O fluxo reutiliza candidatos/snapshot de catálogo, Jev, provedor editorial, regras
factuais/CTA, skills, prompt de peça completa e provedor visual do produto. Não
seleciona automaticamente um item por coincidência textual. Ambiguidade/dúvidas
interrompem a tentativa com trace disponível; revisão do pedido inicia outro ensaio.
No acompanhado há revisão editorial adicional; no automático ela avança após as
validações. A confirmação do catálogo continua obrigatória nos dois modos.

Reels reutilizam MotionOrchestrator e as etapas de preparação, planejamento,
implementação, storyboard, render, crítica e correção. Adaptadores mudam admissão,
fontes privadas, financiamento e persistência; preservam o bloqueio de alterações
visuais pendentes. Não personificam o proprietário nem
escrevem peças/quota do cliente. Checkpoints obrigatórios do produto permanecem
obrigatórios, inclusive no modo automático. Entrada: um vídeo MP4 e até quatro
imagens complementares PNG/JPEG somadas à seleção do acervo. Imagens privadas são
normalizadas pelo preparador compartilhado, com proveniência de upload; nomes de
arquivos não se tornam fatos comerciais. Áudio separado/múltiplos vídeos não são
inferidos como direção de edição e geram impedimento explícito.

Trace guarda entradas/saídas disponíveis e deltas reais dos adapters Responses de
motion/editorial. SSE reconecta por cursor; expiração normal de token permite
renovação sem repetir geração. Jev e Images apresentam espera/resposta terminal,
sem digitação simulada. Parciais não autorizam uso do resultado. Frames de storyboard
ficam no trace cifrado, evitando objetos de diagnóstico órfãos no armazenamento.
O trace é apagado sete dias após término; peças, anexos, textos/legendas, feedback,
auditoria e compromissos de custo permanecem. ZIP inclui o disponível no cursor,
com expiração explícita, sem credenciais; limites de tamanho recusam em vez de
truncar silenciosamente. Consulta/download revalidam acesso e integridade.

Claims, tokens de execução e identidade da etapa impedem repetir efeitos pagos e
impedem uma falha atrasada de finalizar uma etapa mais nova. Cancelar impede novas
etapas; chamadas já submetidas podem terminar/custar e mantêm reserva quando o
resultado é incerto. Compromissos administrativos são separados da franquia do
cliente; estimativa não é fatura confirmada. Teto global padrão zero, sem reset
semanal implícito. Tarifas/reserva editoriais novas também começam em zero.

Validação realizada: leitura/revisão do código, formatação Ruff/Prettier e aplicação
das migrações locais. Por orientação do titular, **não** foram executados testes,
CI, typecheck, build, QA em browser ou geração paga. Não há evidência de sucesso
ponta a ponta nem de melhoria estética. Ativação depende de configuração explícita
de fornecedores, orçamento/tarifas, armazenamento/renderizador e worker/relay
atualizados; consumidores anteriormente pausados não foram reiniciados. Limites
semanais por formato e melhorias de qualidade dos motions continuam para a etapa
seguinte, conforme decisão do titular.

## 16/11/2026 — execução administrativa ainda em integração

Infraestrutura adicionada para compromisso de orçamento, efeitos privados,
trace cifrado e versões/feedback (migrações 0123/0124). Retenção confirmada:
apagar somente o trace sete dias após término; anexos, peças, auditoria e custos
permanecem. Há workflow Temporal de limpeza; consumidores locais seguem pausados.
Teto administrativo padrão zero, sem autorização implícita de geração paga.

Etapas produtivas de motion estão sendo preparadas para reutilização com leitura
e persistência privadas. Corrigida e formatada a extração dos leitores de materiais.
Ainda faltam admissão administrativa ligada à geração, retomada das aprovações e
jornada completa de imagens/vídeos pela UI. O adaptador de motion recusa execução
até essa ligação existir. Exportação atual é de rascunho, não da execução completa.
O laboratório ainda não valida o meio inteiro do fluxo produtivo. Sem testes,
build ou geração paga nesta continuação, conforme orientação do titular.

## 16/11/2026 — organização da UI e seleção privada do acervo

Laboratório reorganizado com seletor de negócios em cards, busca com campo visível,
cabeçalho compacto após seleção, histórico lateral e editor de pedido. CSS local
reutiliza cores/componentes existentes e prevê layout móvel, foco por teclado e
estados vazios/erro. Novo rascunho e reutilização explícita de pedido geram outra
identidade de operação; a reutilização não copia anexos nem seleção de fotos.

Seleção de até quatro fotos confirmadas do acervo agora é persistida somente no
laboratório, com versão/hash/título cifrados, autorização exclusiva/RLS, identidade
idempotente e evento SSE transacional. Migração aditiva 0122 aplicada ao banco local.
Não modifica o acervo. Material selecionado deve ser revalidado antes de geração.
ZIP captura mensagem, eventos, uploads e seleção em uma mesma leitura SQL; inclui
referências do acervo, não seus arquivos. Recusa exportação acima de 10 mil eventos
em vez de truncar silenciosamente. Sem testes/build/typecheck/QA visual nesta etapa,
conforme orientação do titular. Revisão do código e formatação apenas.

Permanecem pendentes execução produtiva, aprovações, orçamento administrativo
efetivo, trace do modelo e retenção/limpeza de sete dias. Redesign não habilita
geração nem comprova qualidade de motion.

## 16/11/2026 — contexto do negócio no laboratório

- Consulta do kit confirmado, fatos vigentes no fuso do negócio, consentimento de
  IA e fotos ativas/autorizadas do acervo. Reutiliza as projeções do produto.
- Migração 0121 adiciona somente políticas SELECT com escopo transacional derivado
  do ensaio persistido e seu ator administrativo. Sem troca de identidade, bypass
  de owner ou permissão para modificar o cliente. Aplicada apenas ao banco local.
- UI exibe a consulta atual e diferencia consulta de autorização para gerar.
- Revisão de código e formatação; sem testes/build conforme orientação do titular.
  Planejamento/geração, orçamento efetivo, aprovações e trace terminal continuam
  pendentes. Não é entrega completa do laboratório.

## 16/11/2026 — anexos privados e pacote do rascunho administrativo

- Upload limitado e inspecionado com identidade idempotente, direitos confirmados,
  metadados cifrados e evento persistido antes do PUT. Anexos separados do acervo
  comercial, sob RLS vinculada à execução e autorização exclusiva do titular.
- Estados reais de envio no SSE; resultado incerto não autoriza repetir upload.
  Download privado sem URL assinada, com conferência de bytes/hash e nova autorização
  após IO. ZIP em memória com manifesto, cursor, mensagem e anexos disponíveis.
- Migração 0120 aplicada ao banco local de desenvolvimento; nenhum dado comercial
  removido. Armazenamento local iniciado; workers e demais consumidores seguem pausados.
- Web recebe upload, confirmação de direitos, listagem/estados e download autenticado.
  Texto diferencia área do laboratório e modos acompanhado/automático.
- Documentado planejamento também para vídeos; limites semanais por formato adiados
  pelo titular. Não foram inventados valores nem regras comerciais.
- Sem execução/correção de testes, build ou chamadas pagas, conforme orientação vigente.
  Apenas formatação e revisão do código. Geração produtiva e retenção do trace ainda
  não implementadas; exportação atual é de rascunho, não de execução concluída.

## 16/11/2026 — laboratório administrativo: acesso e seleção implementados

**Continuação vigente, ainda incompleta:** rascunhos privados cifrados,
histórico e eventos SSE autenticados implementados; migração aditiva 0119
aplicada ao banco local de desenvolvimento, sem remover dados comerciais.
Salvar rascunho não gera nem reserva saldo. A pedido do titular, não corrigir
nem executar testes nesta etapa. O CI anterior foi interrompido por coluna
`policy_id` ausente no banco de teste antigo; validações abaixo são da fatia
anterior de acesso/seleção, não da árvore atual. Restam geração por formato,
anexos, orçamento efetivo, trace do modelo, retenção/download e UI completa.

Requisitos confirmados: todos os formatos já desenvolvidos, modos automático e
acompanhado, ensaios separados, orçamento administrativo sem franquia do cliente,
SSE com deltas quando disponíveis, trace por sete dias e download. Apenas o perfil
admin do titular pode escolher negócios; clientes e outros admins não acessam.
Testes podem ocorrer sem plano comercial ativo, preservando aceite de IA/material;
anexos novos ficam privados no laboratório. Primeiro entregar a jornada, depois
gerar uma peça e melhorar motion a partir do resultado.

Implementados no backend a autorização por identidade configurada e staff ativo,
busca auditada/paginada e endpoints de descoberta. Front tem entrada exclusiva,
rota administrativa e seleção real de negócios; geração ainda não disponível.
Conta conferida e promovida a staff mediante autorização explícita, com auditoria;
configuração individual somente no ambiente local. MFA existente preservado.

Validação: sete testes unitários/HTTP e uma integração PostgreSQL passaram;
módulos novos com 100% linhas/branches, lint e mypy aprovados. Web: tipos e
528 testes/100% nas quatro métricas. QA Chromium em 390/1440 px e build passaram para a fatia anterior; CI backend não concluído.
Docker iniciado pelo titular; dez consumidores antigos pausados com autorização,
PostgreSQL/Temporal disponíveis. Nenhuma migração de dev, geração paga ou publicação.

Pendentes: persistência, execução produtiva por formato, orçamento separado,
anexos, SSE/trace, retenção/exportação e jornada completa. Não é entrega final.
[Especificação, decisões e evidências](design/admin-production-rehearsal-2026-11-16.md).

## 2026-11-13 — registrar reprovação da peça final e novo pedido de estudo

**Estado vigente após o feedback do titular — 13/11/2026: entrega REPROVADA.**
O titular rejeitou o MP4 final desta rodada e apontou repetição visual, perda de
frases e de encenação com café/xícara, e distância das 41 referências. O objetivo
de qualidade não foi alcançado. O parecer automático `adequate` e os avanços
pontuais descritos abaixo não demonstram melhoria artística aceita. A conclusão
técnica do fluxo permanece válida, separada da reprovação visual.

Após interromper a rodada, o titular solicitou os 336 quadros (exportados com
manifesto e ZIP em `.local/evals/motion-quality-20261113/`) e depois pediu estudo
próximo de uma referência, admitindo cópia como exercício. Esse pedido permite
trabalho local; não renova orçamento pago. Uma reconstrução manual deve ser
identificada como estudo e não como prova de melhoria do gerador. A avaliação do
texto externo sobre motion por código confirmou que essa arquitetura já existe
no produto; trocar renderer, por si só, não tem ganho visual demonstrado.

Atualização documental: sem código de produção, render ou chamada paga novos;
`git diff --check` é a validação desta atualização. O CI registrado abaixo é da
implementação anterior. Permanecem a reconstrução comparativa e a demonstração
de qualidade no processo do produto; não há nova peça aprovada.

**Registro da entrega anterior ao feedback (histórico):**

## 2026-11-13 — melhorar processo de motion e entregar peça nativa revisada

**Motion — entrega local de 13/11/2026.**
Peça revisada completa gerada pelo produto e concluída no fluxo nativo, com
Temporal, checkpoints, render e crítica persistidos. MP4 H.264/AAC, 11,2 s,
720×1280 a 30 fps; decodificação integral independente aprovada. Entrega privada:
`.local/evals/motion-quality-20261113/cafe-pausa-final.mp4`, comparação em
`comparacao.html` e avaliação/custos em `RELATORIO-FINAL.md` no mesmo diretório.
Hash da entrega: `834fefbcabe842b4e254666ccebb8ee1ee76dc1a7df8b74d69f7b2524e2b9992`.

Avaliação visual amostrada do assistente: ganho na presença do preparo, imagem
participando das letras em 3,57–3,70 s e transformação de Pausa em Café Pausa
entre 8,44–9,44 s. CTA maior e estado final mais longo que na primeira candidata
desta rodada. Limites: uma tomada, composição sóbria, integração tipográfica
breve; sem afirmar equivalência geral às 41 referências. Sem escuta perceptiva
do assistente; **aceite visual/sonoro do titular pendente**. Parecer nativo
`adequate` não substitui esse aceite: a primeira candidata também foi considerada
adequada pelo modelo e recebeu revisão de direção pela observação do assistente.

Implementados repertório executável v5, encenação consumida na construção e
inspeção, inventário de materiais reais, amostragem por risco, correção delimitada
e retorno ao plano por crítica nativa ou observação explícita do operador,
vinculada ao MP4/quadros. A mensagem simples é mantida, sem baseline obrigatório
de cliente ou meta de cenas. Plano e código finais foram gerados pelo modelo,
sem edição manual da composição. A revisão ocorreu no serviço do produto;
a rodada demonstra melhoria supervisionada, não garantia autônoma de acabamento.

Continuações explícitas preservam planos/MP4 recebidos e histórico de falhas,
sem replay pago. Orçamento menor do pedido é conservado perante o padrão do
worker; recuperação de admissão só ocorre após recusa sem efeitos. Auditoria,
outbox, RLS, idempotência e execução por Temporal mantidos. Executor local
qualificado com áudio v2/fingerprints; sem migração de dev, publicação, commit,
habilitação global ou alteração em spotlight-api. Cinco serviços restritos parados.

**Validação vigente:** `make ci` passou com 6.351 testes Python e 100%
linhas/branches (22.728 statements, 6.602 branches), lint, tipos, 391 testes de
avaliação e 189 testes Node. Manifesto do código conferido; nenhum gate desse
comando pendente. Seis chamadas pagas: **US$ 1,286597 estimados**, US$ 7,50 em
reservas internas, teto autorizado US$ 12,50; materiais novos pagos US$ 0.
Nenhum efeito pago sem estimativa; fatura não reconciliada.

Pendências: aceite do titular, escuta da mistura e calibração da crítica automática,
que foi permissiva na primeira candidata. Motion global permanece desabilitado.
Decisões, validações e histórico no [registro da execução](design/motion-execucao-melhoria-2026-11-13.md).

**Histórico documental anterior à implementação desta sessão:**

**Leitura das instruções de motion — 13/11/2026.**
A auditoria documental identificou gates históricos, versões, custos e estados
operacionais descritos como “atuais” em registros antigos. Para a próxima rodada,
consultar `docs/design/motion-orientacao-vigente-2026-11-13.md` e o roteiro de 13/11.
Relatos abaixo permanecem históricos no escopo de cada entrega; não renovam
orçamento, não repetem migração e não substituem instruções atuais do titular.
Correção somente documental; capacidades propostas ainda não implementadas.

**Roteiro técnico até uma nova peça completa — 13/11/2026.**
Análise convertida em sete etapas com entregáveis e critérios de avanço:
baseline, mecanismos executados, planejamento/material, ciclo de revisão,
validação/orçamento, geração completa e avaliação do resultado. Roteiro em
`docs/design/motion-roteiro-melhoria-peca-completa-2026-11-13.md`.
Estado: proposto, ainda não implementado. Esta alteração é documental;
nenhuma nova chamada paga, migração, render ou mudança de produção. A próxima
execução deve entregar MP4 pelo processo melhorado, distinguindo prova técnica,
melhora visual e aceite do titular. Orçamento novo exige autorização explícita.

## 2026-11-12 — analisar referências completas e registrar reprovação visual

**Prévia reprovada visualmente; 41 referências analisadas — 12/11/2026.**
Titular considera a peça abaixo do mínimo em cenas/conteúdo/transições/impacto;
áudio é avanço pontual, sem aprovação global da mistura. Não é falta de exemplos
nem escolha obrigatória de um estilo. Analisados 16 links e 26 Shorts do canal
PropagandaIA (um em comum): 41 vídeos, 542,586 s, 2.166 amostras em toda a duração,
87 amostras adicionais de quatro passagens e notas individuais/galeria privada.
Sem escuta perceptiva ou auditoria de ferramentas dos autores. Diagnóstico:
conteúdo/material, encenação e inspeção executada são insuficientes na rodada;
fidelidade ao plano e cobertura declarada não garantiram elaboração visual.
Capacidade de imagem disponível no produto estava desabilitada; vídeo gerado/3D
não podem ser presumidos. Parte importante das referências é motion por código.
Mudança proposta: material/direção factíveis, construção por partes, revisão da
peça completa e aceite calibrado; sem impor 100 quadros ou quantidade de cenas.
Nenhum código de produção, chamada paga, render novo, migração ou serviço
iniciado nesta análise. Estudo e 41 fichas:
`docs/evals/analise-41-referencias-motion-2026-11-12.md`.
Relatos anteriores de avanço técnico não representam aceite visual do titular.

## 2026-11-12 — entregar prévia audiovisual completa autorizada

**Prévia audiovisual completa entregue — 12/11/2026.** Titular autorizou gerar
a peça. MP4 local de 11,2 s, 720 × 1280 a 30 fps, H.264/AAC, 336 quadros,
voz + servir conforme plano, sem outra chamada paga. Código exato conferido no
checkpoint/owner/RLS e materiais restaurados pelo serviço existente; execução
Temporal de tentativa única com renderer isolado, sem alterar código de produção.
Quadros decodificados mostram xícara → U de PAUSA, campo móvel e convite; avaliação
de fluidez/integração tipográfica/escuta ainda cabe à reprodução da peça.
Prévia supervisionada privada, sem fabricar aprovação artística, publicação ou
conclusão nativa: checkpoint nativo render autoriza storyboard e produção posterior
exige revisão paga; pedido nativo permanece no checkpoint, sem alterar decisões.
Workflow da prévia COMPLETED, MP4/35 evidências privados em render-preview-v1.
Saída validada/decodificada, -15,3 LUFS e pico amostral -3,6 dBFS; métricas não
substituem escuta. Global disabled/execução false, cinco serviços exited, nenhum
banco migrado; custo pago acumulado estimado continua US$ 0,774901. CI global
mantém os gates anteriores. Resultado e limites:
`docs/evals/previa-motion-completa-2026-11-12.md`.
Registros anteriores de ausência de render descrevem o estado antes desta autorização.

## 2026-11-12 — implementar plano aprovado e parar antes do render

**Código do plano aprovado gerado e revisado — 12/11/2026.** Titular autorizou
avançar para implementação com parada antes do render. Aprovação exata persistida;
uma chamada de código pelo fluxo real, composição recebida e awaiting_render.
Metadados idênticos ao plano, um vídeo contínuo e áudio original + servir previsto.
Sintaxe/bundle sem execução passaram; fórmulas da trajetória em arco evitam a
janela do vídeo em 10.001 amostras por passagem. Sem prévia/escuta ou certificação
artística. Guarda privada inicial confundiu ordem de chaves JSON; falhou antes
de claim/contagem/reserva/submissão. Corrigida e criada continuação interna
explícita, auditada/idempotente, somente sem efeito de código/upload iniciado;
aprovação e falha preservadas. Sem retry pago, endpoint ou migração novos.
1.657 testes motion (dois skipped), casos PostgreSQL de checkpoints e 40 unitários
do orquestrador passaram; checkpoints 100% linhas/branches. Ruff/formato/Mypy e
diff --check aprovados; CI global ainda pendente nos gates anteriores.
Código US$ 0,332548 estimados, reserva US$ 1,25 uncertain mantida; três chamadas
da sequência somam US$ 0,774901 estimados, sem fatura conciliada. Workflow
COMPLETED, pedido running/token liberado, checkpoint de render sem decisão.
Nenhum render/quadro/asset de IA, migração ou serviço iniciado; global disabled,
cinco serviços restritos exited. Escopo, revisão, custos e pendências:
`docs/evals/implementacao-motion-plano-aprovado-2026-11-12.md`.
Registros de awaiting_plan/código não autorizado abaixo são históricos.

## 2026-11-12 — corrigir ação filmada e revisar plano substituto autorizado

Após autorização de uma
chamada substituta até US$ 1,25, encerrada a rodada anterior pelo checkpoint com
feedback e histórico preservados. Correções: piso v2 exige desenvolvimento visual
no pedido simples; entrada separa escuta por fase; guard permite ação dentro do
vídeo-fonte com layout em hold, sem liberar outro vídeo/grafismo parado. Entrada
final v9 (v8 superada antes de envio), ASR novo e fluxo real até awaiting_plan.
Novo plano transforma xícara no U de PAUSA e apoio em campo de leitura; propõe
servir em 1.900–3.680 ms ligado ao vídeo parado e omite contato sem ação observada.
Validadores e compilação de soundtrack em memória passaram; raw e plano iguais.
Pontos anteriores tratados na proposta escrita; metamorfose, proteção da fonte,
leitura e som/mistura ainda exigem execução/prévia/escuta. Sem aprovação artística
ou decisão de implementar. Estimativa desta chamada US$ 0,228198, reserva US$ 1,25
uncertain mantida; duas chamadas somam US$ 0,442353 estimados, sem fatura.
1.657 testes motion (dois skipped), 24 integrações e 100 dirigidos passaram;
qualidade/catálogo com 100% de linhas/branches, lint/formato/Mypy aprovados.
CI global continua pendente. Nenhuma nova migração, código, asset de IA, render
ou serviço iniciado; global disabled e cinco serviços restritos exited. Resultado:
`docs/evals/plano-audiovisual-corrigido-2026-11-12.md`.
Os estados anteriores de entrada v8/espera de orçamento/ausência de plano são históricos.

## 2026-11-12 — corrigir piso visual e separar avaliação sonora por fase

Pedido posterior
mandou encontrar o problema e ajustar. Identificadas lacunas verificáveis:
desenvolvimento visual aparecia em orientações condicionais, mas não como critério
próprio do piso; escuta humana e pendência da mistura não eram sintetizadas por
fase na entrada. Perfil novo motion-production-quality-v2 exige oitavo critério
visual_development no pedido simples e explicita a escolha composicional;
planning_input agrupa disponibilidade/relato humano/hash/revisão futura de som,
sem exigir efeitos ou apagar limitações. Snapshots v1 preservados na recaptura;
plano/checkpoint original intactos, payload anterior reproduzido byte a byte.
Pacote v8 montado com ASR local novo e conferido, sem nova geração paga/admissão/
render. 1.652 testes motion (dois skipped), 23 integrações e 26 dirigidos passaram;
100% linhas/branches em motion_quality, lint/formato e Mypy 334 + oito scripts
aprovados. CI global segue pendente. A correção da entrada não demonstra melhora
artística; novo plano precisa ser gerado/revisado. Chamada anterior consumida;
nova proposta de uma chamada até US$ 1,25 ainda não autorizada. Detalhes:
`docs/design/motion-correcao-planejamento-2026-11-12.md`.
Estados de sete critérios e preparação v7 abaixo descrevem o histórico.

## 2026-11-12 — plano real gerado, revisão antes do código

Titular autorizou
explicitamente somente a migração 0118 e uma chamada de plano até US$ 1,25.
Backup privado verificado; dev 0117 → 0118, sem tabela nova ou dados removidos.
Admissão/owner/RLS → Temporal/ASR novo → contagem/reserva → plano → checkpoint
real awaiting_plan. Payload exato v7, 15 quadros da fonte/zero de peça anterior;
nenhum código, asset de IA, render ou aprovação automática. Workflow completado;
pedido running com execution_token liberado, aguardando decisão. Retorno/entrada/
raw e custo preservados. Estimativa US$ 0,214155 (39.898 tokens entrada/11.441 saída),
sem fatura; reserva US$ 1,25 uncertain mantida no ledger. Direção propõe três
momentos tipográficos com vídeo contínuo e omite ambos os efeitos. Validadores
passaram; revisão do assistente recomenda desenvolver composição além de títulos/
barras/reposicionamento e melhorar motivo da omissão de servir café; omissão de
contato tem base na fonte. Não é reprovação de vídeo ainda não renderizado nem
exigência de usar som. Plano original/checkpoint não foram alterados ou aprovados.
Configuração paga só no processo já encerrado; global disabled, cinco serviços
restritos exited. CI integral permanece pendente. Resultado, revisão e limites:
`docs/evals/plano-audiovisual-motion-2026-11-12.md`.
Os estados anteriores de espera de autorização/ausência de plano são históricos.

## 2026-11-12 — execução de plano solicitada, aguardando autorização específica de migração

- Titular autorizou
  somente gerar/revisar plano, até US$ 1,25 da proposta nova; código/render seguem
  sem autorização. Corrigida formatação dos 13 arquivos com AST idêntico, sem
  alterar lógica. Lint, formato de 905 arquivos e Mypy (334 módulos app + oito
  scripts) passaram; 1.646 testes motion (dois skipped) e 23 integrações de motion/
  checkpoints passaram. CI integral continua pendente: cobertura Node abaixo de
  100%; backend ampliado interrompido após 108 aprovados/sete falhas de geocodificação,
  incluindo policy_id ausente no _test. Sem corrigir schema implicitamente.
  Execução privada preparada com admissão/RLS, ledger/Temporal e limite de uma
  chamada, payload v7 exato, sem aprovação automática ou renderer. Dev confirmado
  0117: aplicar 0118 para persistir checkpoint depende da autorização específica
  solicitada, conforme restrição original contra migração implícita. Credenciais
  presentes/Temporal saudável; backup compatível preparado, ainda não executado.
  Sem migração, admissão ou chamada paga nesta rodada; plano ainda não existe.
  Registro: `docs/evals/plano-motion-solicitado-2026-11-12.md`.
  Os estados anteriores de 13 arquivos pendentes de formato foram superados.

## 2026-11-12 — ASR novo, escuta vinculada e orçamento revisado

- Configurado somente ASR local no ambiente ignorado, com modelo já existente,
  hash fixado e demais settings preservadas. Exportador executa o mesmo serviço/
  adapter real, claim/recibo exclusivos por operação; sem admissão ou ASR antigo.
- Contrato/análise PCM local no loader: duração, RMS/pico e atividade sem inferir
  escuta. Retomada compara evidências; corte sonoro respeita duração decodificada.
- Evidência audio exige arquivo/hash/bytes no builder. Respostas reais do titular
  sobre fonte e ambos os candidatos entraram no pacote v7, sem transformar
  adequação isolada em aprovação de eventos/mistura ou revisão da transcrição.
- Entrada v7/manifesto/ASR verificados: 15 quadros da fonte, zero de peça anterior,
  30 palavras e uma de confiança baixa. Relatórios privados atualizados com
  histórico preservado. Proposta US$ 2,50 para plano/código, não autorizada.
- 1.646 testes motion/exportadores (dois skipped), quatro integrações e 128
  dirigidos passaram (grupos sobrepostos); 100% de linhas/branches em análise e
  catálogo. Ruff lint/Mypy 334 aprovados. CI integral bloqueado por 13 arquivos
  de formatação preexistente; nenhuma exclusão de produção.
- Sem migração, admissão, gasto, assets de IA, render ou serviço iniciado. Dev
  0117/runtime disabled, cinco serviços exited. Detalhes/limites/gates em
  `docs/design/motion-asr-avaliacao-sonora-orcamento-2026-11-12.md`.

## 2026-11-12 — piso de qualidade sem peça anterior no contexto de criação

- Incorporada correção do titular: peças dos ensaios apoiam avaliação do produto;
  não são exemplo obrigatório ou dependência para gerar peça nova de cliente.
- Perfil automático/versionado no novo percurso acompanhado exige cobertura dos
  critérios de qualidade no plano, sem fixar cenas/objetos/layout ou número de
  elementos. Histórico indevidamente anexado à geração nova é rejeitado; versões
  de revisão/comparação explícita permanecem disponíveis.
- Removidos da nova preparação as sugestões herdadas de chegada do objeto e
  retorno da gravação, base/composição anterior, quadros de comparação e PNG
  recuperado de render. Bibliotecas, fonte, kit, repertório e checkpoints mantidos.
- Exportador recusa injeção de ASR arquivado no modo novo. Falta de fala preparada
  ou pendência essencial interrompe o planejamento antes de reserva/chamada.
- Pacote real v5 montado por leitura RLS: 15 quadros da fonte, zero da base,
  dois sons disponíveis sem escuta e nenhum plano/código/render novo. Estado de
  inspeção com lacuna `MOTION_QUALITY_SPEECH_REQUIRED`; não está liberado para envio.
- 1.605 testes motion/exportadores (dois skipped), 67 dirigidos e quatro integrações
  passaram; grupos sobrepostos. Novo módulo com 100% de linhas/branches; Ruff e
  Mypy 333 aprovados. CI/cobertura integral pendentes por formatação preexistente
  em 14 arquivos. Sem exclusão de produção, migração, banco/tabela/serviço novo.
- Decisão, limites e pendências em
  `docs/design/motion-piso-qualidade-independente-2026-11-12.md`.

## 2026-11-12 — preparação audiovisual, piso funcional e catálogo sonoro

- Inspecionados HEAD `096b95e`, working tree limpo, documentação, artefatos e
  repositórios/skill/extratos de origem. Preservados mudanças e pacotes históricos.
- Modo proposto deriva direção no planejamento a partir da mensagem/contexto,
  com schema separado de código. Fidelidade integral/hash após aprovação e
  checkpoints duráveis existentes preservados; capacidade por próxima etapa.
- Piso v2 vincula funções e evidência da base real, permite novas representações
  e rejeita cobertura/alvos/evidência ausentes, sem medir qualidade por contagem.
- Catálogo público local com dois previews MP3 CC0 reais, origem/licença/hash e
  metadados medidos. Plano justifica seleção/omissão e vincula som à ação;
  original protegido no mixer e retomadas. Escuta/duplicação/inteligibilidade pendentes.
- Repertório v4 retira oito prints somente da próxima seleção; mantém três
  exemplos e histórico. Recuperação RLS de até quatro fotos elegíveis no modo
  proposto; nenhuma foto disponível no negócio desta preparação.
- Exportador aceita ausência de direção fornecida. Novo comando de preparação
  captura contexto e monta pacote real privado v4, com manifesto verificado:
  15 quadros da fonte, 20 da base registrada, um preview, dois sons disponíveis,
  zero prints externos. Sem nova admissão, modelo, asset de IA ou render de peça.
- Validação: 1.584 testes motion/exportadores (dois skipped), 47 dirigidos finais,
  55 integrações aprovadas; uma falha de conexão Temporal passou no endereço da
  instância CI já ativa. Grupos sobrepostos. Dois módulos novos com 100% de linhas
  e branches; Ruff/Mypy aprovados, CI/cobertura integral pendentes por formatação
  preexistente em 14 arquivos. Sem exclusão de produção para elevar cobertura.
- Sem migração/banco novo/dev alterado, tabela/dependência/serviço novo ou gasto.
  `_test` existente 0118 com logins restritos; dev 0117/runtime disabled;
  cinco contêineres indicados permanecem parados. Sem versão/aprovação fictícia
  da prévia favorável. Entrada/orçamento/configuração aguardam revisão antes da
  primeira chamada paga; plano e código ainda não existem nesta rodada.
- Escopo, evidências, fontes e pendências em
  `docs/design/motion-planejamento-audiovisual-revisavel-2026-11-12.md`.

## 2026-11-12 — decisão sobre prints e uso das fontes de motion

- Registrado feedback após o titular examinar os oito prints: seleção genérica,
  sem ganho de qualidade demonstrado. Cinco foram enviados na última geração;
  três adicionais estavam somente no rascunho não enviado.
- Próxima rodada deve retirar esses prints da seleção, preservando pacotes
  históricos, quadros da fonte/base, materiais, skills, exemplos e bibliotecas.
- Documentados critérios de pertinência/evidência/adaptação/verificação e a
  necessidade de evoluir o montador sem relaxar associação ou hashes.
- Esclarecido uso de snapshots/adaptações locais das skills e consulta parcial
  às fontes; processos completos dos agentes externos não são executados.
- Atualizados PROJECT, SDD, BL04 e o relatório
  `docs/evals/ensaio-acompanhado-motion-2026-11-12.md`. Somente documentação;
  runtime, seleção efetiva, assets, serviços e banco não alterados. Sem gasto/render.

## 2026-11-12 — inspeção real da preparação e correções da entrevista

- Captura de contexto/mídia e payload pelos builders reais, sem admissão ou envio:
  44 imagens (15 fonte, 20 base, oito referências, um material), hashes verificados.
- Titular rejeitou exigir termos técnicos do cliente e congelar a peça anterior;
  definiu piso de qualidade e seleção de efeitos de biblioteca pública licenciada.
  Rascunho preservado como evidência, marcado superado; entrada revista separada.
- Probes reais confirmam direção exigida pelos checkpoints e imutabilidade da
  direção fornecida. Registrados 18 `preserve` herdados e restrição sonora conflitante.
- Inventário das fontes registra ElevenLabs no estudo Maestros e síntese nos
  exemplos claude-video. Mixer existente não obtém nem seleciona esses materiais.
  Dois candidatos CC0 pesquisados, sem download, escuta ou vínculo de runtime.
- Relatório: `docs/evals/ensaio-acompanhado-motion-2026-11-12.md`. Sem alteração de
  produção, banco, serviços ou dependências; cinco contêineres continuam `exited`.
  Nenhuma chamada paga, asset gerado ou render. Qualidade e CI global não revalidados.

## 2026-11-12 — preparação verificável e checkpoints antes de código/render

- Implementadas fases 1–3 posteriores à auditoria: mensagem preservada, origem e
  escopo de requisitos/observações/exemplos/hipóteses; cenas precisam de fundamento.
- Evidências vinculadas a bytes efetivos no builder. Amostras extras da fonte
  respeitam limite/duração; repertório v3 opcional inclui luz/camadas de material
  já estudado. v1/v2, skills, áudio, kit, acervo e base histórica preservados.
- Pausas opt-in após plano e código, com payload/retorno real inspecionáveis por
  API privada. Decisão por hash, idempotência, outbox/Temporal, erro terminal ou
  quarentena. Retomada não repete plano/ASR; antes da segunda aprovação há zero
  render. Aprovar render libera só storyboard; MP4 conserva aprovação própria.
- Migração 0118 aditiva, sem tabela nova. Aplicada exclusivamente no existente
  `meu_braco_direito_platform_test` após autorização explícita. Divergência antiga
  da 0075 reconciliada na tabela vazia de opções de perfil, sem apagar dados ou
  alterar dev. Cinco serviços confirmados `exited`; nenhum iniciado.
- 65 testes dirigidos passaram, cobertura de linhas/branches 100% nos quatro
  módulos novos (307 statements/96 branches); 1.533 testes motion/exportadores
  passaram, dois skipped; seis integrações de regressão passaram. Ruff lint
  global e Mypy 330 módulos aprovados. `make ci` para na formatação preexistente
  de 17 arquivos; CI/cobertura globais não certificados. Nenhum módulo excluído.
- Sem chamada paga, geração de imagem ou render de peça. Qualidade visual/sonora
  continua não validada. Contrato/API/limites em
  `docs/design/motion-preparacao-e-revisao-fases-1-3-2026-11-12.md`.
- Titular questionou cobertura versus qualidade e sugeriu OpenCode/Web/ChatUI.
  Pesquisa oficial e proposta de uso com os serviços reais documentadas em
  `docs/design/opencode-e-inspecao-do-produto-2026-11-12.md`; sem instalação ou
  nova execução. Trace observado não equivale a acesso ao raciocínio interno.

## 2026-11-12 — rastreamento técnico completo da rodada recuperada

- Detalhada origem do brief e entrada direta por API via ASGI: entendimento de
  mensagem natural/WhatsApp não participou da prova, sem alegar remoção de recursos.
- Rastreado API/snapshot/outbox/Temporal → inputs/ASR → duas chamadas de modelo →
  storyboard com falha → MP4 de avaliação separado. Crítica/correção não executadas.
- Extraídas respostas literais dos recibos e confrontadas com plano/composição
  normalizados; conferidos hashes de ambas as entradas originais. Documentada
  reinserção da direção fornecida pelo servidor, não gerada pelo modelo.
- Somente documentação/evidência local, sem runtime, rede, banco, serviço, render
  ou gasto novo. Validação por leitura dos recibos e diff; sem novo CI/aceite visual.

## 2026-11-12 — primeira conferência do fluxo real de geração

- Priorizada auditoria por etapa a pedido do titular, antes do experimento visual.
  Reconstruída offline a entrada histórica pelo builder do produto: igualdade
  semântica, assets/anexos verificados e hash original compatível com recibo.
- Registrados pedido, saída da preparação, recursos presentes, não selecionados
  e limites de percepção; nenhuma alegação de novo inventário do acervo.
- Identificada ausência de pausa humana entre plano e implementação; habilitar
  retomada durável é pendência, sem mudança de runtime nesta entrega.
- Relatório: `docs/evals/auditoria-fluxo-motion-2026-11-12.md`. Sem chamada paga,
  asset, render, banco ou serviço; verificação local do builder e diff, sem CI.

## 2026-11-12 — alcance do feedback e proposta de estudo por trechos

- Registrada a crítica do titular à transformação de exemplos em regras.
  Conferidos skill, brief, direção e controles: opções gerais permanecem, mas
  decisões fornecidas são fixadas na rodada; fidelidade não comprova qualidade.
- Proposto estudo de ações completas em cerca de 4–5 s e comparação de uma
  janela dentro da peça inteira. Imagem/som concebidos juntos; A/B isolado é
  instrumento diagnóstico, sem impor intensidade ou duração ao produto.
- Atualizada a revisão de acabamento e a documentação vigente. Nenhum código,
  artefato anterior, staging, serviço ou banco alterado; sem geração/gasto/render.
  Validação documental por diff; estudo temporal/escuta, aplicação e pendências
  técnicas anteriores permanecem abertos.

## 2026-11-11 — feedback positivo e auditoria de acabamento da peça recuperada

- Registrado feedback favorável à prévia MP4 e distância ainda percebida da
  referência; arquivo/hash preservados como referência de continuidade, sem
  promover a peça falha no banco ou declarar qualidade final aprovada.
- Auditados payload/código/quadros: 18 elementos, preparo de 2,560 s antes da
  xícara, apoio com degradê muito sutil, zero eventos sonoros adicionais e seleção
  Maestros centrada em trajetória. Mixer existe; direção/seleção sonora ainda
  dependem de material e escolha explícitos. Sem alegação de escuta realizada.
- Documentadas prioridades delimitadas, ciclo de revisão por rodada e lacuna do
  seletor que confunde incremento localizado com fechamento global. Propostas
  ainda não implementadas; nenhum asset, render, provider, banco ou serviço usado.
- Relatório: `docs/evals/revisao-acabamento-cinematografico-motion-2026-11-11.md`.
  Validação documental/artefatos e diff; nenhuma nova alegação de CI/qualidade.

## 2026-11-11 — R5: MP4 de avaliação da prévia autorizada

- Renderizado o mesmo código recebido, por executor/Temporal existentes, após
  autorização do titular sobre a prévia. Sem novas chamadas ao modelo/assets,
  edição de composição, alteração do pedido falho ou aprovação fictícia no banco.
- MP4 720 × 1280, 30 fps, 11,2 s, faixa original; FFprobe e decodificação completa
  passaram. Player local e recibos em `.local/evals/motion-recovery-run-20261111/`.
- Nenhum gasto adicional de modelo; cinco serviços parados. Falha de persistência,
  estabilidade de recaptura, CI integral e aceite visual permanecem pendentes.
- Relatório: `docs/evals/execucao-recuperacao-motion-2026-11-11.md`.

## 2026-11-11 — R5: colisão de uploads corrigida; recuperação bloqueada

- Dois modelos concluíram com base histórica/material original no payload real.
  Estimativa US$ 0,568106, reservas US$ 2,50; nenhum novo asset ou MP4 do cliente.
- Corrigido identificador de quadros globais v3, com teste de persistência. Adicionada
  recaptura explícita, isolada em outbox/Temporal, sem provider e com comparação de
  hashes; migração 0117 permite seus dois eventos. Sem tabela nova/apagamento.
- Recaptura parou por diferença de pixels; pedido continua falho. Diagnóstico
  separado guardou 20 PNGs, 19 iguais ao recibo original. Sem aprovação automática.
- 113 testes de motion, 95 de controle/outbox, um teste PostgreSQL da migração
  passaram; Mypy 326 módulos. CI integral/qualidade visual permanecem pendentes.
- Detalhes e prévia: `docs/evals/execucao-recuperacao-motion-2026-11-11.md`.

## 2026-11-11 — R5: nova autorização e execução controlada

- Autorizada nova rodada da proposta R5, teto US$ 6,25, reutilizando xícara original,
  sem imagem nova ou música; storyboard antes do MP4. Sem orçamento anterior.
- Admissão pelo montador real e executor sintético conferidos; 77 testes dirigidos
  passaram. CI integral/100% permanece pendente, sem declaração de merge aprovado.
- Execução e evidências em `docs/evals/execucao-recuperacao-motion-2026-11-11.md`.

## 2026-11-11 — recuperação R1–R5: base no contexto e seleção comparativa

- Implementados vínculo histórico opcional e matriz de preservação/substituição,
  com escopo de negócio, hashes e reutilização explícita de imagem existente.
  Base separada da candidata anterior da correção; nenhuma tabela nova.
- Direção Café Pausa revista com 18 elementos contabilizados. Política temporal
  v3 cobre passagens completas; galeria inclui quadros da base. Crítica exige
  comparação fundamentada e seleção bloqueia resultado inferior/equivalente/incerto.
- Script de R5 preparou payload pelo montador real com 20 quadros da base,
  seis da fonte, cinco referências e xícara original. Zero chamada paga/render;
  reserva nova proposta US$ 6,25 não autorizada, sem reaproveitar US$ 6,75 antigos.
- 1.114 testes passaram, dois skipped; 19 testes novos sintéticos. Ruff nos arquivos
  alterados e Mypy (325 módulos) passaram. CI completa parou em formatação
  preexistente; cobertura 100%/integração não comprovadas. Qualidade visual pendente.
- Mantidas capacidades das etapas 1–6, alterações no índice e cinco serviços
  parados. Relatório: `docs/evals/recuperacao-motion-r1-r5-2026-11-11.md`.

## 2026-11-11 — plano de recuperação e evolução de peças

- Criado `docs/design/plano-recuperacao-e-evolucao-motion-2026-11-11.md`, com
  R1–R5, dependências, entregas, verificações, aceites e critérios de interrupção.
  Reaproveita diagnóstico/artefatos e mantém as capacidades das etapas 1–6.
- Distingue base histórica, referências criativas e candidata da correção;
  inclui uso verificável de skills/acervo/kits/motion-sources, materiais antes
  do código e referência efetivamente enviada pelo montador real.
- Define recuperação do piso versus evolução, avaliação estática versus temporal
  e proteção técnica versus qualidade. R1–R4 sem gerar peça; execução R5 somente
  com autorização/orçamento novos e aprovação do storyboard antes do MP4.
- Apenas documentação: fontes locais e links conferidos, `git diff --check`;
  sem código de produção, teste de banco, CI, serviço, chamada paga ou render.
  Implementação dos passos e comprovação visual permanecem pendentes.

## 2026-11-11 — recuperação preserva os aprendizados implementados

- Registrada exigência do titular: conservar capacidades das etapas 1–6 e do
  aprendizado do YouTube; referências antigas servem como piso de resultado,
  sem rollback de arquitetura ou desativação silenciosa de melhorias.
- Esclarecido que a rubrica já existia; falta aplicá-la como condição efetiva
  de conclusão/seleção, com evidência comparativa, capacidades ativas no fluxo
  real e aceite visual. Regressão ou evidência ausente não promove nova referência.
- Atualização documental, verificada com `git diff --check`; nenhuma proteção
  nova implementada, chamada paga, geração, render ou alteração de serviços/banco.

## 2026-11-11 — motion: causa da regressão contra as duas bases indicadas

- Identificadas as peças “Anterior / Nova — quatro melhorias” da comparação de
  11/11 como referências de qualidade confirmadas pelo titular. Galeria local
  compara MP4s existentes com os 18 quadros atuais, sem produzir outra peça.
- Rastreada retirada de sete elementos até a direção da etapa 1; composição
  anterior ausente dos payloads reais apesar de anexada ao export. Validadores
  confirmam que a direção reduzida é obrigatória; proteção da etapa 6 não compara
  com a base histórica. Documentada a diferença entre integridade e preservação
  das funções visuais, corrigindo a afirmação ampla de “base preservada”.
- Corrigidas hipóteses: preenchimento já ausente na base fotográfica aceita;
  espera pelo objeto era 2,56 s e agora é 2,52 s; áudio original igual nas três.
  Piora confirmada na continuidade e composição, sem atribuir causalidade isolada
  ao modelo ou renderer. Detalhes: `docs/evals/diagnostico-regressao-motion-2026-11-11.md`.
- Verificação local de schemas, validadores, hashes/links, JavaScript e diff.
  Sem CI integral, código de produção, banco, serviços, chamada paga ou render.
  Correções de produto pendentes; etapa 7 reprovada visualmente, sem avançar.

## 2026-11-11 — motion, etapa 7: reprovação visual e diagnóstico

- Registrado retorno do titular: sequência de vídeo/texto/cartela/xícara sem
  relação visual compreensível. Plano prevê cerca de 2,52 s entre saída da
  gravação e entrada do objeto; descrições de coordenação não garantiram execução
  expressiva. Problema de concepção precede ajustes de sombra e acabamento.
- Etapa 7 permanece aberta; não avançar ao MP4. Reformulação do plano não cabe
  na correção delimitada existente. Sem chamada paga, render, alteração de código,
  serviço ou decisão terminal pela API. Verificação documental: git diff --check.
  Diagnóstico: `docs/evals/comparacao-qualidade-motion-etapa7-2026-11-11.md`.

## 2026-11-11 — motion, etapa 7: execução até o storyboard

- Titular autorizou reserva nova máxima de US$ 6,75, uma imagem e até uma correção
  delimitada com crítica, mantendo decisão sobre storyboard antes do MP4.
- Executor por digest passou em amostra sintética; admissão no ambiente existente
  confirmou fonte/kit/voz, perfil e contratos. Pedido admitido por API e enviado
  pelo outbox ao Temporal com fila exclusiva, sem reutilizar reservas anteriores.
- Plano, uma imagem e implementação concluídos; galeria real com 18 quadros.
  Entradas executadas reproduzidas por hash, ASR novo igual à proposta. Reserva
  US$ 3,00; estimativa US$ 0,372465, sem confirmação de fatura.
- Storyboard aguardando decisão, sem MP4 novo, crítica paga ou correção; worker
  dedicado encerrado. Sombra difusa e quadro só de fundo no retorno são ressalvas.
  Etapa 7 e qualidade visual pendentes. Sem migração, teste destrutivo, novo
  serviço ou reinício dos serviços interrompidos. CI integral não executado.
  Evidências: `docs/evals/comparacao-qualidade-motion-etapa7-2026-11-11.md`.

## 2026-11-11 — motion, etapa 7: preparação da comparação

- Novo comando de preparação reaproveita montador/exportador do produto, verifica
  fonte/voz/kit/base e registra payload disponível, schemas e dependências futuras.
- Direção proposta com xícara conceitual fotográfica; áudio original por escolha
  do titular. Reserva nova até US$ 6,75 proposta, não autorizada; rubrica não avaliada.
- Imagem do executor reconstruída sem rede com dependências locais, sem deploy
  ou qualificação em runtime. Sem banco, chamadas pagas, assets gerados ou peça.
- 24 testes dirigidos, Ruff e Mypy passaram; CI integral pendente. Etapa 7 aberta
  para execução autorizada e aceite humano; não existe etapa 8 definida. Detalhes:
  `docs/design/motion-etapa-7-preparacao-comparacao-2026-11-11.md`.

## 2026-11-11 — motion, etapa 6: correção delimitada

- Montador captura contrato de correção por evidência/cena/elementos/intervalo,
  com margens explícitas. Plano/direção/áudio/metadados permanecem imutáveis.
- Runner registra todos os hashes de raster; comparação exata fora da janela
  verifica ambiente e vizinhanças. Resultado usa efeito de revisão local com
  reserva zero; falha conserva artefatos anteriores e bloqueia seleção/crítica.
- Fixture sintética, montador/payload e orquestrador verificados localmente.
  Passaram 253 testes Python dirigidos, 73 Node, Ruff e Mypy em nove módulos.
  CI integral e cobertura de 100% não verificados nesta rodada.
  Comparação anterior a H.264, sem garantia integral sobre MP4 final ou qualidade.
  Imagem do executor, CI e comparação real pendentes; etapa 7 aguarda OK.
  Detalhes: `docs/design/motion-etapa-6-correcao-delimitada-2026-11-11.md`.

## 2026-11-11 — motion, etapa 5: som e voz protegida

- Seleção explícita de materiais existentes, com confirmação de direitos e de
  não duplicação, vinculada ao pedido e ao render; original separado e imutável.
- Mixer existente com fades, ducking exclusivo da música e medição da saída;
  sinais sintéticos, testes dirigidos, Ruff e Mypy validam o caminho local.
- Sem escuta, A/B, material real, nova peça ou CI integral. Imagem do executor
  precisa ser reconstruída e fixada; etapa 6 aguarda OK. Limites e evidências em
  `docs/design/motion-etapa-5-som-e-voz-2026-11-11.md`.

## 2026-11-11 — motion, etapa 4: espaço e coreografia

- Skill v13 fornece exemplo opcional para coordenar gravação, fundo, objeto,
  sombra e texto por preparação, revelação, repouso e retorno, sem novo runtime.
- DOM sintético e movement-v3 verificam seeks repetidos/reversos, apoio relativo,
  retorno e preservação do nó de vídeo; fixture de página não exige xícara.
- Entrada montada offline pelo produto; sem chamada paga, asset gerado ou render.
  14 testes Node, 133 Python, Ruff e Mypy do loader passaram; CI não executado.
  Qualidade visual e etapa 5 aguardam avaliação/OK do titular. Detalhes:
  `docs/design/motion-etapa-4-espaco-coreografia-2026-11-11.md`.

## 2026-11-11 — motion, etapa 3: materiais antes do código

- Contrato v4 resolve ilustrações após plano validado e envia previews, hashes,
  dimensões e transparência antes da implementação. Contratos antigos preservados.
- Falha de material impede implementação; plano inviável pode pedir revisão sem
  código ou repetição automática. Exportador reproduz a montagem offline.
- Recuperação do storyboard v2 passa a reconstruir janelas e IDs capturados.
- Verificações locais sem gastos ou render; qualidade visual, reúso da xícara e
  retomada parcial continuam pendentes. Etapa 4 aguarda OK. Detalhes:
  `docs/design/motion-etapa-3-assets-antes-do-codigo-2026-11-11.md`.

## 2026-11-11 — motion, etapa 2: revisão representativa

- Política v2 distribui janelas entre passagens e ação, declara omissões e recusa
  pass temporal quando faltam passagens/cenas. Limite de 20 quadros e v1 preservados.
- Storyboard amplia a galeria com sequências estáticas e associa aprovação à
  composição, direção, materiais e bibliotecas; continua após o código.
- Reproduzida offline a seleção da peça anterior: duas passagens e entrada da
  xícara, 46 dos 49 eventos omitidos. Não houve extração nem crítica nova.
- Testes dirigidos, Ruff e Mypy aprovados; sem CI integral ou validação criativa.
  Sem gasto, banco, geração ou render. Etapa 3 aguarda OK do titular. Detalhes:
  `docs/design/motion-etapa-2-revisao-representativa-2026-11-11.md`.

## 2026-11-11 — etapa 1: direção verificável e repertório aplicado

- Direção e brief revisados para Café Pausa, matriz com instantes e regiões da
  fonte identificadas manualmente; preservados voz, gravação e kit da base.
- Skill v12 e repertório opcional `business-reel-v2` com fichas e imagens
  rastreáveis; versões anteriores preservadas. Montador real exportou entrada
  offline em `.local/exports/motion-qualidade-etapa1-final-20261111/`: fonte, kit,
  áudio e transcrição iguais à base, seis quadros da fonte e cinco referências.
  O pacote preliminar foi superado após correção de seu README, que informava
  quantidade de imagens incorreta e uma aprovação anterior.
- Restaurados por autorização do titular os contratos removidos no commit posterior
  `4adb596`: plano de construção, direção, repertório, tempos de fala e validação
  de proveniência. A seleção v2 foi acrescentada ao contrato.
- Verificações dirigidas: 96 Python, 62 skill/contexto e 7 Node (grupos com
  sobreposição); Ruff e Mypy em quatro módulos aprovados. CI integral não executado. Verificação dos cinco
  contêineres bloqueada por socket; estado atual não confirmado.
- Nenhum gasto, asset gerado ou render. A qualidade visual aguarda peça e aceite
  humano; etapas 2–7 permanecem pendentes e a próxima requer OK do titular.
  Detalhes: `docs/design/motion-etapa-1-direcao-verificavel-2026-11-11.md`.

## 2026-11-11 — contrato da próxima evolução de qualidade de motion

- Consolidado plano em sete etapas, da direção/repertório ao aceite comparativo,
  com entregas, dependências, evidências e limites de autorização.
- Separados aceite técnico, aprovação de prévias e ganho criativo; comparação
  preserva base e declara diferenças, cobertura, custos e intervenções manuais.
- Registradas dependências reais: asset antes do código, áudio original protegido,
  cobertura de transições e isolamento verificável de correções em código monolítico.
- Tracking, OCR, stock, 3D e EDL definidos como evoluções condicionais.
- Validação documental e diff-check; sem produção, CI, banco, gasto ou render.
  Todas as etapas pendentes. Contrato:
  `docs/design/contrato-evolucao-qualidade-motion-2026-11-11.md`.

**Reanálise de qualidade após feedback do titular — 11/11/2026.** A comparação
executou corretamente, mas a moldura foi considerada estranha e a xícara sem a
expressividade esperada. Seis frentes detalhadas: direção por sentido da fala,
integração da gravação, fundo, presença do objeto, som e revisão por cena.
Auditoria confirmou direção excessivamente prescritiva em moldura, código antes
dos pixels da imagem, storyboard desligado na rodada e seleção de três eventos
de fala concentrados no mesmo momento (46 de 49 eventos omitidos). A referência
Maestros foi reexaminada com transcrição e quatro sequências adicionais; não foi
incorporada automaticamente à entrada da peça. Prioridade proposta: direção e
repertório aplicáveis, cobertura da revisão, construção com asset visto, som e
refinamento delimitado; percepção/3D somente conforme necessidade. Nenhuma nova
implementação, geração, gasto, migração ou CI nesta análise. Plano e evidências:
`docs/design/motion-qualidade-direcao-e-gaps-2026-11-11.md`.


**Comparação concluída após reposição de créditos — 11/11/2026.** Novo pedido
pelo fluxo API/Temporal gerou plano e código completos, uma xícara conceitual
fotográfica, MP4 de 11,2 s (720×1280/30 fps) e crítica adequada. Mesma fonte/voz/kit
e 12 imagens, sem refações. Moldura, alternância e mudança dos planos de fundo
observadas; transições próximas de 4 s e 8,8 s ainda merecem refinamento. Crítica
limitada a amostras, sem escuta; nenhum aceite humano ou publicação.
Estimativa desta tentativa US$ 0,737973; reservas US$ 2,75 no teto US$ 3.
Pedido/reservas anteriores preservados separadamente. Worker exclusivo encerrado;
cinco serviços seguem parados. MP4 e comparação em
`.local/evals/motion-staged-retry-20261111/`. Relatório:
`docs/evals/comparacao-construcao-em-etapas-2026-11-11.md`.


**Prova real v3: plano completo; implementação bloqueada por créditos da API.**
Nova rodada de US$ 3 executada pela API/Temporal no banco de desenvolvimento
existente. Planejamento validado e preservado (3 cenas, 36 beats); segunda chamada
recusada pelo provedor com `insufficient_quota/credit_balance_exhausted`.
Não foi outra saída truncada. Nenhuma imagem, crítica ou nova peça produzida;
conclusão da implementação e acabamento continuam pendentes. Estimativa conhecida
US$ 0,22592, reservas US$ 1,50 mantidas; rejeição sem usage/custo conhecido.
Sem repetição ou reutilização de orçamento. Worker exclusivo encerrado; cinco
serviços seguem parados. Entrada exata da implementação exportada e verificada
por hash, sem chamadas adicionais. Evidências e próximo desbloqueio:
`docs/evals/comparacao-construcao-em-etapas-2026-11-11.md`.


## 2026-11-11 — construção de motion em duas etapas

- Novas capturas com direção fornecida usam v3: plano e implementação separados,
  preservados em efeitos cifrados com identidades/reservas próprias. Sem retry.
- Plano validado antes da implementação; montagem restaura áudio, direção e
  metadados autoritativos. Recapturas v1/v2 e correções existentes preservadas.
- Serialização mantém ordem do schema; ledger vincula também o hash dos bytes.
- Exportador distingue planejamento/implementação e aceita plano completo validado;
  mesma entrada Café Pausa preparada offline, com 12 imagens idênticas à anterior.
- Banco dev já estava em 0116; nenhuma alteração nele. Defasagem pertence ao banco
  de testes. Banco temporário criado antes da orientação posterior foi removido;
  nenhum novo será criado nesta tarefa. Testes não foram apontados para dev.
- 23 testes de integração passaram; execução mais ampla parou por Temporal local
  indisponível. Sem CI integral, chamada paga, imagem gerada ou novo MP4.
- 473 testes dirigidos aprovados, cobertura de linhas/ramos integral nos seis
  módulos medidos; Mypy em 15 módulos, Ruff e diff-check aprovados.
- Escopo, validação e pendências: `docs/design/motion-construcao-em-etapas-2026-11-11.md`.

## 2026-11-11 — análise do vídeo Maestros WuzMxEKJHkQ

- Referência baixada com áudio português/legendas; leitura integral da transcrição
  automática, inspeção de 114 quadros distribuídos e seis detalhes em resolução integral.
- Relatório por etapa/ferramenta distingue evidência visual, afirmação do autor e
  recomendação; compara executor, ASR, áudio, percepção e revisão do produto.
- Proposta de construção recuperável no Temporal existente, reaproveitamento de
  helpers e qualificação da moldura/fundo/objeto/fala; sem nova feature implementada.
- Fontes técnicas primárias consultadas; caminhos, metadados e hashes verificados.
  Sem alteração executável, CI, chamada paga, asset novo ou MP4 de comparação.
- Relatório: `docs/evals/analise-video-maestros-WuzMxEKJHkQ-2026-11-11.md`.

## 2026-11-11 — diagnóstico das interrupções de geração

**Análise das interrupções concluída, sem chamada paga adicional.** Retornos
reproduzidos offline no parser: corte em scene_init vem marcado pela API; limites
locais de bytes, orçamento e falta de anexos não explicam a falha registrada.
Identificados saída indivisível, ordenação alfabética do schema colocando código
após plano e reasoning=high fixo. A causa raiz do limite reportado continua sem
comprovação: uso abaixo do teto e dos limites públicos do modelo. Compactação de
20,87% não era prova de conclusão. Próximos passos documentados, não implementados.
Relatório: `docs/evals/diagnostico-interrupcao-motion-2026-11-11.md`.


## Atualização — 11/11/2026

**Tentativa com contrato compacto concluída sem MP4.** O provedor voltou a retornar
MOTION_AI_OUTPUT_LIMIT, com JSON cortado em scene_init, após 562,74 s. Contrato v2
foi efetivamente enviado, mas a compactação não resolveu o bloqueio. Contagem:
35.340 tokens de entrada, 27.924 de saída (18.425 de reasoning); teto solicitado
e retornado 54.000. A causa do limite permanece indeterminada. Três tentativas
encerradas: estimativa acumulada US$ 0,998378, reservas US$ 2,80 mantidas. Nenhuma
imagem, crítica ou nova peça gerada. Sem novas tentativas autorizadas. Worker
exclusivo encerrado e cinco serviços seguem parados. Próxima geração exige uma
solução verificada para a saída incompleta; não repetir apenas ajustes de prompt.
Evidências: `docs/evals/comparacao-quatro-melhorias-2026-11-10.md`.

## 2026-11-10 — contrato de construção compacto v2

**Contrato compacto v2 implementado; nova comparação preparada, sem execução.**
Representação dos beats reduzida em 20,87% no plano completo da resposta anterior,
com igualdade exata dos 63 movimentos após expansão. Contratos antigos preservados;
mesmas validações e formato completo na persistência/crítica/render. 234 testes
dirigidos aprovados; cobertura integral dos dois módulos medidos, Ruff/Mypy OK.
Nenhuma nova chamada paga ou peça gerada. Entrevista de autorização pendente para
uma tentativa adicional: reservas acumuladas máximas US$ 3,95 no teto US$ 4.
A causa da interrupção anterior permanece indeterminada; redução não garante
sucesso. Detalhes: `docs/design/motion-contrato-compacto-2026-11-10.md`.


## 2026-11-10 — recuperação da comparação encerrada sem MP4

**Comparação das quatro melhorias bloqueada na geração; sem novo MP4.** Duas
composições tentadas, incluindo a recuperação explicitamente autorizada dentro
do teto acumulado US$ 4. Ambas retornaram MOTION_AI_OUTPUT_LIMIT e JSON cortado
em scene_init. Recuperação: 364,07 s, 35.075 tokens de entrada e 19.856 de saída
(8.804 de reasoning), apesar de max_output_tokens=64.000 solicitado e retornado.
Não atribuir causa definitiva ao modelo nem confundir com falha de renderização.
Estimativa acumulada US$ 0,630788; reservas US$ 2,15 mantidas. Nenhuma imagem,
crítica ou MP4 produzido; não há terceira tentativa autorizada. ASR local funcionou
nas duas operações e registrou 30 palavras com custo zero. Qualidade visual ainda
não qualificada. Cinco serviços continuam parados; worker exclusivo encerrado.
Antes de outro gasto, investigar a saída interrompida e reduzir a repetição entre
plano e código sem perder as quatro melhorias. Detalhes e evidências:
`docs/evals/comparacao-quatro-melhorias-2026-11-10.md`.


## 2026-11-10 — preparação da comparação visual e ASR real

**Comparação das quatro melhorias executada; sem novo MP4.** Autorização exclusiva
US$ 4; uma composição tentada, sem imagem ou crítica acionadas. O provedor retornou
MOTION_AI_OUTPUT_LIMIT e JSON cortado após 512,66 s de workflow. Estimativa US$
0,34454; reserva US$ 1,40 preservada. Solicitados 64.000 tokens, reportados 25.722
de saída (15.020 de reasoning); a divergência impede atribuir causa definitiva.
ASR local funcionou: 30 palavras, efeito durável com custo zero. Corrigidos bundle
sem vocabulário e incompatibilidade PyAV reutilizando PCM limitado. 43 testes,
cobertura integral do worker, Ruff/Mypy aprovados. Executor sintético passou.
Recuperação autorizada e iniciada com instrução de código compacto; reservas
acumuladas máximas US$ 3,40 dentro do teto US$ 4;
qualidade das quatro melhorias continua por qualificar. Cinco serviços mantidos
parados. Detalhes: `docs/evals/comparacao-quatro-melhorias-2026-11-10.md`.


## 2026-11-10 — etapa visual 4: ASR local e motion ligado à fala

- Backend local opcional faster-whisper, inspirado no Clipador Viral fornecido.
  Tempos/confiança por palavra, modelo local verificado por hash, subprocesso
  offline com limites, claim/resultados privados e reutilização no storyboard.
  Sem nova API paga, tabela ou runner; pacotes opcionais no uv.lock/Dockerfile.
- Speech_timing revisado, speech_result automático não revisado, vínculo por
  speech_cue_id, validação de fonte/onsets/focos e eventos de crítica priorizados.
  Skill v11 preserva as três etapas anteriores; snapshots antigos não ganham ASR.
- 346 testes Python dirigidos e 11 Node passaram; cobertura integral nos sete
  módulos medidos, Ruff/Mypy e uv.lock offline conferidos.
  Configuração ainda desabilitada; sem instalar modelos, inferência real, chamadas
  pagas, render ou Docker. Comparação depende do OK; vídeos longos/cortes futuros.
- Escopo, origem, ativação e validação: `docs/design/motion-fala-alinhada-2026-11-10.md`.

## 2026-11-10 — etapa visual 3: objeto realista em camadas

- Skill v10 com seleção/proveniência de recorte, material e luz coerentes, helper
  makeCutoutObject para objeto/sombra e critérios de crítica. V1–v9 preservadas.
  Mantidos fundo, moldura, runtime, schema e fluxo de imagens existentes.
- Direção e especificação Café Pausa preparadas para uma imagem conceitual
  reutilizada; removido preenchimento incompatível com cerâmica numa imagem única.
  Asset ainda não gerado; captura exige capacidade/orçamento configurados.
- 131 testes Python e 11 Node passaram; cobertura integral no loader medido,
  Ruff/Mypy aprovados. Sem CI global, chamadas pagas, asset novo, MP4 ou Docker.
  Qualificação visual pendente; etapa 4 aguarda OK.
- Detalhes: `docs/design/motion-objeto-realista-2026-11-10.md`.

## 2026-11-10 — etapa visual 2: fundo narrativo

- Skill v9 com fundo em planos do kit, contraste intermediário, repouso e
  integração com vídeo/moldura. Helper executável makeNarrativeBackdrop usa
  movement-v3 existente; sem novo runtime/schema/serviço. V8 preservada por hash.
- Nova direção Café Pausa acrescenta três fundos, preserva os 16 elementos
  anteriores e coordena as passagens. Pacote offline completo montado/verificado.
- 97 testes Python e 9 Node passaram; cobertura integral no loader medido,
  Ruff/Mypy aprovados. Sem CI global, chamadas pagas, novo MP4 ou acionamento
  do Docker. Etapa 3 aguarda OK; prova visual do resultado continua pendente.
- Detalhes: `docs/design/motion-fundo-narrativo-2026-11-10.md`.

## 2026-11-10 — etapa visual 1: tratamento da gravação; Docker local

- Skill v8 com tratamento de moldura/enquadramento e helper executável transmitido
  ao modelo; runtime v3 preserva border-radius CSS quando não há radius na track.
  Estados explícitos, máscaras e runtime histórico v1/v2 preservados.
- 99 testes Python e 30 Node passaram; cobertura integral nos três serviços
  medidos, Ruff/Mypy aprovados. Direção/brief de Café Pausa e pacote offline
  preparados. Sem geração/render pago ou novo MP4; etapa 2 depende de OK.
- Por pedido paralelo, diagnosticados cinco serviços em reinício contínuo e
  dependências paradas. Titular autorizou pará-los e mantê-los parados; nenhum
  volume/contêiner foi removido, outros projetos não foram alterados.
- Documentação: `docs/design/motion-tratamento-gravacao-2026-11-10.md` e
  `docs/evals/diagnostico-docker-2026-11-10.md`.

## 2026-11-10 — confiabilidade da geração/captura e comparação concluída

- Contrato versionado de saída compacta para direção fornecida; restauração da
  direção integral pelo serviço, sem permitir sobrescrita pelo modelo. Capturas
  antigas continuam reproduzíveis; exportador usa o mesmo montador.
- Uso, estimativa e request ID preservados quando a resposta completa é inválida,
  mantendo evidência privada e holds conservadores, sem retry implícito.
- Limpeza de subprocesso interrompe e drena pipes antes de aguardar encerramento;
  regressão real com saída maior que o buffer.
- Prova local concluiu MP4 em 99,35 s após pausa autorizada de cinco serviços em
  reinício contínuo, todos restaurados ao final. Executor, limites e sandbox
  preservados; 336 quadros, 11,2 s, áudio original conferido por sinal.
- Comparação local identifica origem v6 e reparo anterior de dois intervalos do
  plano, sem alterar HTML/JS. Sem geração/critica paga nesta etapa, sem comprovar
  o fundo/moldura/objeto da direção v7 ou sucesso automático de pedido anterior.
- 441 testes dirigidos passaram; cobertura 100% de linhas/ramos nos quatro
  módulos medidos, Ruff e Mypy aprovados. Sem CI global/SQL. Exportação final
  verificada; saída de exemplo 23,21% menor em bytes, direção reconstruída intacta.
- Plano/evidências: `docs/design/motion-confiabilidade-geracao-captura-2026-11-10.md`.

## 2026-11-10 — alternância de gravação e motion; recorte e crítica

- Não concluído novo MP4: captura local integral atingiu limite de 600 s; captura
  em trechos falhou `MOTION_RENDER_BROWSER_TIMEOUT`. Encerrado processo diagnóstico
  pendente, sem contêineres remanescentes. Três quadros parciais organizados em
  `previas-parciais.html`; não são comparação de movimento nem validação final.
  Sem chamadas pagas adicionais. Investigar captura/cancelamento junto ao gate
  de saída completa antes de outra rodada.

- Recuperação v7 incompleta (`MOTION_AI_OUTPUT_LIMIT`), zero render/crítica no
  fluxo. Total estimado US$ 0,572968; reservas retidas US$ 2,15, workers encerrados.
  Preparada comparação local a partir da primeira saída completa v6, reunindo
  dois intervalos do plano sem alterar HTML/JS. Não é sucesso automático ou prova
  da direção posterior de fundo ativo/objeto realista. Gate de geração permanece.
- Primeira geração completa foi rejeitada por dois beats sobrepostos no mesmo
  elemento, antes de render/crítica. Uso estimado local US$ 0,308018; ledger da
  resposta inválida sem estimativa, reserva US$ 1,40 preservada. Titular autorizou
  recuperação com cena completa/v7 dentro do mesmo teto US$ 3; reservas totais
  máximas US$ 2,90. Sem alteração da guarda, imagem paga ou tentativa automática.
- Feedback durante a execução: fundo vivo e vídeo com variação de escala/moldura,
  além de deslocamento. Skill v7 para próximas capturas; v6 da rodada preservada.
  66 testes de contexto/skills/exportação e dois Node passaram. V7 ainda sem prova
  visual paga; não atribuir sua orientação à chamada anteriormente despachada.
- Skill v6, executor v2 e criativo v6/v7 permitem motion em tela inteira com
  retorno da gravação no tempo absoluto. Duração/ordem/áudio preservados;
  sem transcrição inventada, percentual fixo ou cortes de vídeo longo.
- Runtime movement-v2 não cria clip-path em tracks sem clip explícito; v1 intacta,
  renderer/export selecionam bytes por hash. Repertório v1 validado também na v2.
- Crítica v3 liga checks criativos a issues explicitamente e inclui seus quadros
  reais. Mantém guardas, mínimos temporais e suporte à v2. Sem retry automático.
- 393 testes Python dirigidos, cobertura integral em cinco módulos; 47 de
  contexto/skills após dois casos adicionais. 25 Node, Mypy dos dez módulos e
  Ruff aprovados. Dois quadros sintéticos no Chromium confirmam correção do
  recorte sem remover máscaras intencionais. Sem CI global ou SQL.
- Rodada própria autorizada até US$ 3, uma geração/render/crítica, sem imagens
  pagas. Pedido despachado; resultado em `docs/evals/plano-motion-alternancia-2026-11-10.md`.
- Avaliada a evolução para objetos realistas em camadas: 2.5D aproveita assets
  transparentes existentes; geometria 3D requer estudo separado. Sem assets novos.
- Sequência de fechamento documentada: jornada/ajuste do Reel, fala alinhada,
  story em vídeo, carrossel, qualidade por formato e piloto operacional; postagem
  posterior. Proposta não equivale a implementação ou nova autorização de gasto.

## 2026-11-10 — interação entre mensagem e elementos

- Feedback corrigido: menos infantil não significava remover ícones/setas/xícaras.
  Skill v4 e direção em três momentos relacionam tempo, café e pausa a ações.
  Texto editorial é a base temporal; não alegar sincronismo vocal sem transcrição.
- Primeira tentativa incompleta: `MOTION_AI_OUTPUT_LIMIT`, sem render/crítica.
  Teto declarado 64.000 e saída informada 23.118; causa exata não estabelecida.
- Recuperação explicitamente autorizada dentro dos mesmos US$ 3: geração completa
  e render via API/Temporal, mas vídeo cortado por máscaras de wrappers aninhados.
  Crítica apontou o defeito, porém falhou em `MOTION_CREATIVE_CORRECTION_UNGROUNDED`;
  pedido permaneceu `failed/MOTION_AI_RESPONSE_INVALID`. Guarda não relaxada.
- Variante local corrige somente clipping de quatro contêineres e usa o renderer
  existente. MP4 e comparação entregues com identificação de intervenção manual;
  código/saída automática originais preservados. Sem novo modelo ou imagem paga.
- Skill v5 torna explícitos o cuidado com máscaras aninhadas e o vínculo exato de
  IDs entre check criativo e issue. Default apenas de novas capturas; v1–v4 intactas.
  Sem schema, serviço, tabela, runtime ou ASR novo. V5 sem prova de geração real.
- Reservas acumuladas US$ 2,90; uso estimado US$ 0,758614 incluindo falha inicial.
  Custo da crítica inválida calculado localmente a partir do uso; ledger incompleto
  preservado. Worker encerrado e ambiente temporário removido; saldo não autoriza retry.
- 100 testes Python e quatro Node passaram; cobertura dirigida do loader 100%
  de linhas/ramos. Ruff e tipagem direcionada aprovados. Sem CI global/testes SQL.
  MP4 local 720×1280/30 fps/11,2 s; quadros e sinal de áudio conferidos.
- Resultado e limites em `docs/evals/plano-motion-interacao-2026-11-10.md`.
  Confiabilidade automática e aceite criativo continuam pendentes.

## 2026-11-10 — comparação após refatoração concluída

- Teto novo de US$ 5 autorizado pelo titular: uma geração, render e uma crítica,
  sem refações nem imagens pagas. Uso estimado US$ 0,322005; reservas US$ 2,80.
- Pedido via API/outbox/Temporal, worker com código atual e 12 imagens na entrada.
  Uma versão concluída; worker dedicado encerrado e arquivo de ambiente removido.
- MP4 720×1280, 30 fps, 336 quadros/11,2 s. Crítica `adequate`, sem issues, com
  4.110 tokens de saída, sem truncamento. Não houve crítica comparativa do vídeo
  anterior nem aceite criativo humano; áudio incerto para o modelo, que não o ouviu.
- Checagem curta do renderer, hashes, FFprobe, quadros e comparação do sinal de
  áudio aprovados. PNGs da fonte diferem na codificação macOS/Linux, com pixels
  idênticos; contador do produto usou o corpo real, preservado na evidência.
- Comparação A/B e MP4 entregues em `.local/evals/reel-refactor-comparison-20261110/`.
  Plano/resultado: `docs/evals/plano-comparacao-refatoracao-motion-2026-11-10.md`.
  Sem alteração de código de produção, migração, limpeza ou testes longos.

## 2026-11-10 — preparação da comparação após refatoração

- Plano de uma nova candidata Café Pausa contra a última peça avaliada pelo titular,
  com mesma gravação/voz/kit e configuração histórica do modelo; contexto atual,
  direção em dois momentos e uma crítica compacta. Teto novo solicitado em entrevista.
- MP4 anterior, arquivos do manifesto e ZIP conferidos por hash. Verificador estrito
  da pasta exportada acusa somente arquivos extras; originais íntegros e preservados.
- Sem alteração de código, orçamento reaproveitado, chamada paga, render, assets,
  reconstrução de imagem ou testes longos. Execução e avaliação de qualidade pendentes.

## 2026-11-10 — etapa 6: exportação integral para teste externo

- Titular confirmou a direção Café Pausa da etapa 3. Montador de instruções
  extraído sem regra paralela e compartilhado entre captura e exportação offline;
  corpo final produzido por `OpenAIMotionProvider.build_request`.
- ZIP com 39 arquivos: prompt/contexto/JSON/schema, 12 imagens, direção,
  repertório/licenças, vídeo-fonte, fontes e runtimes. Manifesto distingue o que
  entra no modelo do que fica para execução e registra diferenças do teste externo.
- Contexto factual e seis amostras reutilizados da prova registrada, por hash;
  sem consulta/admissão atual no banco. IDs locais novos, ilustrações desabilitadas,
  sem credenciais ou reaproveitamento de orçamento. Transporte offline bloqueia envio.
- 69 testes curtos aprovados; 100% de linhas/ramos no contexto em cobertura dirigida;
  Ruff, tipos e diff aprovados. Pacote/ZIP real verificado. Sem SQL, CI global,
  rede, contagem remota, geração de assets ou render. Aguardar resultado externo.

## 2026-11-10 — etapa 5: crítica alinhada e resposta compacta

- `motion-review-v2` capturado apenas em novos pedidos: alvo compartilhado de
  acabamento, sem confundir integridade com ganho criativo ou copiar identidade.
- Schema compacto limita prosa/problemas e usa IDs de quadros; serviço expande
  para tempo/SHA no parecer durável e mantém validações. Falha criativa acionável
  deve compartilhar evidência com o problema. Sem referências externas como prova.
- Projeção explícita retira código das composições só para a crítica; correção
  mantém o código. Snapshots anteriores preservados; sem nova tabela/executor.
- 214 testes aprovados, 100% de cobertura dirigida no serviço de crítica/schema
  compacto; Ruff, tipos e diff aprovados. Fixture reduziu 76,1% dos bytes da
  resposta, sem inferir economia de tokens/custo ou garantir ausência de truncamento.
- Teto de 8.000 tokens mantido, sem retry, aprovação ou correção por saída parcial.
  Sem API paga, assets, render, banco ou CI global. Aguardar OK para a etapa 6.

## 2026-11-10 — etapa 4: orientações e exemplos de construção

- Nova skill HTML `instagram-reel-v3` com hierarquia, revelação, camadas,
  profundidade, ação, coordenação, leitura e continuidade da gravação/voz.
  Mapa de uso do repertório sem copiar identidade ou impor efeitos/cenas.
- Dois exemplos originais completos no texto enviado ao modelo, usando MotionV1
  existente. Sem novo componente, runtime, serviço, tabela ou renderizador.
- Recaptura HTML resolve ID/hash já registrados; skills v1/v2 e pacote de
  referências preservados. Texto e exemplos integram a mesma contagem de entrada.
- 170 testes Python e quatro Node aprovados; cobertura dirigida dos dois módulos
  de produção alterados em 100% de linhas/ramos. Ruff, tipos e diff aprovados.
  Sem CI global, banco, APIs, geração de assets ou render. Testes de código não
  comprovam acabamento. Etapas 5–6 pendentes; aguardar OK para a etapa 5.

## 2026-11-10 — etapa 3: direção visual antes da construção

- `MotionRequest.scene_direction` opcional reutiliza o contrato existente;
  snapshot v5 e payload identificam direção fornecida, origem/hash e ausência
  de aprovação. Pedidos sem direção conservam v4 e omitem o novo campo.
- Validação compartilhada impede substituição silenciosa na geração/correção
  antes de imagens/render. Plano temporal e código desenvolvem a direção;
  sem novo planejador, tabelas, chamadas ou executor.
- Direção Café Pausa e briefing revisável documentados, ainda sem aceite criativo.
  Preservam gravação, voz e kit; não repetem as imposições do briefing anterior.
- 228 testes dirigidos aprovados; 100% de linhas/ramos do novo módulo na cobertura
  dirigida, Ruff, tipos e diff aprovados. Sem CI global, banco, API, assets ou render.
  Acabamento ainda não demonstrado; aguardar OK para a etapa 4. Etapas 4–6 pendentes.

## 2026-11-10 — etapa 2: repertório e referências no pedido real

- Seleção explícita `business-reel-v1` no pedido existente; três exemplos
  adaptados de Maestro/Finalizador/claude-video e seis quadros de Felipe Borges
  e Lucas Leite com origem, licença/permissão, tempos, hashes e limites.
- Montador, loader, orquestrador e adapter entregam o pacote no mesmo corpo
  contado e limitado. Referências ficam fora dos assets e das evidências da peça.
- Snapshots anteriores preservados; sem novas tabelas, serviços externos ou motor.
- 163 testes Python e dois Node aprovados; cobertura dirigida do novo módulo
  em 100% de linhas/ramos, Ruff, tipos e diff aprovados. Sem CI global, API real, assets novos
  ou render. Etapas 3–6 pendentes; aguardar OK do titular para a etapa 3.

## 2026-11-10 — etapa 1 da refatoração de motion

- Novos pedidos passam a usar a skill `instagram-reel-v2`, o contrato de
  capacidades `html-motion-executor-v1` e a projeção `html-executor-style-v1`
  das fichas, separando orientações visuais do executor anterior.
- Fontes e hashes históricos preservados; a recaptura mantém o formato de
  pedidos anteriores. Kit, fatos, gravação, voz e isolamento continuam protegidos.
- Passaram 95 testes direcionados de contexto, skills, estilos e adaptador;
  Ruff check/format e `git diff --check` aprovados. Sem CI completo. Etapas
  2–6 pendentes; aguardar o OK do titular para a etapa 2.
- Sem chamada paga, geração de assets ou render; a etapa não comprova acabamento.

## 2026-11-10 — plano de refatoração antes do teste externo

- Sequência vigente em seis etapas documentada: contexto, repertório, direção,
  construção, crítica e exportação fiel da entrada. Implementação não iniciada.
- Titular fará o teste manual em modelo de sua escolha após os ajustes; não
  executar nova produção integrada nem gastar com API/asset/render nesta preparação.
- Exportação deve partir do mesmo montador do produto, com prompt integral,
  schema/parâmetros, anexos e manifesto; diferenças do chat externo explicitadas.
- Sem novo executor, migração ou escopo de edição longa. Validação documental
  por diff; testes curtos serão aplicados às futuras mudanças de código.


## 2026-11-10 — adaptação do fluxo de edição ao Reel do negócio

- Conferidos skill de montagem, princípios, guias de etapas e modelos de estado/
  perfil de Lucas Leite; análise dos vídeos permanece visual por amostragem,
  sem alegar escuta ou transcrição integral.
- Mapeadas oito etapas ao fluxo existente, distinguindo capacidade pronta de
  proposta: direção/plano/código ainda saem juntos; aprovação é posterior.
- Proposto reaproveitar kit, acervo, serviços Python e Temporal; referências e
  instruções selecionadas por etapa, prova curta antes de expandir automação.
- Edição de bruto para YouTube fora do escopo. Sem instalação, código, API paga
  ou CI; ver `docs/design/adaptacao-fluxo-edicao-2026-11-10.md`.


## 2026-11-10 — referências visuais e auditoria do contexto efetivo

- Dois vídeos públicos baixados e examinados por amostragem desde o início, com
  sequências detalhadas e comparação com o MP4 Café Pausa; sem escuta integral.
- Escopo reafirmado: motion na postagem do negócio com gravação preservada;
  edição de bruto para YouTube é ideia separada do titular.
- Chamada real usa gpt-6.1-sol/high, sem referências visuais de acabamento;
  três fichas antigas contradizem capacidades do executor HTML atual. Skill
  integrada não equivale a executar o repertório completo dos pacotes locais.
- Diagnóstico e recorte de correção documentados; sem mudar runtime, instalar
  skills, gerar peça paga ou realizar benchmark de modelos nesta análise.

## 2026-11-10 — vídeo concluído, crítica incompleta e feedback criativo

- MP4 da composição aprovada gerado pelo produto; A/B apresentado. Titular viu
  melhora parcial, mas acabamento infantil e aquém do alvo; não há aceite final.
- Crítica truncada em 8.000 tokens, sem repetição paga. Vídeo/recibos preservados;
  pedido encerrado como `MOTION_AI_OUTPUT_LIMIT` após corrigir colisão de evento.
- Falhas da continuação usam identidade própria em audit/outbox, inclusive na
  quarentena. Migração aditiva 0116 aplicada no dev sem limpeza de dados.
- 69 testes unitários e três SQL no `_test` passaram; Ruff aprovado. Sem CI longo.
- Estimativa da prova US$ 0,775244; reservas retidas US$ 3,40; quatro chamadas
  textuais consumidas, nenhuma imagem paga. Etapa 5 não iniciada.
- Nova análise solicitada: dois vídeos de Lucas Leite sobre edição do bruto,
  sem geração paga nem adoção automática de ferramentas externas.


## 2026-11-10 — aceite dos quadros e continuação do vídeo

- Titular aprovou a versão/hash recuperada. Decisão registrada pela API e evento
  despachado pelo Temporal para render e crítica, reutilizando composição/assets.
- Sem nova geração, imagens ou correção automática; crítica dentro do plano já
  autorizado. Avaliação final do vídeo com som ainda pendente; etapa 5 não iniciada.


## 2026-11-10 — galeria reconciliada sem refazer conteúdo

- Migração 0115 permite os eventos de storyboard omitidos na 0114, preservando
  histórico e RLS. Aplicada no dev sem limpeza.
- Serviço explícito recupera captura inicial integralmente recebida, verificando
  titular, contexto, recibos e SHA fora de locks de IO; registro transacional de
  galeria/auditoria/outbox, idempotente, sem aprovação ou retry pago automático.
- Galeria real do Café Pausa recuperada e aberta para avaliação: três quadros,
  nenhuma nova geração/render/upload ou cobrança. Ponto 4 permanece pendente.
- 44 testes unitários (1,94 s) e dois testes SQL no `_test` (4,08 s) aprovados;
  Ruff/format e mypy aprovados. Sem CI completo. Etapa 5 não iniciada.


## 2026-11-09 — pausa solicitada e ponto de retomada preservado

- Reformulação gerou três quadros reais pelo produto, sem edição manual. Registro
  falhou pela ausência dos eventos de storyboard na constraint do outbox.
- Worker dedicado parado; resposta, PNGs e payload cifrado preservados. Nenhuma
  nova chamada, render, migração ou recuperação iniciada após pedido de pausa.
- Retomada em `docs/evals/retomada-composicao-2026-11-09.md`: corrigir eventos,
  reconciliar captura concluída e obter avaliação humana antes do vídeo.
- Estimativa acumulada US$ 0,596631; reservas US$ 2,55. Ponto 4 pendente; etapa 5
  não iniciada.


## 2026-11-09 — reformulação da composição solicitada pelo titular

- Titular gostou dos desenhos de xícara e autorizou reformular antes do vídeo.
  Novo briefing Café Pausa alterna gesto, transformação ilustrada e pausa, com
  hierarquias distintas; kit, fonte integral, áudio e aprovação preservados.
- Orientação do produto passa a exigir avaliação da evolução espacial/narrativa,
  sem confundir adicionar ícones ao mesmo layout com elaboração visual.
- Vinte testes direcionados passaram em 1,09 s; Ruff/format aprovados. Worker
  atualizado; sem mudar runtime, schema, renderer ou reabrir pedidos com falha.
- Nova execução dentro do orçamento original: US$ 1,70 retidos + até US$ 3,70
  restantes = US$ 5,40, sem aumento ou repetição automática. Pendente nova galeria,
  aceite e vídeo/crítica; etapa 5 não iniciada.


## 2026-11-09 — retomada autorizada e quadros locais de composição

- Geração completa pelo produto; render falhou porque o código colocou tracks
  estáticas sem beats. Esclarecida a exigência de 1–12 beats e hold estático na
  instrução da biblioteca, preservando runtime/hashes e a resposta original.
- Cópia local com apenas esse ajuste técnico gerou três PNGs reais no sandbox,
  sem nova chamada paga; galeria apresentada, decisão visual pendente. O pedido
  integrado permanece encerrado com falha, sem aceite fictício ou reabertura SQL.
- Estimativa da retomada US$ 0,180125; total das duas tentativas US$ 0,421603,
  reservas retidas US$ 1,70. Nenhuma imagem, MP4 ou crítica paga nesta retomada.
- Cinco testes direcionados passaram em 0,68 s e Ruff aprovado. Sem CI completo.
  Ponto 4 ainda pendente; etapa 5 não iniciada.


## 2026-11-09 — ponto 4: preparação e início da prova por cenas

- Ativada no dev a migração aditiva 0114, sem limpeza; reconstruídos worker e
  renderer com fontes atuais e dependências locais, sem credenciais no contexto.
- Verificador do executor passa a testar protocolo de quadros quando habilitado;
  verificação real curta aprovou MP4 e PNG separado. Oito testes direcionados
  aprovados em 0,71 s; Ruff/format e mypy aprovados. Sem CI ou suíte de banco.
- Preparado payload real de Café Pausa; titular autorizou US$ 5,40 em novas
  reservas, incluindo até duas ilustrações opcionais. Execução para na galeria
  para aprovação humana antes do vídeo. Plano em
  `docs/evals/plano-prova-storyboard-integrada-2026-11-09.md`.
- Primeira geração interrompida por saída truncada: estimativa US$ 0,241478,
  reserva US$ 0,85 retida; sem imagem/render/crítica ou repetição. Instruções e
  schema esclarecem IDs globais e tempos absolutos; 105 testes passaram em 1,71 s.
  Retomada autorizada explicitamente e iniciada dentro do orçamento original.
- Pendente: resultado dos quadros, aceite exato, vídeo/crítica e comparação humana.
  Não foi iniciada expansão de formatos nem demonstrada equivalência criativa.


## 09/11/2026 — quadros principais com aprovação humana (ponto 3)

- Captura PNG de cada cena da composição real, sem codificar MP4/áudio; renderer
  protocolo 2 mantém isolamento. Momentos declarados validados antes de gerar assets.
- Galeria privada autenticada e decisão por versão/hash; feedback de reprovação
  cifrado. Pausa durável, retomada pelo outbox/Temporal e reaproveitamento da
  composição/ilustrações, sem nova geração ao aprovar ou reentregar eventos.
- Migração 0114 com RLS; API e configuração de ativação explícita. Não aplicada no
  dev. Renderer precisa de nova imagem/digest; flag permanece false por padrão.
- 295 testes Python em 3,70 s e 72 Node em 0,55 s aprovados; mypy/Ruff aprovados.
  Teste SQL acrescentado, não executado; sem CI completo, API paga ou prova visual.
- Ponto 4 aguarda comando. Quadros aprovam composição, não ritmo, áudio ou vídeo
  final. Uma versão de galeria por pedido; reprovação não gera nova tentativa paga.


## 09/11/2026 — geração de ilustrações integrada (conclusão do ponto 2)

- Declaração de até duas ilustrações na mesma composição; serviço gera PNGs com
  fundo transparente antes do render e entrega miniaturas à crítica/correção.
- Reutiliza adaptador de imagens, ledger compartilhado, efeitos duráveis e storage
  privado. Reserva própria dentro do orçamento do Reel; uso registrado e falhas
  interrompem sem repetição. Reserva não equivale a teto garantido da fatura.
- Correção conserva a lista e reutiliza pixels, sem novas cobranças de imagem.
  Kit, acervo, componentes, skills, motion lib e fluxo Temporal preservados.
- Configuração no overlay e exemplo do worker, desabilitada/sem orçamento por padrão.
  Nenhum ambiente ativado ou chamada paga. Ponto 3 aguarda comando.
- 273 testes direcionados aprovados em 3,76 s; Ruff/format e mypy em 12 módulos
  aprovados. Transporte simulado; regressão SQL adicionada, não executada.
  Sem CI completo, banco, migração ou prova visual integrada nesta implementação.


## 09/11/2026 — componentes e acervo no Reel (ponto 2 parcial)

- Catálogo de 16 objetos vetoriais com partes, desenho progressivo, nós e
  conectores; subconjunto Maestro autorizado, proveniência registrada. Cor/fonte
  do kit, desenho original permitido; sem importar o estilo das referências.
- Contrato `reel-creative-v4` vincula seleção ao catálogo e hash do runtime;
  render isolado incorpora bytes verificados. Revalidação preserva o contrato
  histórico em vez de atualizar silenciosamente pedidos em andamento.
- Até quatro fotos ativas/autorizadas do acervo pela API, com verificação de
  versão/bytes, miniaturas no payload contado e originais privados no render.
- Validação: 307 testes Python distintos aprovados nas verificações direcionadas
  (rodada de 5,07 s e reexecução dos casos ajustados de 0,80 s), três testes Node
  em 0,11 s, Ruff e mypy em 12 módulos. Sem comprovação de cobertura global.
- Ponto 2 parcial: falta geração automática de bitmaps sob demanda. Entrevista
  aberta sobre concluí-la agora ou avaliar composição antes; ponto 3 não iniciado.
- Sem chamadas pagas, migração, banco, render integrado, deploy ou CI completo.


## 09/11/2026 — direção criativa por cena implementada (novo ponto 1)

- `reel-creative-v3` exige `scene-direction-v1` na geração e correção: mensagem
  representada visualmente, composição, ação narrativa e elementos concretos.
- Vínculos completos com cenas/elementos/tempos do plano existente; validação de
  origem e atenção antes de render. Sem novos efeitos ou chamadas obrigatórias.
- Direção preservada na composição privada e revisão; contratos anteriores
  continuam compatíveis. Kit, acervo, skills, biblioteca e limites mantidos.
- 201 testes direcionados em 5,18 s, Ruff/format e mypy aprovados. Cobertura
  100% dos três módulos medidos, sem alegar CI global. SQL acrescentado, não rodado.
- Liberação do conteúdo Maestro informada pelo titular registrada. Sem assets
  gerados, API paga, banco, render ou deploy; passo 2 aguarda comando.

## 09/11/2026 — pesquisa das fontes de arte e componentes de motion

- Inspecionados Maestro, Finalizador e claude-video; extrações privadas com SHA.
- Confirmados objetos recortados gerados, componentes desenhados, takes e
  capturas reais; catálogo Finalizador com 70 entradas, ainda não integrado.
- Consultadas fontes oficiais HyperFrames, Lucide, Storyset e Pexels; anotados
  limites de acesso/licença sem instalar ou executar os pacotes pesquisados.
- Diagnóstico ampliado para arte e composição por mensagem; preservados kit,
  acervo e arquitetura. Sem render, chamadas pagas, alterações de runtime ou CI.
- Validação documental: `git diff --check`.

## 09/11/2026 — feedback recebido: alvo criativo não atingido

- Titular reconheceu melhora parcial, mas falta repertório de componentes,
  ilustrações, imagens e ícones relacionados à mensagem. Não há aceite comercial.
- Feedback preservado no A/B; documentos vigentes e resultado atualizados.
- Auditoria identificou input vídeo/fontes/logo, direção centrada na gravação,
  ausência de transcrição e crítica pouco discriminante para esse alvo.
- Próximo recorte proposto no plano de evolução: representação por mensagem,
  materiais/componentes do kit/acervo, cenas e crítica representativa. Ainda não
  implementado; sem API paga, render, runtime ou testes/CI adicionais.
- Validação documental: `git diff --check`.

## 09/11/2026 — retomada concluída; comparação A/B e limites registrados

- Worker/Temporal dev concluíram geração, render, crítica e download autenticado
  real. Uma versão, duas chamadas/contagens, sem correção; worker próprio encerrado.
- 574,11 s; US$ 0,379066 estimado. Com falha anterior: US$ 0,562636 estimado e
  US$ 2,55 reservado, dentro do teto. Sem fatura conciliada ou nova chamada.
- Crítica adequate, mas janelas cobrem três de 40 eventos e omitem sequências
  próximas das transições principais. A/B aberto; avaliação humana pendente.
- Geração consumiu 18.102 tokens (teto 32.000); crítica 7.924/8.000. Defaults
  gerais preservados. Sem CI completo, publicação ou expansão de formatos.

## 09/11/2026 — retomada autorizada da prova temporal

- Titular autorizou duas chamadas/contagens, geração com 32.000 tokens e zero
  correções. US$ 1,70 em reservas, dentro do teto original. Aprovação vinculada
  ao plano; worker próprio no dev/Temporal existente. Resultado pendente.

## 09/11/2026 — prova truncada; diagnóstico corrigido e retomada proposta

- Geração real atingiu 16.000 tokens, sem JSON completo/render/crítica. Sem retry;
  uma chamada/contagem, US$ 0,85 reservado e US$ 0,183570 estimado dos tokens.
- `MOTION_AI_OUTPUT_LIMIT` preserva uso/estimativa no registro privado, sem liquidar
  reserva ou provocar repetição. 80 testes em 6,05 s, Ruff/mypy; sem CI completo.
- Retomada preparada: geração com 32.000 tokens, duas chamadas, sem correção,
  US$ 1,70 dentro do teto anterior. Aprovação pendente; quarto passo incompleto.

## 09/11/2026 — quarto passo: orçamento autorizado e execução iniciada

- Titular autorizou até US$ 3,40 novos, quatro chamadas/quatro contagens,
  uma correção condicional. Aprovação vinculada ao hash do plano concreto.
- Worker próprio/Temporal local/dev; baseline preservado. Resultado e avaliação
  humana pendentes. Sem retry automático, migração ou CI.

## 09/11/2026 — quarto passo preparado, orçamento pendente

- Café Pausa: baseline preservado, pedido fictício novo admitido no dev e worker
  atualizado/conferido sem rede. Temporal/storage existentes reutilizados.
- Plano propõe US$ 3,40 novos, até quatro chamadas e quatro contagens, uma
  correção condicional. Zero chamadas pagas no preparo; sem CI/migração/limpeza.
- Comparação e avaliação humana ainda pendentes; nenhuma qualidade presumida.

## 09/11/2026 — terceiro passo: evidências e crítica temporal

- Capacidade `motion-temporal-v1`: seleção de até três eventos e 20 quadros por
  versão, mantendo o teto anterior. Manifesto privado registra cobertura/omissões.
- Quatro checks temporais exigem sequências reais; correção ligada a issue
  demonstrada e preferência A/B com sequências das duas versões. Incerteza não
  dispara refação. Histórico sem capacidade mantém validação anterior.
- 292 testes direcionados (7,29 s), Ruff/mypy; ajuste contra contorno da incerteza:
  41 testes (0,80 s). Extração real do MP4 sintético: 16 quadros, três eventos
  completos, 12 omitidos. Sem nova geração, render, CI completo, banco ou deploy.
- Quarto passo aguarda comando/orçamento: crítica com IA real e comparação
  integrada. Ganho criativo e equivalência às referências ainda não demonstrados.

## 09/11/2026 — segundo passo: recursos de movimento no executor

- API `MotionV1`: timeline determinística, curvas/Bézier/mola, stagger, máscaras
  e transformações coordenadas. Direção numérica acompanha o kit existente.
- Versão/hash/API no snapshot; disponibilidade conferida antes de geração paga;
  runtime conferido e incluído no pacote de cena pelo adapter. Execução permanece
  no Chromium, sem dependência externa. Pedidos sem capacidade mantêm a cena original.
- 266 testes Python (4,20 s), 8 Node (0,51 s), Ruff/mypy; ajuste final confirmado
  por 30 testes (1,98 s). Recusa de cena vazia com prefixo: 5 testes (1,66 s).
  Render manual sintético de 4 s/120 quadros conferido.
- Sem CI completo, SQL, migração, deploy ou API paga. Terceiro passo aguarda comando;
  crítica temporal e prova integrada criativa continuam pendentes.

## 09/11/2026 — primeiro passo do contrato de movimento implementado

- Novos pedidos `reel-creative-v2` exigem `motion-plan-v1`: cenas/elementos,
  tempos, estados, curvas, relações e propósito na mesma geração/correção.
- Kit, acervo, skill e biblioteca preservados; referências orientam movimento.
  Serviço valida duração/estilo/assets antes do render; plano segue no histórico
  privado e no payload da crítica. Leitura/processamento de v1 preservados.
- 155 testes direcionados passaram em 8,75 s; Ruff/mypy aprovados. Regressão SQL
  adicionada, não executada; sem CI completo, banco, render, API paga ou deploy.
- Passos 2–4 pendentes: recursos de movimento, crítica temporal e prova integrada.
  Plano coerente não comprova execução no HTML nem ganho de qualidade visual.

## 09/11/2026 — escopo de motion e identidade visual esclarecidos

- Referências orientam qualidade do movimento; kit confirmado do negócio continua
  determinando identidade. Exemplos não fornecem paleta, fontes ou marcas à peça.
- Plano detalha contrato temporal, recursos determinísticos, crítica de sequências
  e prova pelo fluxo real; primeira prévia não exige biblioteca completa.
- Mudança documental; sem runtime, testes de CI ou chamadas pagas.

## 09/11/2026 — quatro Shorts e processo de motion consolidados

- Quatro vídeos completos baixados; 266 quadros inspecionados e legendas
  automáticas do tutorial de cinco passos lidas. Relatório e manifesto locais.
- Processo comparado com o código: tempo determinístico, navegador e captura
  quadro a quadro já existem; direção visual, materiais e crítica comparativa
  são as próximas lacunas. Sem pressupor necessidade de Remotion ou 60 fps.
- [Plano concreto de evolução](design/evolucao-qualidade-motion-referencias-2026-11-09.md),
  ainda não implementado; sem runtime, CI, API paga ou novo orçamento.

## 09/11/2026 — referência direta do Instagram analisada

- Reel `Db9axeiOotS` baixado sem login; 106 quadros da duração completa e
  transição amostrada a 0,1 s. Relatório local com vídeo e navegação temporal.
- Priorizados planejamento de estados, hierarquia, revelação e continuidade;
  recursos de recorte/imagens geradas não são pré-requisitos deste exemplo.
- [Evidências e limites](evals/referencia-reel-Db9axeiOotS-2026-11-09.md).
  Sem runtime, CI ou nova API paga.

## 09/11/2026 — análise da referência em vídeo indicada pelo titular

- Vídeo completo baixado e inspecionado desde o início por sequências de quadros;
  relatório local com navegação temporal e limites explícitos de áudio/movimento.
- Registrada a diferença entre cenas gráficas próprias dos exemplos e o foco
  atual em gravação contínua. Restrição de preservação integral e ausência de
  edição/legendas alinhadas identificadas no contrato vigente.
- [Análise e próximo recorte proposto](evals/referencia-motion-youtube-fqaEZqPzKZs-2026-11-09.md).
  Sem mudança de runtime, nova API paga ou CI.

## 09/11/2026 — avaliação humana da nova comparação Café Pausa

- Titular reconheceu pequena melhora em B, mas considerou o resultado muito
  abaixo dos motion graphics e das bibliotecas esperados. Qualidade criativa
  ainda insuficiente; sucesso técnico preservado, sem aceite comercial.
- Registrada divergência com os quatro checks `met`: a crítica avaliou funções
  gráficas com calibração textual, sem referências visuais. Próxima calibração
  precisa de alvo concreto; sem nova API, mudança de runtime ou testes.

## 09/11/2026 — nova comparação integrada: prova técnica concluída

- Café Pausa real completou geração, render, crítica, coleção e download privado
  conferido por SHA; referências cifradas pequenas resolveram a persistência.
- Duas chamadas e duas contagens; US$ 0,266156 estimados, US$ 1,70 em reservas
  novas. Sem correção, retry, migração ou CI; worker próprio encerrado.
- Comparativo A/B entregue; quatro checks criativos atendidos segundo o modelo.
  Avaliação humana de motion/narrativa pendente; não se declara ganho da autocrítica.
- [Resultado, custos e evidências](evals/plano-comparacao-criativa-integrada-2026-11-09.md#resultado-da-execução-autorizada).

## 09/11/2026 — preparo da nova comparação integrada (item 3)

- Nova operação fictícia Café Pausa admitida no dev; mesmos materiais e briefing,
  contrato criativo novo. Worker atualizado construído e nove módulos conferidos
  sem rede; renderer com UTF-8 preservado. Sem migração, limpeza ou CI completo.
- Coleta preparada para referências cifradas, fora de transações SQL; relatório
  separa baseline histórico, geração nova e eventual correção, com quatro checks.
- Plano: até quatro chamadas e quatro contagens, uma correção condicional,
  US$ 3,40 novos. Autorizado em entrevista; execução iniciada. Zero chamadas
  à OpenAI no preparo. Teto agregado US$ 5,95 inclui US$ 2,55 anteriores retidos.
- [Plano e critérios de encerramento](evals/plano-comparacao-criativa-integrada-2026-11-09.md).

## 09/11/2026 — direção e critérios criativos do Reel (item 2)

- Contrato `reel-creative-v1` capturado em novos snapshots/fingerprints, com
  planejamento criativo na geração e calibrações textuais de Intensa/Dog/Luma/Giz B.
  Preserva variedade de estilos e os snapshots históricos das skills.
- Crítica exige quatro verificações criativas vinculadas ao briefing e às
  evidências; desenvolvimento temporal exige dois momentos da versão atual.
  Adequação técnica não encobre requisito criativo falho ou incerto.
- Correção criativa usa limites existentes e exige problema maior acionável;
  dúvida não gera refação. Melhora de acentos é separada de melhora de motion.
- 98 testes direcionados passaram em 1,50 s; Ruff/mypy. Regressão SQL adicionada
  para execução posterior. Sem chamadas pagas, render, migração ou CI completo.
- Item 2 entregue em código; ganho visual e prova integrada aguardam item 3.
  [Contrato e limites](design/integracao-reel-2026-11-09.md).

## 09/11/2026 — correção da persistência de pacotes grandes do Reel

- Pedidos multimodais e quadros cifrados maiores que 64 KiB passam ao storage
  privado existente. SQL conserva referências cifradas pequenas e hashes;
  o payload integral enviado à IA permanece inalterado.
- Upload com identidade durável e auditoria antes do IO; PUT único e leitura de
  conferência. Falha/resultado incerto interrompe sem nova geração. Leitor valida
  escopo, integridade e tamanho, mantendo compatibilidade com registros inline.
- Preparação criptográfica fora das transações de efeitos e versões. Respostas
  continuam inline pelo caminho restrito que preserva evidência após revogação.
- 81 testes direcionados passaram em 1,42 s; Ruff/mypy. Duas regressões SQL
  adicionadas, não executadas. Pacote fictício real salvo: campo SQL de
  42.205.388 para 716 bytes, conteúdo recuperado exatamente, medição sem rede.
- Sem migração/alteração de dev, build, CI completo ou API paga. Pedido anterior
  preservado; item 2 aguarda comando e a prova integrada continua posterior.
- [Contrato e limites](design/integracao-reel-2026-11-09.md).

## 09/11/2026 — ponto 3: prova real interrompida antes da crítica final

- Café Pausa gerado, criticado, corrigido e renderizado novamente pelo produto;
  duas versões preservadas. Três chamadas pagas, US$ 0,412521 estimados,
  US$ 2,55 reservados do teto US$ 3,40; sem fatura conciliada ou retry automático.
- INSERT do pacote da crítica final cancelado pelo PostgreSQL após 10 s;
  nenhuma quarta chamada ao modelo. Pedido falhou, sem peça na coleção.
  Persistência de pacotes grandes, crítica final e download integrado pendentes.
- Defeito de acentos corrigido no renderer com charset UTF-8 explícito;
  71 testes direcionados passaram em 1,17 s. Imagem nova construída e checagem
  real mínima aprovada; comparação paga preserva a imagem original.
- Exportação somente leitura com prazo local maior recuperou os dois vídeos;
  worker próprio encerrado. Sem CI completo, nova migração ou limpeza.
- [Comparativo e pendências](evals/plano-prova-reel-integrada-2026-11-09.md).

## 09/11/2026 — ponto 3: preparo real e prova paga autorizada

- Worker em contêiner construído; checagem sintética real de dois quadros aprovada.
- Banco dev existente utilizado por escolha explícita; migrações 0112/0113
  aplicadas após confirmação específica, sem limpeza/recriação.
- Pedido fictício Café Pausa admitido pela API. Orçamento novo de até US$ 3,40
  autorizado; até quatro chamadas de geração/crítica e quatro contagens.
- Temporal dev falhou antes dos efeitos pagos. Após entrevista, prova direcionada
  à instância local já ativa, preservando banco dev e identidade. Temporal dev
  voltou ao estado parado original; investigação desse serviço permanece fora
  desta fatia. Nenhum CI completo ou repetição automática de chamada paga.
- [Plano e limites](evals/plano-prova-reel-integrada-2026-11-09.md).

## 09/11/2026 — ponto 2: executor no worker em contêiner

- Target `motion-worker` herda o worker de mídia e acrescenta CLI Docker;
  overlay opcional alinha API/relay/worker e compartilha socket somente com o
  worker confiável e pasta temporária no mesmo caminho do host. Sem novo runner.
- Adapter aceita scratch explícito, mantém entrada isolada por tentativa e
  limpeza, rejeita caminhos inválidos e falha antes do Docker se a pasta faltar.
- Comando sintético de dois quadros preparado para verificar o executor real
  antes da próxima prova, sem IA, banco ou geração comercial.
- 130 testes direcionados passaram em 4,49 s; Ruff/formatação/mypy aprovados.
  Compose resolvido validado em modo desativado e fake, sem `.env` real.
  Sem CI completo, build, render real, API paga ou alteração de serviços atuais.
- Implementação/configuração entregue; aplicação e verificação no contêiner
  serão o preparo da prova do ponto 3 após novo comando e orçamento específico.
  [Guia e comandos](../docker/motion-worker/README.md).

## 09/11/2026 — ponto 1: orçamento completo do Reel

- Reutiliza o `VisualCostLedger`: antes de gerar, consulta a contagem de textos,
  instruções, schema e imagens; soma ao teto de saída e bloqueia excesso de reserva.
  Falha de contagem não autoriza geração, reserva financeira nem retry.
- Política versionada para `gpt-6.1-sol` Standard, com piso de tarifa cobrindo
  escrita de cache; bloqueia modelos não qualificados e entrada acima de 272 mil
  tokens. Cálculo preservado no pedido cifrado de cada efeito.
- Consulta `/responses/input_tokens` com identidade derivada da operação;
  sem geração, redirecionamento ou repetição automática. Material adicionalmente
  enviado nessa consulta deverá constar do próximo plano de execução autorizado.
- 100 testes unitários direcionados passaram em 1,62 s; Ruff e mypy aprovados.
  Sem CI completo, SQL, render ou API real, conforme recorte pedido pelo titular.
  O CI integral anterior permanece histórico; teste SQL existente foi adaptado
  à nova interface/tarifa, mas não reexecutado nesta entrega.
- Somente ponto 1 implementado. Executor (2) aguarda novo comando;
  prova integrada com IA (3) continua dependente de orçamento específico.
  [Contrato e fontes](design/integracao-reel-2026-11-09.md).

## 09/11/2026 — qualificação técnica local do Reel concluída

- `make ci` exit 0: 5.353 testes, sem skips, 100% de 18.570 linhas e 5.090
  branches; 363 testes Python motion, 137 Node renderer, lint e tipos aprovados.
  Execução final de 1.235,05 s; 828 fontes estáveis, relógios sem repouso.
- Web: 524 testes/100%, tipos/build/formatação e QA sintético aprovados.
- Quatro replays Linux aprovados; prova integrada real com modelo/crítico fake
  concluída. Acesso privado e reentrega sem repetição demonstrados. Nenhuma
  chamada paga nova ou aprovação humana fabricada.
- Os dez workers autorizados foram restaurados às 16:06:23 UTC; storage próprio
  de teste parado, volume e arquivos preservados. Nenhum banco de projeto limpo.
- [Evidências e limites](evals/qualificacao-integracao-reel-2026-11-09.md).
  Qualificação local não equivale a ativação comercial/gerador pago homologado.
  Etapa 5 planejada, ainda não implementada; demais limites permanecem explícitos.

## 09/11/2026 — replays Linux e suíte web aprovados

- [Desenho da revisão de imagens](design/ciclo-revisao-imagens-2026-11-09.md)
  detalha o reuso do JPEG final antes da entrega, seleção de referências e
  finalização durável. Planejamento da etapa 5, sem implementação ou nova API.
- CI inicial da nova árvore: 4.658 aprovados antes de expectativa antiga de
  tabela falhar. Ajuste restrito ao teste da guarda compartilhada; nova prova
  SQL verifica bloqueio/liberação do aceite durante um Reel, sem gravação parcial.
  Validação dirigida e repetição integral pendentes; sem mudança de produção
  para contornar a falha.
- Quatro replays reais preservaram código/assets, geometria, duração e número
  de quadros. Comparação visual amostral e SSIM de todos os 1.215 quadros
  registrados; métricas não são aceite criativo ou escuta humana.
- Com autorização, dez workers de desenvolvimento foram parados temporariamente
  para liberar CPU; restauração após validação ainda pendente. Nenhuma mudança
  de qualidade ou aumento de timeout para fazer os replays passarem.
- Web: 524 testes, 100% de linhas/branches/funções/instruções; tipos, build e
  Prettier aprovados. Conferência textual de versão alternativa também passou.
- Renderer real preservou estéreo/44,1 kHz e bloqueou imagem externa. Storage
  exclusivo passou em acesso autenticado/assinado e negação anônima. A rede de
  teste ganhou bridge com porta somente em loopback porque Docker Desktop não
  publicou a porta da rede exclusivamente interna; renderer continua sem rede.
- Prova integrada passou em 97,637 s, com API/auth/SQL/RLS/Temporal/render/storage
  reais e modelo/crítico simulados. Reentrega não repetiu efeitos, download por
  hash conferido e acesso anônimo/outro tenant bloqueado. Nenhum aceite fabricado.
- CI integral backend ainda em execução; etapa 5 pendente.
  [Evidências e limites](evals/qualificacao-integracao-reel-2026-11-09.md).

## 09/11/2026 — retomada da qualificação do executor após interrupção

A retomada após a interrupção por limite de uso continua na etapa 4. A correção
faz o executor reconhecer a origem interna fixa dos assets históricos, preservando
HTML e mídia e bloqueando outros endereços. Erro de carregamento já ocorrido é
reportado imediatamente, sem ficar oculto como timeout. Passaram 137 testes Node
com 100% de linhas, branches e funções. A imagem foi reconstruída, mas o replay
completo de Intensa atingiu o limite de tempo e continua em diagnóstico. O CI
integral da nova árvore foi iniciado em banco exclusivo `_test`; sua conclusão
e a prova integrada permanecem pendentes. Nenhuma nova chamada paga.

## 09/11/2026 — integração do Reel em implementação após preferência por Giz B

- Escopo confirmado: concluir a etapa 4 antes dos demais formatos, mantendo o
  caminho HTML/JS aprovado. Titular reforçou evitar trabalho paralelo sem
  relação com a entrega e tratar definições faltantes por entrevista.
- Em implementação: pedidos/contexto privados, efeitos no ledger existente,
  executor HTML isolado, crítica fundamentada e coleção de versões com aceite
  independente de publicação. [Desenho](design/integracao-reel-2026-11-09.md).
- [Matriz de formatos](design/v0-motion-etapa-0-formatos-e-casos.md) atualizada
  com o estado de 09/11, reuso do caminho visual e lacunas de crítica/edição,
  story e ajuste seletivo de carrossel. Histórico de 05/11 preservado; esta
  análise não implementa a etapa 5 nem autoriza novas APIs pagas.
- Implementados pedidos/snapshots cifrados, versões/decisões imutáveis e
  revisão privada independente de publicação. A peça simulada fica identificada
  na API/UI. Migrations 0112/0113 passaram em banco `_test` novo com roles
  restritas; casos dirigidos verificam RLS, repetição/conflito, concorrência,
  hashes, versão exata, importação JPEG real e ausência de postagem.
- Crítica/correção recebem fonte, atual e anterior separadas. Critério
  `pass`/`fail` exige evidência da versão atual. A guarda financeira verifica
  cobertura do máximo de saída antes do efeito; o limite de entrada/imagens
  por modelo ainda é requisito para ativação paga, sem teto total presumido.
- Passaram 19 testes de inputs/fixture/runtime com 100% de linhas/branches e
  132 Node dos dois renderers com 100% de linhas/branches/funções. Regressões
  cobrem sandbox, limites de IO e áudio cujo fim real precede ligeiramente o
  trim planejado, sem alterar áudio ou acrescentar padding. Node usa IO simulado;
  replays reais no contêiner seguem em qualificação.
- [QA da interface](../.local/piece-ui-qa-20261109/result-2026-11-09T14-29-08-411Z/qa.json)
  aprovado em 390/1440 px, com MP4 sintético 720×1280: versões, cinco
  confirmações, download por hash e conflito de versão; sem overflow/erro JS ou
  rede externa. API simulada, fontes de sistema e reprodução mutada; não é
  jornada com backend, aceite de áudio ou qualidade criativa. Alteração textual
  posterior distingue versão atual de alternativa, sem presumir que a versão
  selecionada seja sempre a mais nova; conferência textual dirigida pendente.
- Sem novas APIs pagas ou ativação para clientes. A integração e o CI da nova
  árvore ainda não estão concluídos. O CI registrado abaixo continua evidência
  da árvore anterior; resultados dirigidos não substituem sua nova execução.

## 09/11/2026 — preferência por B registrada; etapa 3 concluída no recorte

- Titular respondeu “B ficou melhor.” na entrevista de motion/narrativa do
  Giz, `call_3e1d59720b1b4daabd16fcb8cfd27982`, item 0. Novo registro privado
  exclusivo/somente leitura `human-feedback.json`, SHA-256
  `cdfabf43a8b4378eddb4cb1cdcde9dee55a31941a3f51bdd834338d3ee47f924`.
  Hashes de A/B, relatório e summary conferidos e vinculados; vídeos, crítica,
  relatório e estado automático histórico não foram alterados.
- Etapa 3 concluída no recorte de legibilidade 1c + refinamento guiado Giz.
  Preferência humana não equivale a aceite isolado de áudio, todo critério,
  todos os formatos, economia geral ou publicação. Custos e autorizações
  históricas continuam separados. [Resultado](evals/ensaio-refinamento-motion-giz-2026-11-09.md).
- Próximo trabalho já autorizado: implementar Reel integrado (4), depois demais
  formatos (5). Integração não está concluída. Estado vigente simplificado nos
  documentos centrais e índices; histórico/evidências preservados.
- Resposta operacional “Sim, posso manter o Mac acordado”, entrevista
  `call_9cd4f8a76acd4c8c81f68ace7f4918e1`, item 0, não demanda repetir o CI já
  concluído. Esta atualização não executou API, render ou suíte novamente.

## 09/11/2026 — CI concluído e testes reais de mídia completados

- `make ci` exit 0: 5.043 testes aprovados e dois pulados por FFmpeg/FFprobe fora
  do PATH. Esses mesmos dois testes reais de MP4 passaram separadamente em
  4,97 s após ajustar só o PATH privado para FFmpeg 9.0/FFprobe 4.4.8; nenhuma
  alteração de teste ou produção. [Resultado final](../.local/ci-20261108/ci-final-result.json).
- Cobertura app 100%: 17.229/17.229 linhas e 4.726/4.726 branches. Passaram
  363 Python motion, três Node áudio e 62 Node renderer, este último com 100%
  de linhas/branches/funções. Ruff/formatação e mypy 272 módulos app mais oito
  scripts aprovados. Os recortes anteriores não se somam a esta suíte.
- 735 arquivos app/migrations e 29 do laboratório iguais aos snapshots.
  69 amostras de relógio sem sinal de repouso; diferença total −0,048 s em
  1.114,6 s. Logs sem credenciais e falhas anteriores preservados como histórico;
  a disponibilidade do Mac não bloqueia mais esta execução concluída.
- `fsync`, `synchronous_commit` e `full_page_writes` desligados somente no
  PostgreSQL descartável do CI. Esta prova não qualifica perda de energia ou
  recuperação do servidor e não muda os requisitos/configuração de produção.
- Pendência técnica de CI encerrada nos documentos vigentes. A etapa 3 aguarda
  a entrevista humana já enviada sobre o Giz; nenhuma integração foi iniciada.

## 09/11/2026 — QA Giz aprovado e entrevista humana enviada

- QA real em 390/1440 px, modos cego/identificado, oito reproduções mutadas
  completas de 11,2 s, sete links por vista com HEAD 200. Sem overflow, erro
  JavaScript/console/HTTP ou rede externa; três leituras locais `ERR_ABORTED`
  registradas separadamente, com todos os players chegando ao fim.
- 248 arquivos conservaram hashes e 12 screenshots foram arquivados. QA SHA-256
  `1d6d7f33acfca8a9d9619eeec451683dd8f875b04655f7507281b00e982747d3`;
  relatório SHA-256 `753721817bfd70de7f8f70e83f19ee9aa1991b35ff7fd2a2668531a2b34c63ec`.
  Tentativa anterior falhou com EPERM antes do navegador e foi preservada;
  seguinte execução local passou com script inalterado. Sem API ou reparo novo.
- Relatório aberto no navegador, vistas inspecionadas e entrevista humana
  enviada com link explícito. Resposta/aceite pendentes; QA mutado não comprova
  escuta, qualidade criativa ou aprovação de integração. [Resultado](evals/ensaio-refinamento-motion-giz-2026-11-09.md).
- CI da aplicação continua em execução, com 587 testes aprovados sem falhas no
  checkpoint, sem aprovação integral presumida.

## 09/11/2026 — refinamento Giz concluído, comparação humana pendente

- [Ensaio real](evals/ensaio-refinamento-motion-giz-2026-11-09.md) terminou
  `completed_human_pending`: duas chamadas HTTP 200, sem retry, incerteza ou
  reparo visual manual. Crítica prefere v1, três requisitos `met`, seis critérios
  `pass`, áudio `uncertain`, zero achados. QA do relatório em execução; titular
  ainda não viu nem aprovou A/B. Não é conclusão automática da etapa 3.
- Amostras mostram verde → creme → verde na área editorial, janela em arco e
  estados intermediários nas transições 2,582–3,182 s e 8,053–8,753 s. Leiteira,
  fio de leite e xícara reconhecíveis; arco recorta um pouco mais a extremidade
  da mão. Quadros não comprovam movimento completo, fluidez ou escuta.
- Inspeções locais de código/artefato registradas; HTML byte a byte igual,
  dois avisos MIT, textos, assets e fontes conferidos. V1 final SHA-256
  `9c2bb1708aea9dfc708ad98c2c44372d7bca5b18c2269d9fd9652910cf26c32e`;
  176 pacotes AAC, tempos e PCM iguais ao baseline, com MP4 bruto preservado.
- Incremental US$ 0,6482575; histórico US$ 0,2203975; subtotal de APIs
  US$ 0,8686550. Comparação excedeu reserva em US$ 0,0138475: comprometimento
  US$ 1,0138475, dentro do teto US$ 1,25. Subtotal medido 483,872 s exclui
  preparo/qualificação/inspeções/intervalos; não é fatura, COGS ou SLA.
- Refinamento com feedback e seis quadros posteriores de Intensa; não prova
  descoberta autônoma de erro do briefing original. Históricos 1c/trio intactos.
- Novo CI da aplicação em execução, com 451 testes aprovados e relógios alinhados
  no checkpoint; ainda sem aprovação integral ou causa geral das falhas anteriores.

## 09/11/2026 — orçamento Giz autorizado e primeiro refinamento iniciado

- Titular respondeu “Autorizar até US$ 1,25 para a prova Giz”, entrevista
  `call_d3ff68b65d724ed392cee307e73bdf9c`, item 0. Registro privado de autorização
  SHA-256 `1705ce1c3078f640846049f797649684319be9a7c287fecaaf7f58307cc008c6`,
  vinculado ao plano, qualificação intacta e pedido inicial; plano proposto
  histórico preservado. Máximo de duas chamadas, sem retry ou transferência
  de orçamento anterior.
- Primeira chamada de refinamento iniciada, ainda sem resultado. A segunda
  depende de inspeção local de código, artefato e áudio; essas verificações
  não são outra aprovação intermediária do titular. Ganho criativo não presumido.
- CI da aplicação não passou: após 785 aprovações, falha em recibo durante
  diferença de cerca de 11 h entre relógios de parede e monotônico; módulo
  isolado passou em dois testes. A nova execução falhou com `Invalid access
  token` após 75 aprovações/56,81 s. Investigação em andamento, sem mudança de
  produção nesta frente e sem causa final atribuída à nova falha.
- Resultados do laboratório e ensaios anteriores preservados; Reel integrado
  e demais formatos continuam dependendo da prova criativa e validação técnica.

## 08/11/2026 — Giz qualificado e orçamento concreto aguardando autorização

- Protótipo e contrato de avaliação por requisitos implementados. Passaram 160
  testes de Giz/contratos/relatório/legado e 66 declarativos (57 mais nove casos
  de bloqueio de caminhos indevidos). Executor/transporte genéricos impedem
  contornar as guardas próprias de Giz/1c. Sidecar real, tempos de referências
  e proveniência bruto/remuxado corrigidos; `make types` inclui oito módulos.
- Replay real qualificado no run `1c758136-7530-43d8-96b7-39e4b0e44888`:
  MP4 bruto byte a byte igual ao original; remux com todos os 336 quadros RGB24,
  tempos e AAC/PCM/tempos preservados. Qualificação SHA-256
  `c899ac2d7f84c6328599a10adb4dc6d4db42218748c7edd1d9df926162517e69`;
  código usado arquivado em 14 arquivos. Baseline reproduzido não prova ganho.
- [Plano Giz](evals/plano-refinamento-motion-giz-2026-11-08.md) propõe até duas
  chamadas/US$ 1,25 de admissão, com reservas US$ 0,75/US$ 0,25 e folga US$ 0,25.
  Pedido inicial: 32 imagens/19.738.876 bytes; comparação prevista: 52 imagens,
  corpo exato só após B, limite 45 MB sem truncar evidências. Mesmo provedor/
  modelo, reasoning high, store=false, sem retry e sem transferir tetos antigos.
- Entrevista de orçamento enviada e pendente; nenhuma nova API paga. Antes da
  comparação, inspeções locais de código/artefato e prova do áudio, sem nova
  aprovação intermediária do titular. HTML livre não prova fatos/textos pelo
  schema. Históricos preservados, sem alterar suas autorizações/artefatos.
- Conferência final do laboratório aprovada: 363 testes Python motion em
  101,60 s, três Node de áudio, lint/formatação e mypy de 272 módulos app mais
  oito scripts. Os 29 arquivos conferidos antes/depois permaneceram idênticos;
  evidência em `.local/ci-20261108/lab-final-checks-result.json`. Recortes de
  testes anteriores não devem ser somados à suíte final.
- CI da aplicação ainda em execução: checkpoint 429/797 integrações sem falhas,
  com 4.248 unitários posteriores pendentes. Sem aprovação integral ou calibração
  criativa presumida.

## 08/11/2026 — plano e pacote de refinamento do Giz preparados

- [Plano específico](evals/plano-refinamento-motion-giz-2026-11-08.md) e pacote
  privado concluídos: 70 arquivos, sendo 68 inventariados (14,44 MB), mais
  manifesto/digest. Manifesto SHA-256
  `486f5a2467b704cb488416fccbd6b72d639aadea5fcbfa3df073d3fff03f7d0d`.
  Contexto original, feedback posterior e referências novas ficam separados.
- Percurso proposto de até duas chamadas: refinamento pelo feedback já conhecido
  e avaliação comparativa. Não repetir o feedback em uma crítica paga inicial.
  Orçamento ainda não finalizado/autorizado; nenhum render ou API novo.
- Protótipo privado em implementação. O novo contrato deverá confrontar mudança
  de tema, transformação da janela e função narrativa, separando presença de
  movimento de atendimento criativo. HTML/JS livre não assegura fatos/textos
  imutáveis por schema; invariância de áudio depende de prova real futura.
  Replay, qualificação e orçamento concreto continuam pendentes.
- O CI da aplicação permanece em execução: checkpoint de 199 testes sem falhas,
  com os quatro de locks aprovados. Esse avanço parcial não é aprovação do CI.

## 08/11/2026 — comprovar melhora do motion antes da integração

- O titular escolheu “Comprovar melhora do motion primeiro (recomendado)”.
  A prova criativa continua sendo condição anterior à integração do Reel;
  a melhora de legibilidade do 1c permanece reconhecida, com alcance limitado.
- Giz (`15adf19d`, lote `e2bbd3aa`), avaliado anteriormente abaixo de Intensa,
  é candidato em análise. A auditoria não encontrou violação inequívoca do
  briefing original: motion/desenho existem; tema e janela contínua vieram
  no feedback posterior. A prova deverá declarar refinamento com contexto
  adicional, sem atribuir a melhoria à descoberta de erro original.
- Preparar plano, pacote e contrato antes da entrevista de orçamento.
  Nenhuma API/renderização nova ou degradação artificial foi executada;
  orçamento novo ainda não autorizado. Resultados e custos anteriores preservados.

## 08/11/2026 — limitações visíveis e significado de adequate no relatório

- O gerador agora apresenta `limitations[]` com escape de HTML e explica
  `adequate` como ausência de outro defeito acionável nas evidências observadas.
  Encerramento automático do ciclo é distinguido de aceite criativo; respostas
  e classificações originais não foram reescritas.
- Passaram 15 testes do relatório, Ruff e mypy. Somente o HTML 1c foi regenerado;
  vídeos, críticas e summary permanecem intactos. Original conservado como
  `report-before-limitations.html`, SHA-256
  `8a93ab0561adf4300df3e559ee3f0a3c6bb230dc10dcc41877e7f06be473bc4e`.
  Novo HTML SHA-256 `d532a425c861e3ffc0766116c7ceb96020e2628739e08689bd2ce439bf3b91ce`.
- Código/testes/manifesto da revisão preservados em
  `report-revisions/2026-11-08-limitations`; snapshot original mantido. Novo QA
  dirigido aprovado em 390/1440 px, modos cego/identificado, limites somente no
  identificado, dois players e sete links; sem overflow, erro JavaScript ou
  rede externa. Ledger/manifesto/summary/MP4s conferidos contra QA anterior,
  críticas contra ledger; HTML e QA anteriores conservados. Sem API ou custo novo.
- A lacuna da rubrica continua: o próximo contrato deve separar movimento
  observado de atendimento criativo ao pedido. Essa alteração ainda não foi
  implementada ou calibrada; a correção de apresentação não a substitui.
- Naquele momento, entrevista de alinhamento enviada e pendente: comprovar melhora real de motion/
  narrativa antes da integração ou integrar o caminho Intensa/Dog/Luma com
  avaliação criativa humana. Candidatos históricos apenas em análise de leitura,
  sem degradação artificial, render ou API. Não há nova rodada autorizada.



## 08/11/2026 — feedback humano confirmou legibilidade e questionou motion

- Titular respondeu: “sim. o B tem os titulos e legendas bem melhor. mas o que é
  isso. seria um story? era para ter motion? porque é só um video gravado pelo
  cliente com legenda e titulo em cima? o que ele deveria ter?”. [Registro integral](evals/ensaio-revisao-reel-1c-2026-11-08.md).
- Melhora de títulos/legendas reconhecida, sem aceite global, aprovação do áudio
  ou de motion. Conferido o contexto original: `reel`, com cortes, transições,
  motion graphics e legendas; vídeo ilustrativo licenciado com voz sintética,
  não material de cliente real.
- A peça histórica tem pequenos ajustes de enquadramento/fades. O ensaio reparou
  legibilidade, mas o `pass` automático em movimento não comprova acabamento
  criativo. Registrada a lacuna de avaliação; Intensa/Dog/Luma continuam como
  referências, e 1c não vira padrão de produto nem libera integração.
- Atualizado o índice de validação com estado vigente e sequência de sete
  processos, preservando resultados históricos e orçamentos separados. CI
  integral continua em execução; nenhuma nova API, verba ou publicação.



## 08/11/2026 — módulo de concorrência aprovado, novo CI integral em execução

- O módulo final de concorrência passou em quatro testes, em 93,61 s, após
  ajuste da preparação e detecção de saída antecipada das tarefas. Timeouts
  do domínio e fases de bloqueio foram preservados.
- Novo CI integral iniciado, ainda sem resultado ou aprovação presumida. O
  snapshot anterior à execução registra 735 arquivos de `app`/`migrations`,
  SHA-256 `b4ecde70bc620ab7f2821e603191f6fc3220a9d7f4091bf8989bfa237417843f`.
  Nesse recorte, só `test_destination_lock_proof.py` mudou desde a tentativa
  anterior desta retomada; código de produção e migrations permanecem intactos.
- A entrevista humana do 1c segue pendente. Não houve novo orçamento ou chamada
  de API nesta validação; custos e resultados dos ensaios permanecem iguais.

## 08/11/2026 — relatório 1c validado e avaliação humana solicitada

- QA final do relatório 1c passou em 390/1440 px, nos modos cego/identificado:
  dois players 720×1280/11,2 s, oito reproduções completas mutadas, sete links,
  zero overflow, erro JavaScript ou rede externa. Hashes dos vídeos preservados.
  `report-qa/qa.json` e 14 PNGs conservam as provas; cancelamentos locais de seek
  foram registrados sem erro de mídia. Reprodução mutada não é escuta humana.
- Link e entrevista enviados ao titular para comparar A/original e B/corrigida:
  avaliar legibilidade e eventual regressão. Resposta pendente; não há aceite
  humano, integração ou conclusão da etapa 3 por causa desse QA.
- Nos três testes de concorrência, espera preparatória unificada em 60 s e
  saída antecipada da tarefa detectada após reproduzir a falha de barreira de
  preparação. Timeouts do negócio e fases de bloqueio mantêm os valores
  originais. Validação dirigida e CI integral ainda pendentes; nenhum teste
  excluído ou aprovação presumida.

## 08/11/2026 — ciclo 1c concluído, preferência automática pela v1

- Run `3a52c376-e8ea-4bea-b997-94ba59c628de` terminou `completed_human_pending`:
  três chamadas HTTP 200, sem retry ou operações incertas. Crítica inicial
  identificou um defeito `major` de legibilidade; correção validada/renderizada;
  crítica final `adequate`, sem achados e com preferência por v1. Seis critérios
  `pass`, áudio `uncertain`; julgamento humano continua pendente.
- V1 SHA-256 `5305dfda85284fd9a762320dc6e8fe6e0c95cbd20acbea3810fab2f030013eca`.
  AAC/PCM/tempos conferem com o baseline. Resultado executado sem ajuste visual
  manual; artefatos e versões conservados. [Comparação e evidências](evals/ensaio-revisao-reel-1c-2026-11-08.md).
- Crítica final: US$ 0,194605 estimados. Ciclo novo: US$ 0,527685, com US$ 1,25
  em reservas; histórico US$ 0,106892; subtotal de APIs US$ 0,634577, sem fatura
  ou COGS completo. Orçamento e custos de Intensa/Dog/Luma permanecem separados,
  incluindo a operação incerta de Intensa.
- Tempos observados: APIs 154,561 s, render/evidências 151,928 s; subtotal
  306,489 s exclui setup, preflight, qualificação, intervalos e trabalho humano.
  Não é duração total da retomada nem SLA de produto.
- Snapshot privado `qualified-code` conserva 11 arquivos (dez ligados à
  qualificação e o gerador do relatório), com manifesto e hashes conferidos.
  Relatório SHA-256 `8a93ab0561adf4300df3e559ee3f0a3c6bb230dc10dcc41877e7f06be473bc4e`.
  Isso não constitui backup remoto/restauração homologada.
- QA final do relatório HTML em andamento; avaliação humana e CI integral
  pendentes. Após reproduzir o timeout, o teste estrutural de concorrência está
  em correção. Esta prova específica de reparação não encerra a etapa 3 nem
  demonstra ganho criativo ou retorno financeiro geral para liberar integração.

## 08/11/2026 — crítico identificou o defeito histórico do 1c

- Crítica real da v0, operação `f48e3377-c84b-474d-92b1-315edc39972e`, retornou
  `needs_correction`: um achado `major` de legibilidade (`i01`) em títulos,
  legendas e convite pequenos, fundamentado em seis quadros do vídeo.
- Estimativa conhecida da crítica: US$ 0,124605. A correção, operação
  `b3205955-fdee-493f-943a-28035efda6f2`, retornou e passou na validação contratual,
  com estimativa de US$ 0,208475; subtotal conhecido do 1c US$ 0,333080.
- A candidata amplia os três títulos para 48 px e as quatro legendas para
  32 px, ajustando caixas/espaçamento e preservando fatos, textos, materiais,
  plano de áudio, cortes e intervalos. Render v1 em execução, ainda sem crítica
  final. Validade contratual não é comprovação do resultado visual. Custo total,
  comparação e julgamento humano continuam pendentes.

## 08/11/2026 — qualificação 1c aprovada e execução paga autorizada

- A segunda qualificação completa do run `3a52c376-e8ea-4bea-b997-94ba59c628de`
  passou: recompilação/render da direção original, 336 quadros RGB24 e tempos
  iguais, AAC/PCM preservados. Remux SHA-256 `7e07d6470d414082e821b58b9da03f00f89d3f02b4a99eb35e08441621422bd4`.
  `qualification.json` tem SHA-256 `21d7f2da63889674eb4b607523be3287a3d1f45459ddb746fa545d7154eabd78`.
  A primeira tentativa local falha e o preflight intermediário foram conservados.
- O titular autorizou em entrevista própria US$ 1,25 para até três chamadas e
  envio à OpenAI. `authorization.json` liga resposta/pergunta, plano, primeiro
  pedido e qualificação. Primeiro pedido coincide com o hash preparado.
- Execução `--execute --budget-usd 1.25` iniciada; está em andamento, sem resultado
  ainda. Não há conclusão da comparação, ganho ou avaliação humana. CI geral
  continua em diagnóstico após o timeout, separado desta qualificação.
  [Plano e limites](evals/plano-revisao-reel-1c-2026-11-08.md).

## 08/11/2026 — preflight real de mídia 1c e segunda qualificação em execução

- Ponte declarativa implementada; passaram 146 testes locais (57 da
  orquestração e 89 da ponte), Ruff e mypy estrito. O pacote privado conserva
  69 arquivos e as dez normalizações históricas; a origem não é HTML/JS.
- A primeira qualificação do run `3a52c376-e8ea-4bea-b997-94ba59c628de` parou
  somente na interpretação dos metadados FFprobe 4.4.8 (`size` textual e
  `pkt_pts`). Artefatos preservados em `qualification-attempt-1-failed`;
  nenhuma API ou cobrança nessa falha local. O leitor foi corrigido com
  validação estrita, sem suprimir a prova de igualdade.
- Preflight real em `media-preflight-ffprobe-4.4.8/result.json` passou sobre
  mídia já renderizada: MP4 arquivado byte a byte igual ao original; remux
  muda o empacotamento/hash, conservando 526 pacotes AAC, PCM/tempos e
  336 quadros RGB24/tempos. [Evidências e limites](evals/plano-revisao-reel-1c-2026-11-08.md).
- Segunda qualificação completa em execução; preflight não equivale a
  qualificação integral ou admissão de efeito pago. Até três chamadas/US$ 1,25
  ainda não enviados para aceite nem autorizados. Etapa 3 continua aberta.
- CI geral parou após 131 testes aprovados, em `TimeoutError` no caso
  `test_destination_lock_timeout_does_not_record_delivery`, após 26 min 48 s.
  Investigação e repetição dirigida do módulo pendentes; sem causa comprovada,
  alteração de timeout ou testes pulados. Aprovação integral continua pendente.

## 08/11/2026 — custo histórico completo das APIs do Reel 1c

- Pacote privado ampliado de 56 para 69 arquivos, com manifesto anterior
  preservado. Auditoria, pedidos/respostas e custo da tentativa 1b rejeitada
  conferidos por hash antes de preparar a nova execução.
- Subtotal histórico estimado de US$ 0,106892: Jev 1b rejeitado, Jev 1c,
  transcrição e direção do Reel. Não inclui outros formatos, trabalho ou
  infraestrutura, nem constitui fatura. O relatório identifica o subtotal das
  APIs registradas para não apresentá-lo como COGS completo. Nenhuma nova API.

## 08/11/2026 — escolha do caso 1c e conferência do relatório

- Titular escolheu em entrevista testar a correção do Reel antigo com defeito
  conhecido. [Plano 1c](evals/plano-revisao-reel-1c-2026-11-08.md) e pacote privado
  de 56 arquivos preservam a montagem inicial com tipografia pequena, dez
  normalizações históricas, contexto, fontes e custos. A direção é declarativa;
  a ponte contratual está em implementação, sem tratar a origem como HTML/JS.
- Até três chamadas/US$ 1,25 propostos, ainda sem autorização financeira. Nenhum
  novo efeito pago além das críticas Dog/Luma. Falha de unidades já corrigida
  na geração atual; o ensaio avalia reparação histórica, não ganho criativo amplo.
- Relatório do run `4338880a-10f2-48a7-96cd-54138f87dbdd` corrigido para caminhos
  longos e regenerado sem mudar vídeos, críticas ou ledger. Navegador a
  390/1440 px, modos cego/identificado: três players, sem overflow, erro JavaScript
  ou rede externa. A validação do relatório não é revisão criativa dos vídeos.
- CI da aplicação em execução após ajustes de infraestrutura local; resultado
  integral ainda pendente. Os 107 testes Python de motion já registrados são
  uma validação dirigida e não substituem esse CI.

## 08/11/2026 — críticas válidas de Dog/Luma, prova comparativa ainda aberta

- Corrigida a tipagem do caminho de continuação independente. O alvo `types`
  inclui os três módulos de revisão; testes de evidência resolvem ferramentas
  por configuração, PATH ou diretório local persistente, e o CI Linux instala
  FFmpeg explicitamente. Binários originais recuperados com hashes conferidos;
  os caminhos temporários históricos apontam para as cópias preservadas.
- Passaram 107 testes Python de motion e o preflight dos três casos. A verificação
  de acesso ao modelo retornou HTTP 200. O CI integral da árvore atual está em
  preparação; os resultados de 06/11 abaixo não são reaproveitados como prova.
- Run `4338880a-10f2-48a7-96cd-54138f87dbdd` concluiu Dog/Luma com contexto criativo
  v2: críticas `adequate`, sem achados acionáveis nem versão corrigida. Intensa
  permaneceu bloqueada pela operação `2b9fa3ad-c4c1-4bd1-8490-daf573fbf339`, sem retry
  ou liberação de reserva. Estado final: `completed_partial_human_pending`.
- Duas novas chamadas, US$ 0,175165 estimados. Revisão acumulada: seis tentativas,
  US$ 0,427215 conhecidos e US$ 1,50 em reservas; custo da tentativa incerta ainda
  desconhecido. O teto de US$ 6,75 não foi esgotado; estimativa não é fatura.
- A etapa 3 permanece aberta: nenhuma comparação original/corrigida, ganho
  demonstrado ou avaliação humana concluída. Caso histórico com defeito está
  em seleção para proposta de novo escopo e orçamento antes de novos efeitos;
  integração do Reel e etapa 5 continuam dependendo da prova. [Resultado](evals/ensaio-ciclo-revisao-motion-2026-11-06.md).

## 08/11/2026 — alinhamento do roteiro e das decisões do piloto

- Roteiro de sete processos alinhado ao texto recuperado pelo titular. Retomada
  autorizada: documentação e pendências técnicas → prova comparativa da etapa 3
  → Reel integrado após avaliação humana → demais formatos da etapa 5.
- Registradas as respostas já dadas: autoatendimento com cobrança e ausência de
  participantes reais definidos. Os quatro cenários fictícios permanecem casos
  de validação, sem assumir recrutamento, preço ou franquia final.
- Corrigida a condição de piloto: WhatsApp oficial pertence à jornada real;
  publicação Instagram permanece posterior. F07/F08/billing distinguem C08/C09
  já entregues no recorte visual da extensão ainda pendente para motion e legado.
- O CI de 06/11 foi identificado como evidência daquela árvore. Tipagem e
  ferramentas de mídia estão em correção na retomada; a continuação independente
  está preparada, sem novo efeito por esta alteração documental. Prova criativa,
  CI da árvore atual, integração e operação comercial permanecem pendentes.
- Validação documental: conferência de links locais e consistência entre roteiro,
  PROJECT, SDD, fase ativa e decisões. Não houve execução de API ou mudança de
  runtime nesta atualização de documentos.

## 07/11/2026 — solicitação de avanço e entrevista

- Titular confirmou etapa 7 como preparar o piloto e operação comercial após a
  frente atual. O [roteiro consolidado](design/execucao-ate-etapa-7-2026-11-07.md)
  é nova decomposição operacional, não citação dos nomes das etapas 5/6 anteriores.
  Naquele momento, a entrevista sobre participantes e modalidade aguardava
  respostas; o registro de 08/11 acima incorpora as respostas recebidas.
- Continuação offline por caso independente preparada e testada, com Intensa
  bloqueada e reservas cumulativas. Integração e CI da nova árvore pendentes;
  sem presumir conclusão da comparação ou início de cobrança, publicação,
  deploy, concessão automática de patrocínio ou liberação comercial.

## 06/11/2026 — continuação interrompida por resultado incerto

- A primeira crítica da continuação parou com `transport_or_recording_failed`,
  sem resposta salva. Operação `2b9fa3ad-c4c1-4bd1-8490-daf573fbf339` e
  reserva preservadas; não houve retry, crítica v2 nem peça derivada.
- No conjunto, quatro chamadas; estimativa conhecida US$ 0,2520500 das três
  críticas anteriores, custo da última desconhecido e reservas US$ 1,00. O teto
  autorizado não foi esgotado, mas não prova o custo nem libera reenvio incerto.
  Comparação real, ganho de qualidade e avaliação humana permanecem pendentes.
  [Relatório parcial](evals/ensaio-ciclo-revisao-motion-2026-11-06.md).
- `make lint types motion-test` passou após os ajustes: Ruff/formatação, mypy
  em 272 módulos, 91 testes Python, três Node de áudio e 62 do renderer. O
  primeiro CI integral foi interrompido após duas falhas de integração; os
  dois casos passaram isoladamente. A segunda execução integral foi interrompida
  após um teste receber 401 em vez de 200; esse teste também passou isoladamente.
  A terceira foi interrompida para reiniciar com parada na primeira falha. A
  seguinte parou após 202 testes em resposta sem `error_code`; o caso passou
  isoladamente. Ao testar o módulo completo, outra prévia encontrou
  `PREVIEW_FACT_EXPIRED` porque a data local era 06/11 e UTC já era 07/11.
  O módulo passou com 41 testes em `TZ=UTC`, alinhando o processo ao ambiente
  CI Linux e às datas UTC; isso não estabelece a causa das falhas anteriores.
  Nova execução integral passou com `TZ=UTC`, `PYTEST_ADDOPTS=--maxfail=1` e
  `caffeinate -di` temporário, sem excluir testes: **5.045 testes Python da
  aplicação**, **100% de linhas e branches** (17.229 statements, 4.726 branches),
  Ruff/formatação e mypy em 272 módulos. Também passaram 91 testes Python de
  motion, três Node de áudio e 62 Node do renderer. PostgreSQL e Temporal eram
  descartáveis, com banco exclusivo `_test` e seis logins runtime restritos;
  `fsync`, `synchronous_commit` e `full_page_writes` foram desativados somente
  nesse banco de teste. O CI não qualifica o resultado criativo nem resolve a
  chamada externa incerta.

## 06/11/2026 — primeira crítica e revisão de contexto

- Três críticas reais retornaram `adequate`, sem correções; estimativa total
  US$ 0,2520500 e reservas US$ 0,75, sem confundir estimativa com fatura.
- Auditoria posterior detectou omissão de direção criativa, feedback, skill
  própria e instruções originais. A rodada demonstra apenas o funcionamento com
  contexto incompleto, sem comprovar qualidade, ausência de falhas ou ganho.
- [Continuação delimitada](evals/plano-ciclo-revisao-motion-2026-11-06.md)
  preparada offline: até nove chamadas/US$ 3,75 adicionais em reservas, dentro da autorização
  original; até uma correção por caso, somente quando justificada. A execução
  posterior interrompida está registrada acima; segue sem decisão humana.

## 06/11/2026 — contrato do ciclo de revisão de Reel preparado

- Registrada a prioridade de Python/API e os [critérios v1](design/ciclo-revisao-motion-2026-11-06.md):
  evidências do render, limites de observação, até duas correções, crítica por
  versão e avaliação humana sem presumir melhora.
- Preparado [plano de comparação](evals/plano-ciclo-revisao-motion-2026-11-06.md)
  com baseline histórico e mesmo ponto de partida; CLI privado implementado.
  Clipe pessoal continua aguardando avaliação; Instagram permanece posterior.
- Reconciliados os resumos e índice com a integração local de referências e o
  escopo confirmado de vídeo, preservando marcos históricos. O titular autorizou
  até US$ 6,75 em reservas e 15 chamadas para Intensa/Dog/Luma, com envio de
  quadros/contexto/código à OpenAI; áudio técnico e escuta humana. O primeiro
  preflight offline detectou erro de cálculo no quadro final de Luma e foi
  interrompido; a correção passou em regressão para duração de 284/30 segundos.
  Não há comparação real,
  chamada paga ou nova homologação nesta preparação.

## 06/11/2026 — clipe pessoal gerado e áudio preservado

- Entregues [MP4 de 46,5s e comparação](evals/ensaio-clipe-musical-pessoal-2026-11-06.md),
  720×1280/30fps, 1.395 quadros, com formas e apoios licenciados de chuva/vitrola.
- Três chamadas autorizadas, estimativa US$ 0,51148, zero retries. Original ASR,
  correções por legendas, direção, revisão escrita e composição preservados.
- HTML/JS executados como recebidos; AAC copiado com payload/PCM/tempos iguais.
  Divergência do cabeçalho AAC foi validada por pacotes reais, sem novo render.
- Decodificação passou; 3 players/26 links em 390/1440 px, sem erro. Ensaios
  locais não qualificam produto/isolamento OS. Avaliação humana pendente;
  sem código de produção, gasto adicional ou repetição do CI integral.

## 06/11/2026 — preparação local do clipe pessoal

- Foco único definido pelo titular: edição do próprio vídeo musical de 46,5s.
  Fonte preservada; AAC, WAV e 12 quadros privados preparados.
- Modo pessoal separado, por consentimento/hash, com controles do browser
  preservados; smoke técnico de 1s/30 quadros e testes negativos passaram.
  Não é peça criativa nem qualificação de produção/isolamento no SO.
- Apoios realistas licenciados preparados; [plano](evals/plano-clipe-musical-pessoal-2026-11-06.md)
  de três chamadas com teto adicional US$ 1,60. Sem envio pessoal/API nova,
  mudança do produto ou execução de CI integral nesta preparação.
- Após preparação, titular autorizou três chamadas/envio pessoal até US$ 1,60.
  ASR recebido na operação `6f4fdd0c-ff03-4dfe-b55c-efc5d396a760`, estimativa
  US$ 0,0047; resposta original e correções semânticas por legenda preservadas
  separadamente. Direção/composição/MP4 ainda pendentes.

## 06/11/2026 — política de variedade musical confirmada

- IA escolhe conforme negócio/peça, varia entre pedidos e pode repetir para
  continuidade de séries/campanhas. Não exige música inédita em toda peça.
- Decisão e resposta da entrevista preservadas; seleção/histórico e validação
  ainda dependem da implementação. Sem mudança de código/peças, nova chamada
  paga ou execução de testes/CI nesta atualização documental.

## 06/11/2026 — feedback positivo do step 1 e limite da seleção musical

- Titular gostou bastante de Dog/Luma e confirmou nível da Intensa nos dois
  casos curtos; apontou a mesma música como possível problema.
- Auditoria confirmou uma única trilha obrigatória e mesmo hash nos dois
  pacotes. Variação de mix não prova seleção musical entre alternativas.
  [Feedback e próxima prova](evals/ensaio-motion-outros-negocios-2026-11-06.md).
- Registrar alternativas licenciadas e escolha contextual/escuta como pendência
  antes da integração; regra de repetição entre pedidos ainda não definida.
- Atualização documental e feedback privado; sem alterar peças/código, iniciar
  novas chamadas pagas ou repetir testes/CI.

## 06/11/2026 — Reels de Dog/Luma disponíveis para avaliação

- Entregues os dois MP4s e comparação com Intensa/Cartaz, com kits próprios,
  inversões de tema e transformação do enquadramento. [Resultado](evals/ensaio-motion-outros-negocios-2026-11-06.md).
- Duas chamadas autorizadas, estimativa US$ 0,5906725. Dog foi recusado pelo
  mixer por IDs de arquivos em vez de aliases; tradução estrita de cinco strings
  e render offline preservaram a resposta paga e toda a animação original.
- HTML/JS recebidos e executados idênticos, sem ajuste visual manual; Luma sem
  adaptação. Decodificação passou; quatro players e 22 links conferidos em
  Chromium com sandbox, 390/1440 px. Áudio medido; sem nova escuta perceptiva.
- Não houve retry pago, mudança de executor/produto ou repetição de CI integral.
  Qualidade humana dos dois novos negócios e etapas seguintes permanecem abertas.

## 06/11/2026 — step 1 preparado para outros negócios

- Titular confirmou marca/experiência sem preços para Dog/Luma. Dois cenários
  congelados com kits/skill/fontes reais, seis quadros do material e quatro da
  Intensa; sem ASR/TTS, intenção manual explicitada. [Plano](evals/plano-motion-outros-negocios-2026-11-06.md).
- Originais preservados; proxies técnicos sem áudio/cortes/crop facilitam render.
  Decisão de direitos pontual registrada, corrigindo cautela anterior excessiva
  sobre Pexels/inferência, sem apagar histórico ou afirmar liberação irrestrita.
- Preflight dos dois casos passou. Duas chamadas/US$ 1,50 adicionais propostos;
  sem envio pago, mudança no executor/produto ou repetição de CI nesta preparação.
- Após preparação, titular autorizou duas chamadas/envio dos pacotes até
  US$ 1,50 adicionais; lote `04e48db9-1313-4a52-a188-7a151a9d0e80` iniciado,
  sem retry automático ou resultado presumido.

## 06/11/2026 — diversidade entregue parcialmente e preferência pela Intensa

- Duas peças novas e comparação com v2/Intensa disponíveis; Papel terminou com
  falha de transporte/gravação, resultado/custo incertos, sem resposta salva ou
  retry. [Resultado](evals/ensaio-motion-diversidade-2026-11-06.md).
- Cartaz e Giz usam funções concretas da biblioteca. Código recebido/executado
  idêntico por hash, sem ajuste manual; MP4s 11,2 s, 720×1280, H.264/AAC.
  Quatro players/26 links conferidos em Chromium com sandbox, 390/1440 px.
- Subtotal conhecido estimado US$ 0,3751375; total desconhecido por Papel,
  com reserva preservada. Três chamadas iniciadas sob teto US$ 2,25, zero retries.
- Titular gostou do Cartaz, menos do Giz por tema/enquadramento; declarou
  Intensa a melhor até agora. Próximo passo são outros negócios, depois
  story/carrossel; voz natural em teste separado. Registro para integração
  atualizado. CI integral não repetido nesta rodada de geração.

## 06/11/2026 — registro criativo e preparação da diversidade

- Registrado feedback positivo da intensa e sequência solicitada: estilos,
  outros negócios, story, carrossel e integração. Criado
  [índice de evidências e transferência](evals/motion-registro-de-validacao.md).
- Preparados cartaz tipográfico, giz e papel com código/fichas MIT, skill própria
  de Reel e mesmos fatos/gravação. [Plano](evals/plano-motion-diversidade-2026-11-06.md).
- Novo CLI/Make para lote com até três cenários, dois trabalhadores, render
  serializado, reserva agregada, preservação de incerto e relatório comparativo.
  Limite de deduplicação entre comandos explicitado; não é runner de produção.
- Preflight e 40 testes Python/três Node offline aprovados; Ruff/mypy do lote
  aprovados. Sem chamada paga ou repetição de CI integral nesta preparação.
- Após preparação, titular autorizou três chamadas/envio do pacote, com teto
  adicional US$ 2,25. Autorização privada vinculada aos três hashes; lote
  `e2bbd3aa-e405-4411-9d56-82752537bc73` iniciado, sem refação automática.
- Titular escolheu vídeos ilustrativos licenciados para os demais negócios;
  inventário privado preserva origem e direitos. Verificar uso no provedor antes
  de enviar. Backup remoto, dependências e integração seguem pendentes.

## 06/11/2026 — exploração intensa de motion concluída

- Após autorização, uma chamada gerou [MP4 intenso e comparação](evals/ensaio-motion-intenso-2026-11-06.md)
  com v2 mínimo e última variante. Estimativa US$ 0,3086025; sem retry ou ajuste
  manual da composição recebida.
- Verificados código/quadros: inversões verde–creme–verde, 42 arcos em ondas,
  letras com movimento de linha, forma protagonista e janela contínua.
- MP4 11,2 s, H.264/AAC; decodificação e links locais passaram. Áudio medido,
  sem escuta perceptiva nova. Qualidade aguarda avaliação final do titular;
  sem alteração do executor/produto ou repetição do CI integral nesta variante.

## 06/11/2026 — feedback da rodada com biblioteca e exploração de intensidade

- Titular gostou um pouco mais da peça `276486e3`, mas ainda prefere o v2;
  registro preserva essa avaliação sem convertê-la em rejeição.
- Pedido de uma versão “exagerada”, com motion mais robusta, e feedback sobre
  verde/creme, letras invertidas e ponto orientam o [próximo ensaio](evals/plano-motion-intenso-2026-11-06.md).
  É exploração criativa, sem estilo universal ou renovação automática de verba.
- Atualização documental; nenhuma chamada, mudança de executor ou execução de
  CI nesta alteração. Histórico das rodadas anteriores preservado.

## 06/11/2026 — nova peça com biblioteca e demonstração em três vídeos

- Após autorização, uma chamada gerou composição com skill própria Reel e
  adaptações concretas de `showreel`, `app-de-motion` e `diagrama-azul-marinho`.
  Código renderizado sem ajuste manual; [MP4 e comparação](evals/ensaio-motion-biblioteca-2026-11-06.md).
- Relatório contém nova peça, v2 mínimo e rodada anterior, com players,
  downloads e trace/custo. Conferidos três arquivos de vídeo e 15 links locais.
- MP4 11,2 s, 720×1280, 30 fps, H.264/AAC; decodificação passou. Estimativa
  conservadora US$ 0,28714, não fatura, sem retry. Aceite criativo pendente.
- 27 testes offline/Ruff/mypy aprovados; CI integral não repetido nesta fatia.

## 06/11/2026 — cenário orientado pela biblioteca, v2 como piso

- Registrado esclarecimento do titular: não copiar o v2; buscar evolução própria
  e entregar comparação HTML como na rodada anterior.
- Preparado cenário com skill própria Reel por versão/hash, código de três
  candidatos selecionados após inspeção local e critérios de movimento. 21
  originais preservados com licenças/manifesto no repositório próprio, sem push.
- Report suporta comparações adicionais com hashes/snapshots, labels e downloads;
  27 testes offline, Ruff/mypy passaram. Make aponta para o novo cenário;
  preflight aprovado. [Plano](evals/plano-motion-biblioteca-2026-11-06.md).
- Após a preparação offline, titular autorizou uma chamada/envio do pacote,
  até US$ 0,75 adicionais. Operação `276486e3-f312-4c5c-aaa6-4975536b9fb3`
  iniciada; resultado pendente, sem refação automática.

## 06/11/2026 — feedback de qualidade do Reel novo

- Titular esclareceu que a peça não é ruim, mas o salto esperado não ocorreu;
  v2 continua preferido por janela horizontal/vertical contínua, suavidade e
  formas/pontos. Feedback preservado sem alterar a saída.
- Auditado uso parcial de biblioteca/skill externa, ausência das skills próprias
  no último request e escolhas explícitas que substituíram mecanismos do v2.
  [Diagnóstico](evals/ensaio-motion-comando-2026-11-06.md). Somente documentação;
  sem geração paga, mudança de código ou nova execução de CI.

## 06/11/2026 — Reel novo concluído após retomada autorizada

- Após reposição de créditos pelo titular, executado retry explícito com nova
  identidade; o 429 anterior e seus registros permaneceram intactos.
- Gerado [Reel novo](evals/ensaio-motion-comando-2026-11-06.md): 11,2 s,
  720×1280, 30 fps, H.264/AAC, com código HTML/JS idêntico ao recebido,
  sem intervenção visual ou correção manual. Composição adapta funções reais
  do motor `cartaz-risografia`; voz, música e dois cliques no mix.
- Custo conservador estimado desta geração US$ 0,3114475; não fatura.
  Decodificação passou; quadros/código conferidos, sem escuta perceptiva nova.
  Aceite criativo e comparação com o v2 continuam com o titular.
- Recuperação do CLI limitada a quota conhecida: 25 testes, Ruff/mypy aprovados;
  CI integral da aplicação não repetido. Resultado não conclui a feature integrada.

## 06/11/2026 — tentativa de gerar o Reel pelo comando único

- Executado o comando pago com a reserva restante de US$ 0,75 da rodada.
  Preflight passou; provedor devolveu 429 `credit_balance_exhausted` em 2,508 s,
  sem conteúdo/uso informado. Nenhum MP4 novo ou retry automático.
- Request, resposta, assets, direitos, identidade e reserva preservados.
  Entrevista de continuação apresentada; sem alteração de chave/modelo ou
  ampliação de orçamento. [Registro](evals/ensaio-motion-comando-2026-11-06.md).

## 06/11/2026 — recuperação explícita de rejeição por saldo

- CLI recebeu `--retry-rejected`, exigindo `--execute` e orçamento explícito
  para uma nova operação. Admite somente 429 de saldo comprovado pelo corpo e
  ledger, sem saída/uso; uso vazio só é aceito junto ao erro específico.
- UUID, reserva e marcador sucessor novos; hashes vinculam a rejeição anterior.
  Nenhum marcador, ledger, reserva ou custo antigo é removido ou reclassificado.
  Estados incertos, rate limit e respostas com uso/saída não são reenviados.
- 25 testes offline, Ruff e mypy strict passaram; nenhuma chamada real nos
  testes. [Recuperação](evals/como-executar-ensaio-motion.md#recuperação-explícita-de-saldo-insuficiente).

## 06/11/2026 — comando único para o ensaio de motion

- Titular escolheu gerar MP4 e avaliar só no final, dispensando cards/frames
  intermediários no ensaio rápido. [Uso](evals/como-executar-ensaio-motion.md).
- CLI local e alvo `make motion-eval` encadeiam cenário fixado, orçamento,
  resposta estruturada, render e comparação, preservando resposta bruta, custo
  e trace. Sem banco/Temporal ou habilitação de formatos no produto.
- Cenário inicial privado reutiliza os inputs fictícios, Jev/transcrição e
  bibliotecas da retomada. Provas offline não representam nova direção paga;
  validação e limitações registradas no guia operacional.
- Validação: 15 testes Python offline, três Node, Ruff e mypy strict passaram.
  A execução completa com resposta local reproduziu o MP4 WAAPI v2 por hash,
  com relatório e sete quadros. Nenhuma API paga ou CI integral nesta fatia;
  testes novos ligados ao alvo existente de CI, sem mudar o fluxo do produto.

## 06/11/2026 — primeira direção concluída; cards para aprovação

- Titular autorizou duas chamadas até US$ 1,50 adicionais e o envio do pacote
  local ao Responses. Duas rejeições anteriores da revisão automática ocorreram
  antes do processo, sem envio ou gasto.
- Chamada 1 retornou HTTP 200/completed em 236,653 s. Estimativa com cache:
  US$ 0,2397635, não fatura; reserva de US$ 0,75 preservada. Resposta bruta salva.
- Cinco cards capturados e vistos, junto a três quadros v2. HTML preservado;
  a primeira captura com diferença de 1 px foi corrigida ampliando o viewport,
  sem alterar a arte, com tentativas registradas. Nenhuma requisição inesperada.
- Aguardando aceite dos cards; segunda chamada não executada e nenhum vídeo
  novo. [Plano e arquivos](evals/plano-retomada-qualidade-motion-2026-11-06.md).

## 06/11/2026 — retomada criativa e fontes próprias selecionadas

- Registrado o [plano de retomada](evals/plano-retomada-qualidade-motion-2026-11-06.md):
  um Reel primeiro, mesma mídia/kit, referência v2 como patamar mínimo e código
  real de três projetos. Escolha automática coerente e intervenções rastreáveis;
  WhatsApp/Instagram fora da prova. Naquela preparação, nova chamada ainda era
  somente proposta, sem autorização.
- Importados 24 originais, em snapshot de 30 arquivos, no repositório local
  `meu-braco-direito-motion-sources`; hashes e verificador offline conferidos,
  avisos MIT e README/Git existentes preservados. Sem commit/push ou verificação
  da privacidade remota; não é espelho completo, backup ou pacote de dependências.
- Executor privado reproduziu o MP4 WAAPI anterior com hash idêntico na mesma
  configuração: prova local da base, sem nova criação ou conclusão do produto.
- CI da clarificação descritiva interrompido a pedido do titular, saída 143,
  sem resultado final. Baseline anterior de 5.044 Python/62 Node preservado;
  nenhuma nova execução de CI nesta atualização documental.

## 06/11/2026 — rejeição criativa e diagnóstico da regressão

- Titular rejeitou Reel/story/carrossel 1c; registrado feedback e mantidos vídeos,
  respostas e ledger. Página de comparação identifica a rejeição.
- Inputs enviados tinham referências vazias e não continham a direção concreta
  do Reel v2. A orientação expressiva anterior perdeu força na migração para
  fichas e contrato técnico. A direção do carrossel já prescrevia textos fixos
  e zooms de 2–3%; perícia comparativa em andamento, sem nova chamada.
- Rascunhos de normalização/admissão permanecem somente em `/private/tmp`, não
  aplicados. CI da correção descritiva foi interrompido a pedido do titular
  (saída 143), sem resultado final ou alegação de qualidade.

## 06/11/2026 — encerramento das chamadas 1c e clareza do contrato

- Após autorização específica, executadas as duas direções restantes. A revisão
  automática permitiu a chamada final com a rejeição do story explicitamente
  informada. Sete chamadas nesta continuação, sem retry; três direções rejeitadas
  localmente, com respostas/uso/reservas preservados.
- Story derivado com sete correções técnicas: MP4 720×1280, 11 s, 330 quadros,
  silencioso; decodificação e quadros verificados. Carrossel de três páginas
  1080×1350 de 6 s montado, com nove correções técnicas rastreadas, sem nova
  chamada; todos decodificados. Página local reúne peças, referência e traces.
- Estimativa global US$ 0,263073 incluindo 1b; reservas US$ 1,55 dentro do teto
  US$ 1,60, sem fatura conferida. Harness privado passou em 88 testes mock.
- Após a última chamada, schema exportado e builder passaram a explicar unidades
  tipográficas, sequência/tempos de keyframes e regras de áudio. Sem alterar
  validadores, versão ou decisões criativas. Ruff dirigido aprovado; CI integral
  interrompido a pedido do titular (saída 143), sem resultado final. Aceite criativo
  e integração de geração/revisão/download pendentes.

## 06/11/2026 — rodada motion 1c e Reel para avaliação

- Executadas cinco chamadas: três Jev e transcrição aceitas; direção Reel
  retornada/rejeitada por invariantes. Resposta, uso e reserva preservados.
- Cópia derivada corrigiu nove interpolações entre estados iguais e um rótulo
  de voz; variante posterior ajustou sete tamanhos de fonte como decisão visual
  explícita do agente. MP4 720×1280/11,2 s H.264/AAC decodificado, com quadros
  inspecionados e limites de fala/legendas registrados; sem refação paga.
- Unidades/invariantes esclarecidos somente nas instruções de dois pedidos
  ainda não enviados, preservando originais, demais campos e orçamento.
  Harness de continuação passou em 71 testes mock; app não mudou.
- Revisão automática bloqueou a chamada de story antes do envio, exigindo
  autorização explícita para retomar após a rejeição. Nova entrevista enviada
  somente para story/carrossel, sem repetir Reel e sem aumentar teto global.
- Estimativa global US$ 0,106955, reserva comprometida US$ 0,55, sem fatura
  conferida. [Peça e relatório](evals/ensaio-motion-v0-rodada-1c-2026-11-06.md).

## 06/11/2026 — retomada e fechamento da validação Jev

- Conferido o CI concluído antes da interrupção: 5.044 testes Python, sem
  pulados, e 62 testes Node, com cobertura de 100%; Ruff e mypy aprovados.
- O mock da comparação foi corrigido sem alterar casos, gabaritos ou custos
  simulados. A execução final passou após a falha já registrada abaixo.
- Continuação criativa 1c preparada com 53 testes simulados, vínculo com a
  reserva anterior e teto global de US$ 1,60. Sem nova chamada ou autorização;
  ainda falta o ensaio real e a integração de geração/revisão/download.
- Alterações existentes e índice Git preservados. Nenhum repositório remoto
  criado; cópia independente das fontes continua pendente de acesso GitHub.
- Plano sincronizado com a base DOM/WAAPI já aprovada; HyperFrames permanece
  como fonte estudada, sem ser dependência obrigatória desse caminho. Encerrados
  somente os dois containers efêmeros do CI após o resultado aprovado.

## 05/11/2026 — Jev: não selecionar item quando não há candidatos

- Titular autorizou rodada1b com sete chamadas/teto US$ 1,60. Primeira Jev
  reconheceu intenção/Reel, mas confiança 0,46 para `offering=none` bloqueou
  lista sem candidatos. Resposta HTTP 200, pedido, ledger e reserva preservados;
  seis chamadas não iniciadas. Estimativa US$ 0,000035, reserva US$ 0,01.
- Adapter omite somente a pergunta de item para lista vazia; limiares originais
  continuam válidos para as perguntas feitas. Não infere catálogo vazio, fatos
  confirmados ou prontidão editorial, nem reclassifica o efeito anterior.
- 55 testes dirigidos com cobertura de 100%, Ruff/mypy aprovados; CI integral
  encontrou um mock antigo que exigia `offering` sem candidatos. Ajustado o mock,
  73 testes do adapter/comparação passaram e o CI integral subsequente terminou
  aprovado nos serviços efêmeros `_test`, conforme fechamento acima. Admissão sem item e nova rodada
  criativa continuam pendentes. [Trace](evals/ensaio-motion-v0-rodada-1b-2026-11-05.md).
- Preparada [continuação 1c](evals/plano-motion-v0-rodada-1c-2026-11-05.md),
  sem autorização: sete novas operações, teto próprio US$ 1,59 e reserva anterior
  US$ 0,01 preservada dentro do teto global US$ 1,60. Cinquenta e três testes locais
  de harness/ponte passaram com mocks, incluindo conferência do ledger anterior
  antes de credenciais/rede e distinção entre áudio do protótipo e compilador
  visual do produto; não houve segunda chamada paga.
- [Desenho da admissão sem item](design/admissao-motion-sem-item-2026-11-05.md)
  registra a próxima fatia de integração, ainda não implementada.

## 05/11/2026 — executor do ensaio e rodada criativa preparada

- Executor privado geral gerou cinco MP4s sintéticos: Reel com mix, story sem
  áudio e três páginas 4:5. Decodificação integral passou; dimensões, duração,
  mudança de frames e bloqueios CSP/rotas registrados. Não prova qualidade criativa
  ou isolamento de produção; a fixture de carrossel tem texto embutido sobreposto.
- Preparada [rodada 1b](evals/plano-motion-v0-rodada-1b-2026-11-05.md), com builder,
  catálogo, wire strict e ponte de render reais. Sete chamadas propostas, reserva
  US$ 1,54/teto operacional US$ 1,60; nenhuma concessão ou chamada paga.
- Harness privado: 33 testes com mocks e sete da ponte; pedido/resposta/hash,
  reserva durável, bloqueio de replay/incerteza e modelo/tier explícitos. Não é
  runner alternativo do produto. Transcrição e revisão da fixture são dependências
  futuras da direção do Reel dentro da rodada autorizada.
- Documentos web sincronizados com carrossel 4:5 e Reel/story 9:16; apenas docs.
  AWS não confirmou arquitetura por token inválido; GitHub continua sem conexão
  e nenhum repositório remoto foi criado. Pacote e backup permanecem pendentes.

## 05/11/2026 — catálogo, contexto de direção e plano de áudio

- CI do segundo bloco concluído: 4.987 testes Python, sem pulados, com 100%
  de linhas/ramos; 62 Node, com 100% de linhas/ramos/funções. Serviços efêmeros
  e dados sintéticos, sem banco do projeto ou chamadas pagas.
- Três fichas próprias versionadas e verificadas por hash, com atribuição às
  fontes MIT preservadas; nenhuma seleção fixa por negócio.
- Builder puro reutiliza contratos de kit/contexto/referências e prepara skill,
  todas as fichas e evidências efetivamente fornecidas. Não chama modelo, anexa
  bytes ou prova alinhamento da transcrição; envelope Responses ainda em preparo.
- Plano técnico de áudio com fontes verificadas, trims, posição, ganho e fades;
  [protótipo isolado](evals/ensaio-composicao-audio-sintetico-2026-11-05.md)
  executou dois sinais sintéticos e conferiu sincronismo PCM,
  AAC e saída silenciosa. Não prova qualidade da fala nem integra produção.
- Testes dirigidos: 52 composição/áudio, 13 catálogo e 23 builder, com 100% de
  linhas/ramos; lint/tipos passaram. CI integral do terceiro bloco concluído:
  5.042 testes Python e 62 Node, sem pulados, com cobertura de 100%. Os dois
  containers efêmeros de teste foram parados após a validação.
- Pendentes: direção por modelo, renderer integrado/empacotado, áudio/legendas
  avaliados, persistência, revisão/download, backup independente e avaliação dos
  três formatos. Nenhuma nova chamada paga ou repositório GitHub criado.
- [Inventário das dependências](design/motion-dependencias-linux-2026-11-05.md)
  distingue avisos dos binários e wrappers e identifica o alvo Docker incompleto;
  não houve download, build ou alteração de deploy nesta revisão.

## 05/11/2026 — contrato v2 e compilador de cenas

- CI do primeiro bloco passou: 4.913 testes, 2 pulados por ausência de binários
  no PATH e 100% de linhas/ramos. Os dois casos sintéticos de vídeo passaram
  com FFmpeg/FFprobe nos testes dirigidos. PostgreSQL `_test` e Temporal efêmeros.
- O titular aprovou avançar com a base WAAPI e escolheu carrossel vertical 4:5.
- Contrato v2 passa a definir geometria/keyframes/tipografia/fades e áudio
  explícito; o tradutor valida snapshots e revalida instâncias alteradas.
  Compilador/runtime próprios usam DOM seguro e perfis separados da direção.
- Fade tem envelope independente da animação, confirmado em prova de pixel
  no Chromium. Áudio mixado, velocidade variável e capacidades ausentes são
  recusados; não há ativação de geração ou promessa de MP4 por essa fatia.
- 148 testes Python dirigidos/100% e 62 Node/100% passaram; contrato entre
  linguagens exercitado para Reel, story e três páginas. `make unit/test/ci`
  incluem cobertura Node; workflow prepara Node 24.18.0 sem dependências npm.
  CI integral concluído conforme registro acima, com binários de mídia explícitos.
- Driver, áudio, fontes/dependências preservadas remotamente, catálogo/seleção,
  integração Temporal e revisão da peça continuam pendentes. Sem chamadas pagas.

## 05/11/2026 — prova local de render e separação da revisão

- Ensaio mecânico WAAPI reproduziu hashes de quadros e MP4 por seek, com executor
  próprio parametrizado. Adaptado depois o Reel v2, preservando material fictício,
  composição e áudio. Corrigido e registrado vídeo congelado na primeira tentativa.
- MP4 final H.264/AAC, 720×1280, 30 fps e 11,200s decodificado sem erro. Revisão
  de seis pares de quadros e comparação técnica de áudio não substituem avaliação
  do titular assistindo/ouvindo. Na entrevista posterior, o titular aprovou
  avançar com essa base técnica para o caso, sem homologar produção. Sem APIs pagas.
- Identificada a falta de aceite durável da peça sem postagem; o fluxo legado
  agenda publicação simulada. Documentado contrato próprio para revisão/coleção.
  Rascunho de UI não foi aplicado; apenas SDDs/changelog da web foram alinhados.
- Preparados plano e insumos privados de rodada futura (teto proposto US$ 1,10,
  nenhuma autorização/gasto), com story sem áudio e seis quadros verificados.
  Catálogo real de estilos e compilador geral ainda impedem submissão/render final.

## 05/11/2026 — primeiras fatias de implementação de motion

- Empacotadas três skills por formato/versão/SHA-256, preservando fonte e índice.
- Adicionado contrato puro de direção: UUIDs, snapshots, cortes, timelines,
  camadas, gráficos, movimento, transições, áudio e legendas opcionais. Reel/story
  exigem gravação e teto de 60s; carrossel valida 3–5 páginas de 5–8s.
- Adapter Jev aceita formatos motion explicitamente elegíveis; capacidades do
  produto permanecem em imagem, sem ativar a jornada incompleta.
- Inspeção e extração local de áudio opcional com limites e hash; duração por
  metadados não prova decodificação/duração de todos os quadros. Sem transcrição.
- Preservados 16 arquivos técnicos originais de `claude-video`, com licenças MIT,
  manifesto e verificador de arquivo/restauração. Sem mídias da galeria,
  execução dos scripts, backup remoto ou dependências empacotadas.
- Entrevista confirmou 50 MiB e pedido de versão menor em excesso de tamanho
  ou duração, sem corte automático.
- Testes dirigidos de skills, contrato, Jev e mídia passaram com cobertura
  integral dos módulos; verificador tem testes e restauração local conferida.
  CI completo em execução em PostgreSQL `_test` e Temporal efêmeros. Sem chamada
  paga, publicação ou alteração no índice Git.

## 05/11/2026 — geração das peças finais antes da postagem

- O titular adiou os itens de verificação e integração de publicação no Instagram
  para fase posterior, substituindo a exigência anterior de postagem nesta entrega.
- Reorganizado o plano em dez fases até geração, prévia, ajustes, aprovação da
  peça e download final; qualidade, segurança, custo e recuperação da geração
  permanecem exigidos. Conta Meta e testes de publicação não bloqueiam a geração.
- Aprovação da peça não autoriza postagem futura; C11 permanece vigente para a
  fase própria de integração. Demais limites de vídeo/carrossel foram preservados.
- Documentos centrais, índice de fases, plano, casos, nota de estudo, docs da web
  e README de skills alinhados. Validação: leitura cruzada, links e whitespace;
  sem alteração adicional de runtime, chamada paga ou publicação. CI de código
  anterior continua pendente.

## 05/11/2026 — entrevistas e alinhamento do escopo de motion

Registro anterior à revisão de prioridades acima. A exigência de publicação para
concluir esta entrega foi substituída; as demais decisões permanecem vigentes.

- Confirmados uma gravação por pedido de edição, até 60 segundos de entrada e
  saída, carrossel de 3–5 páginas com 5–8 segundos por MP4 e estilo escolhido a
  cada pedido, preservando a identidade do kit.
- Ajustar uma página preserva as demais; mudanças nelas exigem confirmação
  prévia, além de nova revisão/aprovação da sequência resultante.
- Publicação integrada no Instagram é obrigatória para concluir a v0 em todos
  os formatos previstos; revisão/download são entregas intermediárias. A
  comprovação de conta, formato e publicação real permanece pendente.
- Esclarecidos retenção já decidida em C04/C09, motor HyperFrames candidato,
  preferência recebida pelo Reel v2 e limites dos registros históricos de gasto
  e ensaios. Registrada autorização de repositório privado para fontes permitidas,
  ainda sem criação. Limites comerciais continuam sujeitos a medição em P05.
- Alinhados os textos das três skills próprias e README do repositório de skills,
  preservando integralmente seu índice Git anterior, e os SDDs/changelog da web.
  Empacotamento das skills e integração do novo contrato continuam pendentes.
- Validação documental por leitura cruzada, links locais e whitespace; nenhuma
  mudança adicional de runtime, chamada paga ou publicação. O CI da fatia de
  código anterior continua pendente.

## 05/11/2026 — início da v0 de conteúdo com motion

- Registrados [formatos, lacunas e quatro casos fictícios](design/v0-motion-etapa-0-formatos-e-casos.md), com Reel v2 como referência específica e limites do ensaio anterior.
- Inventariados os arquivos locais da [claude-video](design/inventario-claude-video-2026-11-05.md), hashes, avisos e dependências. Cópias próprias, direitos por item, backup e empacotamento seguem pendentes; nenhuma fonte externa foi incorporada.
- A proposta integral rejeita padrões específicos de instruções internas para revisar ou aprovar material antes de publicar nos campos públicos; o prompt reforça a separação. A guarda é limitada e não substitui revisão humana.
- Testes dirigidos: 59 passaram; `make unit` passou com 3.955 testes. No `make ci`, Ruff, formatação e mypy passaram; a suíte foi interrompida após 39 testes de integração aprovados em 6min22s por lentidão e não produziu cobertura final. PostgreSQL 17 `_test` e Temporal eram efêmeros; `fsync` foi desativado apenas no PostgreSQL descartável durante a execução. CI completo e cobertura continuam pendentes. Nenhuma chamada paga ou novo ensaio criativo.

## 05/11/2026 — preservação de fontes de motion

- Planejadas cópias próprias, backups verificáveis e empacotamento das fontes e
  dependências permitidas, com teste de operação sem os repositórios originais.
- Nenhum espelho remoto, backup, cópia integral ou integração foi criado nesta
  alteração documental.

## 05/11/2026 — reutilização concreta de fontes de motion

- Detalhada integração de instruções, fichas, composições e scripts permitidos,
  adaptados ao produto e às regras de cada negócio, com versões e atribuições.
- Conferidos os pontos reais do carregador de skills e as licenças publicadas;
  nenhuma integração, cópia de terceiros ou chamada paga foi executada.

## 05/11/2026 — plano da v0 para imagem e motion

- Documentado plano de desenvolvimento para imagens de feed/story, vídeo do
  cliente editado para Reel/story e carrossel com MP4 por página, com escolha
  automática de estilo, limites de evidência e gates de qualidade e integração.
- Registrada proposta de responsabilidades entre skills próprias, catálogo
  interno, dados privados do negócio, fontes externas e HyperFrames candidato.
- Validação documental por inspeção do código e das fontes oficiais; nenhuma
  implementação, chamada paga, migração ou teste de publicação foi executado.

## 05/11/2026 — correção do fluxo de mídia

- Instalada no Codex a skill `claude-video` e aberta sua galeria local de 21 vídeos; 209 arquivos conferidos pelo hash do commit. A checagem de dependências passou com FFmpeg e FFprobe temporários no PATH do processo; detalhes e limites no [estudo](design/estudo-claude-video-2026-11-05.md).
- Titular preferiu o Reel v2 deste ensaio e esclareceu que a escolha do estilo deve ser automática pelo sistema, evitando uma decisão adicional do cliente. Preferência não é aprovação de publicação nem regra geral de estilo.
- [Ensaio de motion com modelos reais](evals/ensaio-motion-referencia-2026-11-05.md) gerou Reel v1/v2 e carrossel com trace, correção de transcrição e ajustes do HTML; reservas US$ 0,78, estimativa ajustada US$ 0,147533 sujeita à fatura. Avaliação visual e auditiva do titular pendente.
- Registrada [proposta do titular](design/biblioteca-estilos-motion-2026-11-05.md) para biblioteca de estilos de motion, sugestão pelo sistema e opção de escolha pelo cliente. Sem implementação nesta alteração.
- O titular esclareceu que não escolhe imagens do acervo; pode enviar imagem e envia vídeo para edição. O acervo não é exigência do vídeo. Áudio do vídeo pode ser extraído para o mesmo transcritor, com integração e sincronização por palavra ainda pendentes.
- Analisada [claude-video](design/estudo-claude-video-2026-11-05.md) e preparados [dois ensaios rápidos](evals/plano-hyperframes-2026-11-05.md), com anexos fictícios e orçamento próprio sujeito à autorização.
- Renderizadas [prévias locais](evals/ensaio-hyperframes-2026-11-05.md) em HyperFrames: Reel e três páginas com áudio; direção pelo agente e Jev simulado, sem chamadas pagas. Aguardam revisão do titular e não comprovam integração, transcrição real ou publicação.

## 04/11/2026 — pesquisa de vídeo e motion

- Pesquisa documental dos repositórios HyperFrames e Howseen, com comparação, direitos, encaixe arquitetural e proposta de ensaios diretos em [estudo](design/estudo-hyperframes-motion-design-2026-11-04.md). Sem instalação, geração ou chamadas pagas; preservadas as alterações anteriores.
- O titular rejeitou as prévias silenciosas e quase estáticas. Novo [ensaio direto](evals/ensaio-motion-valido-2026-11-04.md) produziu vídeo e carrossel com Jev real, direção experimental por modelo, áudio, cortes, transições e legendas. Reservas de US$ 0,32 e uso estimado de US$ 0,019071 dentro do limite autorizado; revisão do titular, áudio e compatibilidade seguem pendentes.
- Dois ensaios diretos e gratuitos produziram uma prévia de vídeo e três páginas de carrossel com MP4 individual; direção pela assistente e Jev simulado. [Relatório](evals/ensaio-video-motion-2026-11-04.md) registra fontes, custos, validação e limitações. Aguardam revisão do titular e não demonstram integração, transcrição ou publicação.
- Registrada direção do titular: edição criativa por IA, com FFmpeg permitido na montagem, e estudo de vídeos e carrosséis animados. O titular escolheu até 60 segundos por vídeo final e testes separados de vídeo gravado e carrossel; entrada e preços seguem por definir; nenhuma ativação de provedores ou chamada paga nesta pesquisa.
- O [estudo](design/estudo-video-motion-2026-11-04.md) compara skills públicas, restrições dos formatos e trabalho de integração. Criadas três skills iniciais no repositório de skills e aprovadas na validação estrutural; elas ainda não geram ou publicam peças no produto.

## 04/11/2026 — procedimento de avaliação criativa rápida

- Registrada orientação do titular para próximos ensaios de qualidade: execução
  direta das etapas e comparação de peças sem preparar banco nem o fluxo completo.
  [Procedimento](design/ensaios-rapidos-qualidade.md) inclui entradas/saídas,
  autorização financeira, identidades duráveis e tratamento de incerteza.
- Testes de banco/integração e CI mantêm base `_test` e roles restritas; um
  ensaio direto não prova integração nem aceite comercial. Alteração documental,
  sem geração ou chamadas pagas nesta atualização.

- Titular preferiu os dois resultados com referências e pediu rastreabilidade dos elementos. [Relatório](evals/bl043-reference-quality-2026-11-04.md) distingue padrões agregados, kit, foto, skills e limites de causalidade; preferência não constitui aceite final.

- Ensaio direto BL04.3 gerou quatro peças com/sem referências e registrou Jev, respostas, tentativas e custos em [relatório](evals/bl043-reference-quality-2026-11-04.md). Reserva US$ 1,52, uso estimado US$ 0,216691; sem publicação ou aceite humano. A primeira resposta editorial com referências foi rejeitada e preservada, seguida de nova tentativa.

- Titular redirecionou a BL04.3 para ensaio direto e rápido das etapas, sem exigir fluxo completo; ver [plano](evals/bl043-reference-quality-2026-11-04.md). A preparação anterior permanece documentada como histórica.

## 04/11/2026 — preparação da avaliação BL04.3

- Inventário inicial do piloto e plano preliminar para comparação editorial/visual com e sem padrões, com critérios de revisão humana, estimativa ilustrativa e limites em [relatório](evals/bl043-reference-quality-2026-11-04.md).
- O controle de padrões requer desenho e prova que preservem snapshot e guardas; conferência individual contra evidências, dimensionamento da guarda dentro do teto de US$ 2 e aceite permanecem pendentes. O titular escolheu dois pares do negócio fictício do piloto, aceitou reservas de US$ 2 com risco de cobrança maior e fará revisão visual pontual do perfil público. Nenhuma chamada paga, geração, alteração de código de produção ou mudança de flags.
- Validação: revisão de instruções, código de integração, histórico e Git dos dois repositórios; 20 testes e seis subcasos de protótipos privados offline passaram. O protótipo não integra o produto; não houve execução de CI para esta preparação.

## 2026-11-04 — Origem por endereço vinculada ao cadastro próprio

- Registrada a decisão de preencher a origem por endereço somente com o cadastro
  salvo de **Endereço do negócio**, em campos somente para leitura, exigindo esse
  cadastro quando ausente. Referências de outras regiões seguem pelo @ manual;
  GPS, raios e ciclos permanecem como existentes.
- Diagnosticado o aviso de busca indisponível: a API retorna a prontidão global
  de descoberta; flags locais persistentes estão desligadas e a configuração
  temporária do piloto não foi carregada no runtime normal. As três credenciais
  estão presentes; não é bloqueio por endereço ou ciclo semestral.
- Web validada com 513 testes e 100% nas quatro métricas, TypeScript, build,
  formatação e três jornadas Chromium em celular/desktop. A primeira execução
  teve um timeout em teste inalterado; a repetição serial passou sem ampliar o
  limite. Conferidos 154 links locais da documentação e whitespace.
- Backend alterado apenas em documentação, sem chamadas pagas, migração ou
  ativação de serviços. O CI anterior do backend permanece em 4.734 testes/100%.

## 2026-11-04 — Retomada BL04.3 documentada para novo chat

- SDD ativo detalha os quatro passos: conferir aprendizados, comparar com/sem
  referências, avaliar com o titular e corrigir/repetir com custo por peça aceita.
- PROJECT, SDD geral, decisões e índice apontam a primeira ação, as entregas,
  evidências anteriores e escolhas do ensaio ainda abertas. O piloto não é
  descrito como geração de uma peça final com referências nem orçamento de imagens.
- Alteração apenas documental; conferidos links locais e whitespace. Não houve
  chamada paga, mudança de código/banco ou nova execução de testes. O último CI
  do código permanece em 4.734 testes e 100% de linhas/ramos.

## 2026-11-04 — Autoria direta e capas de vídeos/Reels

- Aplicada a decisão do titular: publicações do autor selecionado; coautoria ou
  marcação em post de outra conta não habilita a análise.
- Vídeos/Reels usam somente capa e legenda. Carrosséis mistos incluem as capas
  explícitas dos itens de vídeo; nenhuma URL de vídeo é enviada ao downloader ou
  ao Jev. O estado parcial preserva o limite da evidência visual.
- 164 unitários passaram com 100% do adapter; cinco integrações provaram capas,
  legendas, exclusão de coautoria, persistência dos padrões, snapshot e replay
  sem novas chamadas. CI integral aprovado: 4.734 testes, 100% de linhas/ramos,
  Ruff/format e mypy. Sem nova chamada paga ou migração do banco da aplicação.
- A interface explica autoria direta e capa/legenda; dez testes dirigidos/100%
  do componente, TypeScript e Prettier aprovados. Decisões de conteúdo resolvidas.

## 2026-11-04 — Padrões reais no contexto de geração

- No negócio fictício, a referência manual gerou nove padrões editoriais/visuais
  de onze publicações e quarenta imagens; 41 amostras Jev concluídas. A API mostra
  análise parcial e atualização semestral. Snapshot validado inclui os mesmos
  padrões; não houve geração ou publicação de imagem.
- Piloto comprometeu US$ 0,455502 de US$ 5, somando custos Apify e reservas
  Google/Jev. Flags persistentes permanecem desligadas e worker dedicado encerrou.
- Web validada integralmente em 508 testes/100%, TypeScript, build e Chromium.
  Ajuste posterior das mensagens de endereço passou em 13 testes/100% do
  componente, TypeScript e Prettier. CI integral final do backend aprovado:
  4.724 testes, 100% de linhas e ramos, Ruff e mypy. Banco `_test` exclusivo e
  logins restritos removidos pelo runner ao final; banco de desenvolvimento preservado.

## 2026-11-04 — Contabilização Apify após o término

- A coleta aguarda trinta segundos e contadores compatíveis antes de publicar
  custo final; repete apenas GET do run existente. 275 testes/100% no recorte.
- Cinco recibos do piloto foram observados como preliminares. O ajuste de
  30.700 micros foi aplicado pela revisão auditável 0111, sem alterar o teto de
  US$ 5. Validada em 38 integrações, 12 unitários/100%, Ruff, mypy e roundtrip
  vazio; banco local atualizado após backup privado verificado.
- Descoberta real publicou dez candidatos e três destaques; seleção confirmada.
  Feed coletado, mas primeira análise indisponível pelo filtro de autoria/formato.
  Entrevista pendente sobre coautoria e capas/legendas de vídeos.

## 2026-11-04 — Validação real e compatibilidade Google

- Parser ajustado ao ProtoJSON para componentes opcionais de endereço; tipos
  malformados continuam rejeitados. 160 testes/100% nos módulos verificados.
- Ensaio real confirmou 20 candidatos aceitos e três recomendações Jev distintas;
  coleta de perfis e análise ainda em fechamento. Operações anteriores não foram
  reenviadas e suas reservas permanecem dentro do mesmo piloto de US$ 5.
- Banco local atualizado de 0105 para 0110 após backup privado verificado. A
  leitura das referências do negócio informado passou com runtime restrito.
- CI com 4.659 testes aprovados expôs uma fixture antiga do snapshot editorial;
  corrigida junto da prova de bloqueio do renderer legado sem parent. 107 testes
  dirigidos passaram. A rodada seguinte foi interrompida para incorporar o
  contrato real do Google; nova execução integral está em curso.

## 2026-11-04 — Integração da análise e fechamento de referências

- Incorporadas associação e agenda 0108, ledger por amostra 0109 e snapshot
  editorial/visual 0110; o fechamento ainda depende do CI combinado e piloto.
- Guardião Jev: 46 unitários com cobertura integral e 22 integrações com seleção
  canônica, replay, isolamento, reservas, âncora de legenda e recibo Apify.
- Política v2 aplicada ao piloto local sem zerar contadores ou ampliar US$ 5;
  cinco testes financeiros e quatro de endereço aprovados em banco descartável.
- Corrigido teste de privacidade que confundia os dígitos de um endereço com
  UUIDs aleatórios na outbox. A lista exata de campos continua verificada.
- `.env.example` documenta as configurações de referências; flags persistentes
  seguem desligadas. Nenhuma chamada paga nesta etapa de integração.

## 2026-11-04 — Cadastro versionado de endereço próprio

- API autenticada GET/PUT com origem declarada pelo titular, versionamento
  otimista, replay histórico por operação e compartilhamento entre titulares.
- Endereço, histórico, auditoria e outbox permanecem na mesma transação; RLS
  inclui conta e associação ativas. Salvar não consulta fornecedores.
- Validação: cinco testes PostgreSQL com logins restritos, banco exclusivo
  removido ao final e 100% de linhas/ramos nos módulos novos; cinco unitários de
  schema, Ruff e mypy aprovados.
- A fatia ainda não inclui interface conectada, geocodificação ou vínculo à
  admissão/publicação de referências.


## 2026-11-03 — Proteções preparatórias para referências reais

- As revisões 0098 e 0099 foram incorporadas e aplicadas ao banco de
  desenvolvimento após backup privado verificado por leitura. A prontidão com
  role restrita foi confirmada; a API pode precisar ser reiniciada.

- O titular definiu que a decisão de manter uma referência anterior fora dos
  dez será solicitada apenas no início de uma nova rodada após seis meses;
  outra pesquisa por raio na mesma rodada não repete essa pergunta. O contrato
  transacional e a interface dessa decisão ainda estão pendentes.

- A cadeia privada simulada vincula requisições Google e Jev às intenções,
  credenciais e reservas, filtra semelhança antes da pontuação e grava apenas
  lote intermediário sanitizado; falhas e repetição são testadas sem rede real.
  A intenção Google é idempotente e exige busca parental e contexto compatíveis.
- O desempate pela semelhança tem adapter somente simulado e HMAC de pedido
  testados; ainda faltam guarda durável e integração à lista. O titular decidiu
  usar a ordem Google se o Jev não conseguir decidir e autorizou guardar a
  conclusão estruturada de semelhança para recuperação.
- Um adapter e sanitizador simulados pedem ao Jev o grau de semelhança de forma
  explícita e excluem `unknown` antes de calcular a nota, sem interpretar a
  confiança como grau. Foram ligados ao pipeline simulado e à persistência
  privada de evidência; os novos writers seguem sem permissão runtime. A cadeia
  e o snapshot passaram em 15 testes com Nearby/MAC v3 em banco isolado. Dos
  36 testes legados, um falhou de forma intermitente na preparação de custo e
  passou isolado e em sequência de quatro; a causa continua desconhecida.
- O titular determinou que o próprio negócio não apareça nas sugestões e
  autorizou identificá-lo por nome/endereço quando a correspondência for clara,
  pedindo confirmação apenas na dúvida. Um comparador puro e conservador foi
  preparado e passou em 36 testes com cobertura integral; ainda faltam vínculo
  transacional da identidade, confirmação e integração ao fluxo real.
- Uma leitura interna compartilha listas publicadas e escolhas entre titulares
  ativos, preservando seleções antigas. Testes de unidade e PostgreSQL cobriram
  raios ocupados sem publicação, listas vazias, histórico, dados privados,
  outros tenants, viewer e conta ou associação inativa;
  não há rota nem publicação real ativada.
- A base privada também prepara até dez posições finais sem publicá-las. Um
  contrato isolado projeta somente aprendizados de seleções e versões informadas;
  não coleta, verifica procedência, persiste análises ou integra geração.
- Foi preparado em memória o contrato de análise do feed e um downloader de
  imagem limitado a HTTP simulado. A extração multimodal, a autenticação da
  origem, o download real e a proteção de rede ainda não existem. O titular
  decidiu analisar todas as imagens acessíveis dos carrosséis; os contratos e
  adapters simulados não limitam mais imagens por publicação. Os testes dos
  três módulos passaram com cobertura integral de linhas e ramos.
- Ainda faltam conexão da admissão à pesquisa real, recomendação dos três destaques,
  custo Apify, publicação, seleção real, integração à geração e ensaio
  real autorizado. O titular definiu empate pela semelhança e destaques pela
  combinação de semelhança e nota; nenhuma fase completa foi concluída nesta fatia.
- A admissão privada por dispositivo agora possui ciclo próprio separado do
  fake, identidade, auditoria e outbox. Testes isolados cobriram concorrência,
  reapresentação, raios e troca de ciclo; a seleção que inicia o prazo é interna
  e ainda não está disponível. A intenção Google e o pipeline simulado passaram
  junto à nova migration
  em 19 testes, incluindo retenção de raio em estados inconclusivos, com cobertura
  integral de linhas e ramos do serviço; nenhuma chamada real foi feita. A versão
  da chave HMAC é guardada para permitir futura verificação e rotação controlada.
- O cancelamento interno idempotente libera o raio quando não existe nenhuma
  intenção de fornecedor; sua concorrência com a criação da intenção foi testada.
  Ele ainda não tem permissão runtime nem recuperação conectada. Outros estados
  conservam o raio até existir prova de falha conclusiva.
- Foram adaptados mais 13 testes de preservação de prévias históricas. Uma
  execução completa do `make ci` passou por lint, formato e tipos; foi
  interrompida após 324 testes aprovados e 45 falhas de integração, antes de
  completar a suíte. As falhas incluem testes dos fluxos visuais aposentados e
  propostas editoriais; não foi alterado código de produção para contorná-las.
  A cobertura global dessa execução não é válida porque outro teste a utilizou
  simultaneamente; a próxima execução usará arquivo de cobertura exclusivo.
- A suíte de propostas editoriais foi atualizada para usar fatos de catálogo e
  briefings atuais, preservando os testes de revisão, limite e falha incerta;
  seus 14 testes passaram em banco exclusivo. Os testes históricos de prévias
  foram separados do bloqueio de novas renderizações legadas, e mais nove
  variantes de integridade e limpeza passaram no fluxo visual simulado.
- Os arquivos completos de entrega e preservação passaram juntos em 31 testes,
  preservando revisão pelo SHA, bloqueio sem checklist, acesso histórico e
  expiração; nenhuma regra de produção foi alterada nessa adaptação.
- Os módulos de guarda e continuidade visual passaram com 19 testes, incluindo
  relink entre titulares e reserva após reconhecimento de commit perdido. As
  fixtures foram alinhadas à receita integral sem aumentar os timeouts.
- A suíte unitária completa passou com 2.931 testes após atualizar fixtures
  históricas de contexto e manter os testes de privacidade de localização.
- Na web, o comando padrão `npm run test:coverage` passou no repositório
  original com 432 testes e cobertura de 100% em linhas, instruções, funções e
  ramos; o typecheck também passou. A integração real de sugestões segue pendente.
- A contabilidade de feed do Apify e a guarda do efeito Jev para recomendações
  foram exercitadas somente em teste e permanecem sem permissão runtime; faltam
  a associação versionada de perfil, janelas comprovadas e proveniência da
  shortlist. A seleção real interna tem testes
  de ciclo e concorrência, mas não possui publicação confiável nem endpoint.
- O arquivo completo de prévias passou com 40 testes em banco isolado, sem
  skips. As garantias ainda vigentes foram adaptadas ao `visual_fake` e a
  artefatos históricos; o bloqueio de novos vídeos/ajustes locais foi mantido.
- A geocodificação manual tem adapter e reserva preparados para testes simulados,
  sem armazenar resposta ou coordenadas e sem permissão runtime. Ainda faltam
  admissão, confirmação do ponto e integração ao fluxo completo. O titular
  corrigiu a decisão anterior: endereço e coordenadas do próprio negócio devem
  permanecer no cadastro, sem apagamento após a pesquisa. Um sucesso ainda não
  conclui o efeito nem recupera candidatos; a reserva permanece em aberto.
- Foram preparados fences para impedir novos efeitos quando a versão do
  contexto já mudou. A identidade dos recursos da execução Apify tem registro
  privado testado sem acesso runtime para apoiar reconciliação.
- O titular esclareceu que o fluxo esperado do Apify é chamada e resposta,
  sem etapa obrigatória de exclusão no fornecedor. A regra de não guardar as
  publicações vale para nossa base; o adapter experimental de DELETE foi
  removido e nenhuma exclusão no fornecedor será executada pelo fluxo.
- Um carregador privado valida o evento, o contexto vigente e o HMAC antes de
  entregar localização fornecida pelo titular e contexto versionado à activity.
  A cadeia integrada de admissão/carregamento/pipeline passou em 21 testes,
  com 100% de linhas e ramos nos serviços de admissão e carregamento. Ainda não
  está conectada a uma activity ou chamada real.
- Uma regressão conjunta mais ampla das migrations até 0094 passou em 98 testes
  em banco dedicado, incluindo guards, seleção, shortlist, limpeza simulada e
  lote Google de até 20. Não houve chamada HTTP real.
- A revisão 0095 passou em round-trip e 113 testes conjuntos em banco exclusivo.
  Foi aplicada ao banco local após backup privado verificado por leitura integral;
  o backup não foi restaurado. A API anterior pode precisar de reinício.
- As revisões 0096 e 0097 preparam tentativa após prova de não envio e leitura
  compartilhada apenas de resultados publicados. A sequência passou em 43
  testes adicionais no banco exclusivo; foi aplicada ao banco local após novo
  backup cuja leitura integral foi verificada. Os efeitos continuam sem acesso
  runtime, e a nova tentativa por outro titular e após falha remota conclusiva
  ainda dependem de implementação e prova.
- O teto de uma pesquisa também precisará somar reservas de todos os titulares;
  a agregação restrita está em preparação e a claim compartilhada continua
  desativada até que essa garantia seja testada e integrada.
- A [documentação oficial do Google](https://developers.google.com/maps/documentation/places/web-service/place-id)
  informa que Place IDs não possuem tamanho máximo. Os limites atuais nos contratos e índices são técnicos e precisam ser
  revistos antes da ativação para não perder identificadores válidos.

## 2026-11-03 — Parte da suíte de entrega atualizada

- Vinte testes dirigidos de entrega e guardas foram adaptados ao contrato visual vigente:
  esclarecimentos sem geração de prévia, validações de consentimento/canal e
  uma aprovação com `visual_fake` e conferência vinculada ao arquivo. Sem alterar
  código de produção nem afrouxar os gates de revisão.
- Os 20 testes passaram juntos em banco exclusivo `_test`, com logins restritos; Ruff e
  formatação também passaram. O banco temporário foi removido. Outros testes de
  entrega e prévia ainda dependem do fluxo descontinuado; `make ci` completo não
  foi executado nesta fatia.
- Outros oito testes dirigidos de prévias passaram em recortes separados,
  cobrindo privacidade, despacho e retenção com `visual_fake` ou registros
  históricos sintéticos. A suíte completa permanece pendente.

## 2026-11-03 — Origem do perfil e atualização automática

- O titular corrigiu a orientação anterior: perfil retornado pelo Apify deve
  ser usado e analisado automaticamente, sem exigir confirmação do cliente.
  Havendo várias opções, usar a principal indicada ou, se ausente, a primeira
  retornada. A origem permanece Apify, sem alegar verificação independente;
  segue disponível a indicação de outro @ pelo cliente.
- A análise de padrões de até 20 posts do feed deverá ser atualizada
  automaticamente a cada seis meses. As publicações não serão mantidas; somente
  padrões extraídos, com indicação de análise parcial quando aplicável.
- Autorizado guardar temporariamente até 20 Place IDs/notas para recuperação,
  preservando a ordem: Jev filtra semelhança antes de calcular notas. Nenhum
  desses comportamentos foi conectado a provedores reais nesta atualização.

## 2026-11-03 — Preparação simulada de feed Instagram

- Adapter isolado aceita até 20 posts públicos de imagem/carrossel e legendas
  por perfil, mantém conteúdo somente em memória e informa retorno parcial.
  Exige transporte HTTP simulado, build fixo, intenção e guarda; não baixa
  imagens, chama Apify ou integra Temporal. A limpeza dos recursos externos e a
  análise criativa permanecem para as fases seguintes.
- A regra de escolha de perfil permite informar outro @ quando as sugestões não
  servem, mantendo origem do titular e acesso não verificado. Passaram 99 testes
  unitários do adapter e 41 dos contratos/regras, com cobertura isolada de linhas
  e ramos de 100%; Ruff/mypy passaram. Nenhum provedor real foi acionado.

## 2026-11-03 — Semelhança e uso de perfis

- O titular reiterou que não há nota mínima: a lista apresentará os melhores
  negócios pontuáveis disponíveis. Candidatos de semelhança incerta ficam fora.
  Os destaques mostrarão critérios e nota, sem explicação em texto livre.
- Com múltiplos perfis Instagram possíveis, o cliente confirma um antes de
  escolher o negócio, podendo informar outro @ se estiverem incorretos; um único
  perfil não comprovado pode ser sugestão não verificada. O titular deseja
  analisar via Apify até 20 publicações recentes do feed por perfil, incluindo
  imagens e legendas públicas acessíveis. Apenas padrões e aprendizados serão
  guardados; retorno parcial será usado e identificado como parcial.
- Decisões registradas; a análise de publicações e a confirmação de perfis ainda
  não foram implementadas. O titular informou que configurará as credenciais no
  ambiente local; nenhuma credencial foi solicitada na conversa.

## 2026-11-03 — Preparação da descoberta real

- A chamada Places fornece à guarda o método, endpoint, field mask e corpo exato,
  sem credencial; um HMAC vincula requisição, identidade, versão da chave e da
  tarifa, versão de configuração da credencial, valor reservado e ensaio.
- Migrations 0074–0075 preparam busca real e resultados sanitizados, com FK
  composta e RLS: até dez candidatas, até três destaques e opções de Instagram
  não verificadas. Papéis runtime têm apenas leitura, sem writer ou rota.
- Um adapter isolado de semelhança Jev aceita apenas HTTP simulado e devolve
  abstenção quando faltam dados. Não gera explicações nem faz chamadas reais.
- A migration 0076 e a guarda preparam claim durável compartilhando o ledger
  existente, teto cumulativo do ensaio, reserva antes do HTTP e fence do executor.
  Replays não interrompem a tentativa viva, e resultado incerto conserva reserva.
  A 0077 registra resposta vazia de Places com fence, auditoria e outbox e
  reconhece replay sem reenvio; a reserva segue incerta até evidência financeira.
  Só Google está representado nessa guarda; ainda faltam commit sanitizado com
  candidatos, reconciliação, efeitos Apify/Jev e ativação controlada.
- Validação dirigida: 104 testes de Places, vínculo e guarda com HTTP simulado,
  27 unitários de contratos, 63 unitários Jev e quatro integrações de RLS em banco `_test`;
  cobertura isolada de linhas/ramos em 100% nos módulos novos exercitados. As
  migrations desta preparação ainda não foram aplicadas ao banco do projeto;
  CI global segue pendente pela suíte visual legada. A fase de guarda financeira
  real e o armazenamento com prova de efeitos seguem em andamento.

## 2026-11-03 — Notas fictícias por pesquisa

- Cada candidata fake grava a nota integral e as versões da fórmula e fixture na
  conclusão da pesquisa. A leitura usa esse registro e ordena sem arredondar;
  mudanças posteriores na fórmula ou fixture não alteram a nota anterior. Não
  são gravadas estrelas, contagem ou dados reais de provedores. A migração 0073
  recusa candidatas anteriores sem nota comprovada e downgrade que a perderia.
- Passaram 89 testes dirigidos, com cobertura isolada de linhas e ramos de 100%
  nos serviços de descoberta, ciclos, reputação e candidatas e na activity;
  Ruff e mypy passaram.
  A migração foi revertida e reaplicada no `_test` e aplicada ao banco de
  desenvolvimento após backup privado com leitura integral verificada. A API
  iniciada antes da migração precisa de reinício para reconhecer o novo head.
- A migração bloqueia a tabela antes de verificar a presença de resultados, no
  upgrade e no downgrade; testes concorrentes confirmam que não apaga um snapshot
  gravado enquanto aguardava. O cálculo e o arredondamento de apresentação são
  estáveis mesmo se o contexto decimal do chamador mudar.
- A simulação continua desligada por padrão. Lista real, confirmação de
  referência fora dos dez, associação dos perfis e efeito real ainda faltam.
  O CI completo permanece pendente devido aos testes legados descritos abaixo.

## 2026-11-03 — Nova rodada e teto de ensaio

- O titular esclareceu que toda nova pesquisa forma a lista de até dez pela mesma
  regra, usando o retorno daquela rodada do Google; um negócio reencontrado usa
  a nota nova, preservando notas anteriores no histórico. Se uma referência já
  escolhida ficar fora dos dez, o cliente decidirá se deseja mantê-la. A jornada
  real de nova rodada e confirmação ainda não está implementada.
- Autorizado teto total de até US$ 5 para um primeiro teste real controlado,
  somando fornecedores. Limites mensais serão definidos posteriormente. Sem
  chamadas externas ou gastos nesta atualização documental.

## 2026-11-03 — Histórico e confirmação de perfis

- O titular definiu Instagram como única rede inicial; múltiplos perfis sem
  associação confirmada serão apresentados para confirmação pelo cliente. Jev
  considerará semelhança e nota para destacar até três negócios, com explicação.
- Notas anteriores permanecem no histórico de cada pesquisa. Após nova pesquisa,
  candidatos antigos não selecionados poderão voltar à lista se tiverem notas
  altas e estiverem entre os até dez; a composição exata está em esclarecimento
  e ainda não está implementada no fake.
- O titular autorizou testes reais controlados com valores baixos; o teto do
  primeiro teste está em esclarecimento e limites mensais por fornecedor serão
  definidos depois. Nenhuma chamada externa ou alteração de código foi feita
  nesta entrada documental.

## 2026-11-03 — Ciclo simulado de referências entre raios

- A busca fake admite outro raio ainda não usado após a primeira confirmação,
  mantendo o prazo comum de seis meses. A confirmação pode combinar candidatas
  do ciclo atual com referências ainda selecionadas de ciclos anteriores, sem
  duplicar a mesma identidade; outros resultados antigos não são reativados.
  Ao esperar locks, admissão e confirmação usam o relógio atual do banco.
- O titular confirmou guardar somente o Place ID dos dados Google, usar estrelas
  e contagem como entrada transitória e armazenar a nota própria e a associação
  de perfis do Apify. O nome exibido virá do Apify quando disponível; caso
  contrário, será usado o perfil ou outro identificador disponível.
- Os 12 testes dirigidos de ciclo passaram no banco `_test` com logins restritos,
  incluindo concorrência, expiração, busca e seleção em múltiplos raios e
  combinação entre ciclos; o serviço de ciclos teve cobertura isolada de linhas
  e ramos de 100%. Ruff e mypy passaram. O `make ci` completo não passou: testes
  antigos de entrega esperam gerar prévias pelo caminho visual descontinuado;
  a execução foi interrompida após essas falhas. O modo segue fictício e desligado;
  não chama Google, Apify ou Jev, nem implementa persistência dos dados reais.
  Para permitir a coleta de testes com nomes iguais, pytest usa `importlib`; um
  ajuste de formatação preexistente foi corrigido sem alterar a fórmula.

## 2026-11-03 — Ciclo de pesquisa por raio e dados desejados

- O titular esclareceu que a primeira confirmação inicia prazo comum de seis
  meses, com uma pesquisa por raio no ciclo, inclusive outros raios depois da
  confirmação. Mudar endereço ou segmento não libera raio já usado; todos são
  liberados no fim do prazo original. A seleção pode combinar raios, sem renovar
  o prazo, e permanece até nova confirmação.
- Apify pode consultar negócios novos de outro raio durante o ciclo e repetir
  tentativa que falhou sem retornar perfil, mas não repetir consulta bem-sucedida
  aos já encontrados. O titular deseja guardar até dez resultados
  por pesquisa, com Place ID, pontuação e perfis disponíveis, sujeito à validação
  de uso e retenção. A nota continua em calibração.
- Decisões documentadas; o fake ainda bloqueia os demais raios após confirmação
  e precisará ser alterado. Persistência de dados reais e fornecedores reais não
  foram implementados nesta atualização.

## 2026-11-03 — Banco local de desenvolvimento atualizado

- A API de referências retornava erro porque o banco de desenvolvimento estava
  na revisão 0059 e ainda não possuía a tabela criada na 0062. Criado backup
  privado e verificada a leitura integral do arquivo; não foi feito teste de
  restauração. As migrations 0060–0072 foram aplicadas ao banco local para
  sincronizar o esquema com o código em execução.
- A API passou de `not_ready` a `ready`; a tabela de referências existe e o
  banco está na 0072. Um teste de integração da rota passou em banco dedicado
  `_test`, com logins restritos. A sessão real no navegador não foi reproduzida;
  é necessário recarregar a página para confirmar o fluxo do usuário.

## 2026-11-03 — Apresentação das referências e calibração

- O titular esclareceu a jornada futura: exibir até dez candidatos elegíveis e
  destacar até três recomendações explicadas pelo Jev, quando houver candidatos
  suficientes. O cliente escolhe de uma a três entre os exibidos. As indicações
  manuais continuam adicionais. A busca e as recomendações reais seguem pendentes.
- A fórmula de reputação seguirá em teste e calibração; o peso e a escolha final
  continuam abertos. Uso e retenção de dados derivados da fonte exigem validação.
- Atualização documental; sem alteração de código, chamadas externas ou CI.

## 2026-10-31 — Ordenação das sugestões fictícias

- O titular esclareceu que não quer sugestões sem avaliação. A simulação
  descarta candidatos sem média ou contagem positiva e ordena os elegíveis pela
  pontuação experimental completa, antes do arredondamento; poucas avaliações
  não impedem a inclusão. Empates usam o número da fixture como critério técnico.
  Negócios sem Instagram continuam previstos, desde que possam ser pontuados.
- Leituras omitem identidades fake persistidas sem nota na fixture atual, sem
  apagar registros ou seleções. A resposta é recomposta, não um snapshot;
  versionamento segue necessário. Não existe integração ou ranking real aqui.
- Passaram 61 testes unitários e um teste de integração no banco dedicado
  `_test`, com roles restritas; cobertura isolada de linhas e ramos de 100% no
  serviço de fixtures, Ruff e mypy. Sem CI ou chamadas a fornecedores.

## 2026-10-31 — Pontuação com poucas avaliações

- O titular revisou a decisão anterior: negócios com menos de dez avaliações
  podem receber pontuação. Não foi estabelecido corte mínimo de nota 8, e uma
  estrela representa qualidade muito baixa sem exigir valor exatamente zero.
- As duas fórmulas experimentais aceitam de uma avaliação em diante; zero ou
  média ausente não gera nota. Na segunda fórmula o zero para uma estrela é
  consequência da escala atual, não um requisito final. A fixture fake com nove
  avaliações agora recebe nota; o status para dados ausentes é `unavailable`.
  Sua resposta é recomposta em leitura e, portanto, esta mudança altera as
  respostas fictícias anteriores; versionamento histórico continua pendente.
- Foram executados 50 testes unitários dirigidos, um teste de integração no
  banco dedicado `_test` com logins restritos, cobertura isolada de linhas e
  ramos de 100% nos dois serviços, Ruff e mypy. CI e provedores reais
  não foram executados. A ordenação da simulação e a busca real seguem pendentes.

## 2026-10-31 — Pontuação na descoberta fictícia

- O titular escolheu continuar os testes com a segunda fórmula de reputação,
  com peso ainda provisório. A descoberta fake descarta um candidato com
  semelhança predefinida inadequada antes de pontuar e identifica falta de
  informação em candidatos com menos de dez avaliações. A lista permanece na
  ordem da fixture; não é ranking nem análise real pelo Jev.
- O endpoint privado fake recompõe nota apenas das fixtures e a apresenta com
  duas casas; não persiste as notas. Falta versionar cálculo e fixtures para
  garantir histórico imutável. A precisão do cálculo foi estabilizada e 4.010
  combinações fictícias foram verificadas. Fonte real, uso de derivados,
  ordenação e coordenação com os efeitos orçados continuam pendentes.
- Validação dirigida: 64 testes unitários e seis integrações no banco dedicado
  `_test` com papéis restritos; cobertura isolada de linhas e ramos de 100% no
  serviço de candidatos fictícios, Ruff e mypy. Também passaram 48 testes de
  reputação e fixtures após a correção de precisão. Não foram feitas chamadas
  externas nem executado CI.

## 2026-10-31 — Experimentos de reputação e limites de pesquisa

- O titular escolheu testar uma pontuação de reputação de 0 a 10; negócios com
  menos de dez avaliações não recebem nota. A primeira fórmula suavizada pode
  elevar notas baixas. Uma segunda alternativa, ainda provisória, penaliza pouca
  evidência sem aumentar a nota observada. Ambas são funções isoladas com dados
  fictícios, sem ranking real ou integração de fonte. Resultados e limitações em
  [avaliação](evals/reference-reputation-eval-2026-10-31.md).
- O titular escolheu limites por pesquisa, por fornecedor e mensal total, com
  janela em UTC. Uma etapa já admitida pode concluir após revogação; novas
  etapas não devem começar. Valores e ativação requerem configuração explícita.
- Política compartilhada versionada sem versão ativa por padrão, reservas e
  eventos com consumidores Temporal foram exercitados somente com fixtures
  fictícias. Um resultado incerto mantém a reserva; liquidação sem evidência
  verificável é recusada. Hash e operações reais, conciliação com fatura/mês,
  rotação da chave HMAC, provisionamento restrito e integração permanecem
  pendentes. A migration 0071 recusa atualizar ledger 0070 com histórico sem
  migração e reconciliação explícitas. Providers reais continuam desligados.
  A chave fictícia não tem versão: se trocada com operação pendente, o fluxo
  aguarda restaurar a chave anterior e preserva eventual reserva já criada.
- Validação dirigida da fundação fictícia: 35 testes no `_test`, incluindo
  Temporal local, oito testes de workflows e 38 testes de relay/worker;
  cobertura isolada de linhas e ramos de 100% em três módulos novos, Ruff e
  mypy. Migrations de teste não foram aplicadas ao banco do projeto.
- Validação da pontuação: 45 testes direcionados, cobertura isolada de linhas e
  ramos de 100%, Ruff e mypy. O CI não foi executado; sem chamadas externas.

## 2026-10-30 — Contexto e adapters isolados para referências

- Palavras e características gerais do negócio entram no contexto versionado.
  A interface removeu os formulários de fatos livres e promoções; fatos antigos
  do contexto não alimentam novas peças e novos snapshots editoriais ignoram
  promoções legadas do catálogo. Snapshots antigos mantêm sua política; dados
  físicos históricos não foram purgados. O fluxo de ofertas e horários pelo
  WhatsApp e pelas revisões permanece pendente.
- Além da simulação `fake` dos raios e seleção com bloqueio de seis meses,
  há adapters isolados e desativados para Places com tipos principais múltiplos,
  Geocoding, perfis e enriquecimento por Place ID via Apify e mapeamento de tipos
  fornecidos com Jev. Eles não integram a busca real. Guardiões concretos de
  custo, taxonomia e direitos de fonte, associação de perfis e fórmula de
  pontuação permanecem pendentes; não há promessa de ranking ou acesso a posts.
- Validação dirigida: características e palavras, 164 testes unitários e 20
  integrações em banco `_test`; isolamento de promoções legadas, 125 unitários e
  duas integrações `_test`. Interface: 52 testes dirigidos, TypeScript e duas
  jornadas Chromium com serviços simulados. Nos adapters, 66 testes Places,
  39 Geocoding, 73 perfil Apify, 70 Place ID Apify e 58 Jev, com cobertura
  isolada de linhas e ramos em 100%; Ruff e mypy dirigidos. Esses conjuntos
  podem repetir testes. Não foram executados CI ou cobertura global.

## 2026-10-30 — Decisão sobre ofertas no pedido

- Decisão de produto documentada: promoções, ofertas e horários da peça vêm do
  WhatsApp e de revisões, sem cadastro desses fatos na interface. Preço
  explicitamente promocional no pedido vale para a criação, sem confirmação
  de divergência ou atualização automática do catálogo; desconto percentual
  depende de preço de catálogo válido. Fica um campo simples para características
  gerais. O titular autorizou remover informações antigas dessa área sem
  preservar histórico. A implementação dessa jornada está pendente e o uso de
  promoções cadastradas está suspenso como direção de produto; código legado
  ainda existe. Nenhum dado foi removido nesta atualização de documentação.
- Apenas documentação; CI não executado a pedido do titular.

## 2026-10-30 — Prova pontual Nearby por tipos principais

- Uma segunda chamada autorizada repetiu o ponto genérico de Curitiba, raio de
  5 km e ordem `POPULARITY`, buscando até 20 resultados pelos tipos principais
  `cafe`, `coffee_shop`, `bakery` e `pastry_shop`. Vieram 20: 14 com tipo
  principal `bakery`, quatro `coffee_shop` e dois `pastry_shop`; nenhum tinha
  `supermarket` entre os tipos. Na primeira amostra, sete de 20 tinham esse tipo.
  As diferenças de filtro, categorias e momento impedem atribuir causalidade ou
  concluir cobertura. O [registro](evals/google-nearby-order-probe-2026-10-30.md)
  contém apenas dados agregados, sem nomes, endereços, IDs, valores individuais
  ou resposta bruta.
- A nova reserva foi de US$ 0,035 e o total cumulativo passou a US$ 0,280;
  reserva não é fatura. A sonda teve 15 testes HTTP simulados; o CI não foi
  executado, conforme pedido do titular.

## 2026-10-30 — Restrição e compatibilidade do alcance de referências

- O serviço aceita novas escolhas apenas locais de 5, 20 ou 50 km. Preferência
  nacional ou raio legado é preservado quando igual ou omitido; `null` explícito
  remove a preferência. Replays e alterações pendentes admitidas antes da regra
  mantêm compatibilidade. A validação não ativa a descoberta real.
- Validação dirigida: 50 testes, cobertura isolada de linhas e ramos em 100% para
  `editorial_context.py`, Ruff e mypy; banco dedicado `_test`. CI e cobertura
  global não foram executados a pedido do titular.

## 2026-10-30 — Adapter isolado de consulta de perfil

- Preparado adapter Apify desativado para consulta individual de perfil, sem
  integração de produto ou guardião de custos real. Um resultado de perfil não
  encontrado de fonte não comprovada é tratado como inconclusivo; acesso ao
  perfil não comprova vínculo ao negócio nem análise de publicações. A política
  de retenção do dataset remoto permanece pendente.
- Validação dirigida: 73 testes com HTTP simulado, cobertura isolada de linhas
  e ramos em 100%, Ruff e mypy direcionados. Nenhuma chamada externa foi feita
  pelo adapter e o CI não foi executado.

## 2026-10-30 — Ciclo simulado de referências

- Infraestrutura `fake`, desativada por padrão e sem fornecedores externos,
  exercita raios de 5, 20 e 50 km, uma pesquisa por raio/ciclo, confirmação de
  uma a três fixtures, bloqueio por seis meses, troca sem renovar prazo e
  preservação da seleção após vencimento. Contempla compensação de falha
  comprovada e reconciliação de autor revogado. Fixtures são anônimas e não
  comprovam busca, correspondência, deduplicação ou aprovação de perfis reais.
- Adapters Google Places e Geocoding permanecem isolados e desativados, sem
  integração de produto ou guardião de custos real. A pontuação 0–10 não está
  implementada: o titular decidiu que Jev deve primeiro avaliar semelhança e
  eliminar candidatos inadequados, e só então pontuar os restantes. A fórmula e
  os direitos de uso/retenção de dados derivados do Google permanecem abertos.
- A [prova Nearby](evals/google-nearby-order-probe-2026-10-30.md) observou a
  ordem `POPULARITY` em 20 resultados, sem salvar nomes ou respostas brutas.
  Reservas cumulativas Places de US$ 0,245 não representam fatura.
- Validação dirigida: 48 testes funcionais da simulação, com cobertura combinada
  isolada de linhas e ramos de 100% em nove módulos novos; 51 testes simulados do
  adapter Places e 39 do Geocoding. Migrations 0065–0069 aplicadas somente ao
  banco `_test`. CI e cobertura global não foram executados a pedido do titular.

## 2026-10-30 — prova pontual da ordem do Google Nearby

- Uma chamada autorizada buscou até 20 cafés em raio de 5 km de um ponto público
  genérico de Curitiba, usando a ordem `POPULARITY`. Os 20 resultados retornaram;
  sete incluíam `supermarket` nos tipos. A ordem observada não correspondia
  simplesmente à nota ou à quantidade de avaliações. A observação não explica
  o critério do Google nem comprova relevância ou
  cobertura. O [registro da prova](evals/google-nearby-order-probe-2026-10-30.md)
  preserva apenas observações agregadas, sem resultados individuais, nomes,
  endereços, IDs ou resposta bruta.
- Reserva de US$ 0,035 para a chamada; US$ 0,245 cumulativos com as reservas
  anteriores do Places. Não representa a fatura. Sem integração produtiva,
  classificação própria, envio ao Jev ou outras chamadas nessa prova.

## 2026-10-30 — Raios e preparação da descoberta de referências

- A web oferece 5, 20 ou 50 km em opções acessíveis, preservando raios antigos;
  localização do dispositivo é confirmada sem mostrar coordenadas. A opção de
  busca nacional foi retirada; configurações nacionais antigas só são substituídas
  ao salvar um alcance local. O titular definiu uma busca por raio solicitado,
  até dez candidatos por raio e nenhuma tentativa consumida em falha comprovada.
  Confirmar entre uma e três sugestões bloqueia buscas por seis meses, inclusive
  após mudar endereço ou segmento; trocar sugestões não renova o prazo e elas
  permanecem após seu término. @ manuais são adicionais e não contam no limite;
  revalidar perfis e trocar entre candidatos não são novas buscas. Regras de busca,
  sugestões e bloqueio ainda não estão habilitadas na interface.
- O titular propôs pontuação própria de 0 a 10 com nota e número de avaliações,
  sem armazenar esses campos; a fórmula e a permissão de uso ou retenção quando
  derivada do Google continuam pendentes. A pontuação não foi implementada.
- A operação `fake` usa identidade durável, auditoria/outbox e Temporal, com
  fixtures anônimas e sem candidatos reais ou efeito externo. Há adapter Google Geocoding isolado e desativado,
  sem guardião real de custos nem integração; pesquisa e geocodificação reais,
  verificação de perfis e autorização contratual das fontes permanecem pendentes.
- Validação dirigida: 36 testes web, TypeScript e uma jornada Chromium com API
  e GPS simulados; no backend, oito unitários novos e quatro integrações da
  simulação, incluindo Temporal local, 29 unitários de worker/relay, 14 integrações
  legadas e 39 testes simulados do adapter de geocodificação. Cobertura isolada
  de linhas e ramos em 100% nos cinco módulos novos da simulação e no adapter;
  Ruff e mypy dirigidos passaram. Apenas o banco `_test` foi migrado. CI e
  cobertura global não foram executados a pedido do titular.

## 2026-10-30 — decisão sobre avaliação das sugestões

- O titular escolheu que Jev avalie semelhança, nota e quantidade de avaliações
  disponíveis e explique cada uma das até três sugestões, com fonte e uso
  permitidos. Nota de estabelecimento não mede engajamento em rede social.
  Decisão documentada; avaliação automática ainda não foi implementada.

## 2026-10-30 — prova isolada Apify para links sociais

- Uma execução autorizada do actor `capi2/my-actor-1` consultou três sites
  públicos e retornou três respostas HTTP 200. Dois sites retornaram links de
  Instagram; um deles também retornou Facebook, e o terceiro nenhuma rede no
  resultado. Pesquisa separada em guia indicou um perfil para o terceiro negócio,
  cuja associação não está garantida. [Método e resultados](evals/apify-sites-technical-probe-2026-10-30.md).
- A execução informou US$ 0,00005 em eventos, sem leitura/armazenamento adicionais;
  reserva de US$ 0,50 não é fatura. Não foram consultados Places ou Maps nesta
  prova, nem ranking ou perfis sociais. Integração Google/Apify, termos de uso,
  validação de correspondência e consumidor da outbox continuam pendentes.

## 2026-10-30 — referências indicadas e jornada de pesquisa

- Implementados localmente cadastro e remoção de @ indicado pelo titular, com
  observação opcional, isolamento por negócio e snapshot na proposta para
  briefing/trace. A indicação representa escolha explícita, não verifica perfil,
  analisa publicações ou autoriza copiar. A seção de alcance na web usa
  cartões responsivos alinhados ao padrão visual, mantendo as regras existentes.
- Registradas decisões: busca automática inicial, ao mudar segmento ou localização
  e por botão; exibição de negócios sem @ com preenchimento pelo cliente; informar
  falha ou limitação de acesso a perfil público e permitir tentativa posterior.
  Google Places é a fonte a estudar para busca inicial e Apify candidato ao
  enriquecimento; contratos, custos, cobertura e vínculo dos perfis precisam ser
  confirmados. A origem manual ainda exige geocodificação e confirmação.
- Os eventos `reference.created` e `reference.removed` ficam pendentes na outbox,
  sem consumidor; o relay não os entrega. Eles se acumulam e sua destinação deve
  ser resolvida antes da operação continuada da funcionalidade.
- Validação dirigida: 63 testes unitários e 11 de integração backend no banco
  dedicado `_test`, 41 testes web, TypeScript, Prettier e Chromium com API
  simulada. O CI não foi executado a pedido do titular. A prova Apify posterior
  foi isolada e autorizada, conforme o registro acima.

## 2026-10-30 — preferência de alcance para referências

- Contexto versionado e tela de Sobre meu negócio permitem ao proprietário
  configurar pesquisa nacional ou local (raio de 1–50 km), por endereço manual
  ou posição do dispositivo confirmada. Endereço manual exige CEP ou UF e
  cidade, sem fingir que já foi geocodificado. A localização é excluída dos
  prompts de geração. A tela informa que a busca continua indisponível.
- Mantida a compatibilidade de idempotência de contextos antigos e proteção de
  edições não salvas ao abrir Referências. Fontes sociais, Apify, SerpAPI,
  ordenação, limites e pontos a estudar foram registrados sem escolher provedor.
- Validação: 1.657 unitários backend e testes dirigidos adicionais para validação
  de UF, quatro integrações no PostgreSQL `_test`, 35 testes web dirigidos e uma
  jornada Chromium com API simulada. Cobertura isolada do schema e do componente
  novo em 100% de linhas/ramos; CI e cobertura global não executados por
  orientação do titular. Nenhuma consulta paga foi feita nesta fatia.

## 2026-10-30 — prova individual Google Places

- Três buscas repetidas retornaram cinco resultados cada. Links de Instagram
  apareceram no campo de site em três resultados; uma consulta ambígua trouxe
  negócio de outra localidade. Reserva cumulativa US$ 0,210 sob teto US$ 0,50,
  sem fatura confirmada. Resultados brutos não foram salvos em arquivos nem
  enviados ao Jev. Raio, busca nacional e uso em produto continuam não provados.

## 2026-10-30 — prova técnica Google Places

- Três buscas genéricas reais retornaram HTTP 200 e cinco resultados cada, com
  nota e contagem presentes em todos; site presente em 14 de 15. Reserva
  conservadora US$ 0,105 sob teto autorizado de US$ 0,50, sem fatura confirmada.
  Respostas brutas não foram persistidas nem enviadas ao Jev. Sem prova de
  pertinência, cobertura, perfil social ou autorização de uso para produto.
  [Evidência](evals/google-places-technical-probe-2026-10-30.md).

## 2026-10-30 — registro da arquitetura da jornada

- Documentados os processos e repositórios atuais, a coordenação por Temporal,
  os limites da analogia com saga e as partes ainda simuladas da jornada.
  Organização por responsabilidade e visão correlacionada ficam como
  recomendações para discussão, sem decisão de separação ou mudança de código.
- Validação documental: leitura do código e documentos existentes; sem testes,
  CI, chamadas externas ou alterações na execução.

## 2026-10-30 — estudo multissetorial de fontes

- Comparadas capacidades documentadas de Google Places, Foursquare,
  Tripadvisor e dados abertos, com custos consultados e limitações de uso;
  registrada prova proposta em múltiplos nichos. Nenhuma consulta paga,
  credencial, provedor ou capacidade produtiva foi criada.

## 2026-10-30 — estudo de descoberta de referências

- Registradas fontes candidatas para localizar perfis e consultar dados, limites
  documentados da Meta e necessidade de provar campos/permissões com conta de
  teste. Jev pode classificar candidatos recebidos; não é a fonte de descoberta.
  Estudo sem integração, credenciais, chamadas pagas ou seleção de fornecedor.

## 2026-10-30 — qualidade da copy e destino comercial

- Contexto editorial e tela web aceitam canal comercial opcional escolhido pelo
  titular, separado do telefone de identificação. Redação e guarda visual usam
  o contexto versionado, rejeitam canais não confirmados e não presumem clique.
- Ajustado o contrato editorial para texto público/briefing separados e
  verificação de identificadores e direções visuais evidentes. A checagem de
  fatos distingue notação técnica de valores comerciais; ainda não comprova
  semântica nem confere automaticamente a imagem produzida.
- Foram realizados ensaios diretos reais de três peças fictícias; a geração do
  café e da manicure precisou de ajustes manuais no briefing, e a manicure de
  uma segunda chamada editorial. Não comprovam a correção atual. O kit
  fictício independente Ateliê Aurora foi criado para QA isolado; seu uso na
  geração e as referências externas com jornada web permanecem pendentes.
- Validação: 1.630 testes unitários backend, três testes de integração do
  contexto no banco dedicado `_test`, 17 testes da tela web, Ruff, mypy (156
  módulos) e verificação TypeScript. Os dois novos serviços tiveram 100% de
  linhas e branches nos testes dirigidos. CI e cobertura global não executados
  por orientação do titular. Sem novas chamadas pagas.

## 2026-10-30 — geração de peça integral e referências do kit

- Novas propostas de feed/story com briefing selecionam skill versionada, usam
  redação natural e geram conceito, hierarquia, uso de foto, texto, legenda e
  CTA. Provedor editorial desativado rejeita novos pedidos em vez de produzir
  baseline fixo; um fato comercial continua vinculado à autorização.
- `visual_ai` e o simulador `visual_fake` preparam peça integral com pedido,
  briefing, kit, fotos pertinentes, logo autorizada e um exemplo visual do kit
  demo por formato, versão e hash. O modelo devolve a peça completa sem overlay
  fixo. Novos estáticos locais e jobs de receitas anteriores não iniciam efeitos;
  prévias concluídas permanecem revisáveis. Vídeo mantém escopo próprio.
- Migration 0061 fixa a receita e cria traces privados cifrados e protegidos por
  RLS, ligados a tentativa/identidade. Owner consulta requisições preparadas com
  endpoint, parâmetros, skill, versões e referências por hash, sem bytes das
  fotos ou dados privados em logs; o estado preparado não comprova envio incerto.
  A aprovação de peça integral via API requer confirmação humana dos cinco itens
  de qualidade e hash; a publicação simulada revalida a prova. Não há OCR ou
  verificação semântica automática, nem checklist na web/WhatsApp nesta fatia.
- Decisão C18: perguntar antes de continuar em conflito de preço sem instrução
  sobre cadastro; interpretação WhatsApp/Jev e pergunta ficam para depois. A ideia
  de indicações, até três sugestões e opções de fontes para o kit foi registrada
  para estudo, sem afirmar que pesquisa de concorrentes está implementada.
- Foram executados **1.577 testes unitários** e quatro testes integrados finais
  de trace, revisão e geração em banco `_test` exclusivo; também passaram
  baterias dirigidas do briefing e do worker Temporal com provedores simulados.
  Ruff/formatação e mypy (154 módulos) passaram. **CI não executado** por
  orientação do proprietário; cobertura global não verificada.
  Sem chamadas pagas, migração no banco da aplicação ou nova prova comercial.

## 2026-10-29 — comparação visual isolada após correção editorial

- Três chamadas editoriais e seis imagens reais para negócios fictícios,
  com e sem skill visual, em ensaio isolado sem banco, Temporal ou publicação.
  Quatro imagens trazem o preço; as duas de manicure omitem o valor na arte,
  presente apenas na legenda. Café e delivery usam “apresente” como copy de
  público; a guarda lexical passou as respostas, sem garantir qualidade.
- Pares compartilham texto/legenda/CTA; a skill varia apenas a cena visual.
  Um único fato de preço foi pré-selecionado, sem testar seleção do produto.
  [Peças, pedidos e limites](evals/editorial-copy-visual-after-2026-10-29.md).
- Reservas acumuladas US$ 13,065 de teto US$ 15; estimativa desta rodada
  US$ 0,19736825, não fatura. Três testes mock passaram. CI não executado por
  instrução do proprietário; o último CI completo continua o da correção.

## 2026-10-29 — copy editorial gerada pelo modelo

- O provedor editorial real solicita texto da arte, legenda e CTA ao modelo;
  a proposta versionada conserva esses campos e a prévia e a entrega os usam.
  Resposta ausente ou fora das regras não é substituída por copy fixa no caminho
  visual real; o baseline determinístico permanece somente na simulação.
- O catálogo pode fornecer fato próprio para preço regular confirmado e válido,
  vinculado ao item e sua versão. Validade e fontes são revalidadas; a proteção
  lexical é restritiva e não comprova significado. Revisão humana continua
  necessária. Instruir o modelo a incluir preço pedido não garante inclusão;
  interpretação estruturada do pedido permanece pendente.
- Aprovação e publicação simulada revalidam a validade factual; agendamento além
  desse prazo é recusado, preservando o pedido de ajustes. A API da candidata
  expõe a legenda. Testes integrados específicos passaram em banco `_test` para
  expiração antes da aprovação e antes da publicação. `make ci` passou: **1.969
  testes, 100% de linhas e branches**, Ruff/formatação e mypy em 152 módulos.
- A skill continua apenas na direção visual, sem briefing editorial integrado.
  Os testes usam provedores simulados; nova avaliação com modelo real, comparação
  das peças e validação comercial permanecem abertas. Nenhum efeito pago nesta
  alteração.

## 2026-10-29 — três negócios fictícios, seis prévias reais

- Sob teto acumulado conservador de US$ 10, três pedidos fictícios com fotos CC0,
  kit/acervo e preço confirmado geraram seis prévias com e sem skill visual por
  serviços do produto, Temporal, guarda e adapters Jev/OpenAI reais. Não houve
  publicação, webhook Meta, dados de cliente ou alteração do banco da aplicação.
- **Nenhuma das seis peças incluiu o preço solicitado.** O baseline prioriza o
  nome do item e a skill atua apenas no prompt de imagem; CTA também foi genérico.
  A correção editorial e a avaliação do usuário seguem pendentes. A segunda
  prévia foi solicitada internamente; acervo e origem usaram cópias dos mesmos
  bytes. [Peças e evidência](evals/three-business-visual-ab-2026-10-29.md).
- Estimativa pelas nove chamadas **US$ 0,19161307**, não fatura ou custo por
  peça aceita. Holds novos US$ 3,15 e anteriores US$ 6,615 foram preservados;
  total US$ 9,765. Tentativa anterior incerta não foi reenviada.
- `make ci`: **1.920 testes**, 100% linhas e branches; Ruff/formatação e mypy
  152 módulos. Prova de ponta a ponta do executor com transportes mock passou
  em `_test`/Temporal antes dos efeitos. Nenhum commit ou deploy.

## 2026-10-29 — preparação de três cenários e orientação visual

- Integrada orientação visual experimental de skills de feed/story ao percurso
  `visual_ai`, apenas desenvolvimento/teste, desligada por padrão. Migration 0060
  registra ID/hash por prévia, preserva legados e recusa downgrade com dados;
  versão e fontes são revalidadas e vinculadas ao pedido autenticado. Não integra
  briefing/legenda por skill nem seleção automática pelo WhatsApp.
- Três negócios fictícios com kit e foto CC0 foram exercitados em banco novo
  `_test` e Temporal: seis prévias com providers simulados e prova de bytes da
  foto originada de evento de imagem. Evento entra já processado, segunda prévia
  é pedida internamente e acervo contém cópia da mesma foto; não prova webhook
  Meta, escolha automática ou retrieval entre imagens diferentes.
- `make ci` aprovado: **1.920 testes, 100% linhas e branches** (9.459 statements,
  2.612 branches), Ruff/formatação e mypy em 152 módulos. Migration aplicada
  somente a bancos dedicados `_test`; nenhuma geração paga nesta preparação.
  O ensaio real e a revisão das peças ficam pendentes.

## 2026-10-29 — comparação visual com e sem skill

- Autorizado teto independente de US$ 5; duas direções textuais e duas imagens
  concluídas para feed fictício, mesma foto CC0, kit/logo e acabamento. Peças e
  prompts em `.local/evals/visual-skill-ab-20261029/`; sem publicação ou dados
  de cliente. O adapter e overlay do produto foram usados em ensaio isolado,
  não no worker. [Evidência](evals/skills-visual-comparison-2026-10-29.md).
- Estimativa por uso de **US$ 0,04643825** no total; não é fatura ou custo por
  peça aceita. Quatro holds de US$ 1,25 permanecem sem liquidação automática.
  A tentativa textual anterior segue incerta em ledger separado, não reenviada.
- Dry run e 15 testes mock passaram. Ambas as peças mostram prato apesar de
  restrição comum; a imagem com skill parece conter tecido adicional. Revisão
  pelo titular, qualidade/custo comercial e testes pelo produto continuam abertos.
  Sem alteração de código produtivo ou banco da aplicação; `make ci` não repetido.

## 2026-10-29 — ensaio pareado real interrompido

- Autorizado teto total de US$ 5 para oito chamadas de texto com casos fictícios.
  O dry run e 12 testes offline passaram. A primeira tentativa ficou `uncertain`
  e interrompeu o lote; nenhum resultado completo foi obtido e não há comparação.
- Ledger privado conserva reserva de US$ 0,625 e identidade da operação. Custo,
  uso e causa da falha são desconhecidos; a consulta posterior do modelo retornou
  HTTP 200, sem esclarecer a tentativa. Não houve reenvio, imagem ou publicação.
  [Evidência e apuração](evals/skills-paired-attempt-2026-10-29.md).
- A preparação registrou runner e entradas em `.local/evals`; sem mudanças de
  código produtivo ou banco de aplicação. `make ci` não foi repetido. Uma versão
  futura do executor deve preservar diagnóstico seguro antes de outro ensaio.

## 2026-10-29 — avaliação exploratória das skills

- Quatro casos fictícios foram usados em saídas de agentes com e sem skills e
  numa sonda isolada do baseline para três casos. As entradas e contratos diferem;
  não é comparação controlada nem prova de melhora criativa. Os resultados e a
  sonda estão no repositório `meu-braco-direito-skills` em
  `evals/2026-10-29-comparacao-exploratoria/`.
- A skill de story não esclareceu uma escolha ambígua entre serviços; foi
  ajustada e uma repetição independente perguntou qual serviço divulgar. Ambas
  as skills foram verificadas estruturalmente; a observação cobre um caso apenas.
- Pesquisa externa, integração das skills, comparação controlada com modelo e
  revisão comercial permanecem pendentes. Nenhuma chamada paga, imagem, banco ou
  código de produção alterado; `make ci` não foi repetido nesta avaliação.

## 2026-10-29 — primeiras skills editoriais em repositório separado

- Criadas instruções iniciais `instagram-feed` e `instagram-story` no repositório
  `meu-braco-direito-skills`, com quatro casos fictícios e protocolo para comparar
  com o baseline. As skills produzem briefing para revisão, não renderizam ou
  publicam, e não integram automaticamente a API ou o worker.
- Ambas passaram na validação estrutural `quick_validate`; dois exercícios
  independentes com negócio fictício pediram confirmação para serviço ausente e
  preço vencido. Links locais e espaços foram verificados. Não houve comparação
  controlada com baseline, chamada paga, teste de banco ou avaliação comercial.
  A pesquisa de concorrentes e o gate BL04.3 continuam pendentes; `make ci` não
  foi repetido porque não houve mudança de código da plataforma.

## 2026-10-29 — direção para qualidade editorial e referências

- O proprietário priorizou skills de criação de feed e story, com kit, acervo e
  contexto do negócio, antes da pesquisa de referências e da evolução da jornada.
  A pesquisa deverá combinar perfis indicados pelo cliente com descoberta
  automática de negócios semelhantes em destaque; padrões inspiram peças
  originais sem cópia. Jev é hipótese de estudo, não fornecedor escolhido.
- [Plano por fases](design/skills-e-referencias-editoriais.md), decisões, PROJECT,
  SDD e fases registram escopo, avaliação, fronteiras e questões abertas. A
  proposta de um repositório de skills não equivale a criar ou instalar um.
  O gate BL04.3 com titular e custo permanece; chamadas pagas precisam de
  autorização própria. Pesquisa e skills ainda não estão implementadas.
- Validação documental: revisão de consistência, links locais e `git diff --check`; nenhuma
  mudança de produção, chamada paga, migração, teste de banco ou homologação.
  O último CI completo continua sendo o da parte 2 abaixo.

## 2026-10-29 — BL04.2 parte 3: primeira imagem real pelo produto

- Sob autorização explícita de Café do Cedro com foto CC0/logo, teto total de
  **US$ 1** e uma imagem sem publicação, o fluxo do produto concluiu um feed
  `visual_ai` 1024×1280. Jev e OpenAI foram reais; Temporal/worker, guarda,
  claim/ledger e acabamento determinístico do kit/logo produziram JPEG privado,
  obtido pela API autenticada e S3. [Evidência](evals/bl042-first-product-image-2026-10-29.md).
- Uma chamada de imagem `gpt-image-2.5-flare-2026-09-08`, medium, retornou
  2.363 tokens de entrada (2.160 imagem/203 texto) e 378 de saída. Estimativa
  visual: **US$ 0,029635**; duas interpretações Jev somam **US$ 0,000066**;
  total **US$ 0,029701** estimados. Uso não é fatura: a reserva visual de
  **US$ 0,99** permanece `uncertain`, `actual_usd_micros=NULL`, mesmo com run
  terminado e prévia concluída. Não comprova margem ou custo por peça aceita.
- A primeira interpretação não informou formato e o baseline criou story.
  O wrapper de autorização barrou o tamanho antes do delegate HTTP, com zero
  chamadas de imagem demonstradas pela execução única. Conferência do hash
  original/preparo e reprodução dessa barreira sustentaram reconciliação da
  reserva antiga em zero e término explícito do run com efeito resolvido,
  preservando tentativa, marcadores e auditoria. Uma nova origem esclarecida
  como foto/feed e legenda gerou a imagem sob a mesma autorização; não houve
  edição manual de roteiro ou repetição de imagem com resultado desconhecido.
- Prévia `7cda1858-8b68-4350-8734-dc9f4ca115d2` concluída, run `finished`,
  candidata pendente e publicação nula. Hash do JPEG privado:
  `18ee9ae8fe0edcee080fd6d2506b03c18ac4b95fdfa3bef17ba31fe12186e427`.
  Ingresso/prova de canal Meta foram sintéticos e a entrega da candidata foi
  simulada; a execução não comprova WhatsApp completo ou homologação Meta.
- Migration 0059 aplicada ao banco local da aplicação para a execução autorizada.
  Flags persistentes continuam desligadas, sem novos grants ou mudanças no código
  de produção. A autorização é delimitada e não habilita chamadas recorrentes.
  As provas C08/C09 continuam na suíte anterior; uma imagem não revalida todos
  esses cenários. C10 permanece adiada e estados sem prova ficam bloqueados.
- PROJECT, SDD, DECISIONS, fase ativa, índices, README/operação e contratos
  técnicos atualizados. Próxima fatia: **BL04.3**, revisão de feed e conjunto
  post/story com qualidade/custo por peça aceita; depois **BL05**, WhatsApp como
  jornada principal de prévia/ajuste/aprovação e proatividade.
- Validação dirigida aprovada: **94 testes unitários**, `make lint types` e mypy
  em 151 módulos. Com modo `disabled`, flag desligada e limites zero, owner
  consultou a prévia e baixou hash idêntico; acesso anônimo retornou 401.
  Processos temporariamente habilitados encerrados. O `make ci` de **1.914 testes**
  e **100% de linhas/branches** abaixo é o último CI completo, da parte 2 e do
  mesmo código, não repetido nesta execução operacional. Nenhum novo resultado
  de suíte foi inferido da chamada paga.

## 2026-10-29 — BL04.2 parte 2: caminho visual completo conectado

- Persistência/API acrescentam `generation_mode=visual_ai`, distinto de `local`
  e `visual_fake`, com identidade de pedido/fingerprint próprios. A migration
  0059 conserva os registros existentes, exige fingerprint visual e recusa
  downgrade com linhas reais; foi aplicada somente ao banco dedicado `_test`.
  Sem migração do banco da aplicação, novas roles ou grants.
- `DatabaseVisualGenerationRunner` liga pedido, preparo das fontes, guarda
  concreta, reserva por tenant/agregado, claim única, adapter OpenAI, acabamento
  do kit e commit privado por versão/fence/hash. O modo da guarda/claim precisa
  corresponder à prévia persistida; imagem real não é rotulada como simulação.
- Opt-in separado de configuração isolada do adapter:
  `VISUAL_AI_EXECUTION_ENABLED=false` e reserva por tentativa zero por padrão.
  Habilitar exige desenvolvimento/teste, modo OpenAI, chaves de provedor e
  criptografia, aceite único C01 e reserva positiva dentro de ambos os tetos
  mensais. A API usa apenas o pool owner; o worker exige seu pool correlator
  restrito. Configuração incompleta não aciona placeholder local.
- Dispatcher inicia workflow visual com ID estável por prévia, rejeição de
  duplicata e lease de 12 minutos. Activity com prazo de dez minutos, espera de
  agendamento de um minuto e tentativa única. Confirmação perdida ou lease
  vencida não autoriza redispatch do efeito; resultado incerto mantém run/hold.
  Recuperação somente encerra admissão após prova de ausência de tentativa e
  reserva, inclusive não vinculada, e commit terminal da prévia confirmado.
- `StaticPreviewWorkflow` conserva IDs/tempos antigos. A espera da candidata é
  ampliada pelo patch Temporal `visual-preview-wait-v1`, preservando replay.
  A seleção automática de item/fontes exige Jev com credencial/orçamento
  existentes; correspondência lexical não substitui a interpretação.
- C06–C09 e leitores de candidata/consentimento/continuidade/retenção cobrem
  `visual_ai`. Prévias concluídas, versão/hash e proveniência permanecem para
  revisão privada mesmo com execução visual desligada, conservando acesso e
  direitos. Criação admitida conclui após vencimento financeiro; novos inícios
  e publicação exigem plano. Bloqueio explícito, patrocínio revogado e perda de
  identidade continuam impedimentos distintos.
- Web reconhece o modo visual real nos contratos/estados sem tratar simulação
  como geração de IA; laboratório manual continua ferramenta interna DEV.
  PROJECT, SDD, DECISIONS, fase ativa, índices, operação e contratos técnicos
  registram a entrega e deixam a **parte 3** como próxima fatia: primeira chamada
  paga pelo produto, com fontes/credenciais e teto explicitamente autorizados.
- Validação: `make ci` aprovado com **1.914 testes**, **100% de linhas e
  branches** (9.394 statements, 2.582 branches), Ruff/formatação e mypy
  (151 módulos). Web: **375 testes**, **100% nas quatro métricas**, build/formatação
  e **quatro jornadas Chromium** na árvore final (conteúdo local/IA, laboratório e
  aceite). Compose validado sem resolver/imprimir segredos e `git diff --check`
  aprovado nos dois repositórios. Testes novos percorrem API → dispatcher →
  Temporal → runner/guarda → adapter real com transporte HTTP simulado →
  acabamento → revisão privada; PostgreSQL `_test` e Temporal locais,
  fontes/interpretação/storage simulados. Cobrem modo/versão/hash, orçamento,
  continuidade/preservação, resultado incerto e ausência de nova submissão.
  Nenhuma chamada paga nesta entrega. C10, varredura de recuperação e limpeza
  física de PUT incerto continuam evoluções delimitadas, sem desbloqueio por
  inferência nem autorização adicional de gasto.

## 2026-10-29 — BL04.2 parte 1: guarda concreta para a próxima conexão visual

- `DatabaseVisualEffectGuard` e `GuardedVisualSubmissionClaims` implementam
  prova owner de fontes/aceite/run, reserva por tenant/agregado, claim durável
  única com acesso/financeiro revalidados e commit privado por versão/fence/hash.
  Sessões mantêm suas roles e commits separados, sem novos grants ou tabelas.
  O run conserva fontes entre as transações; não há rede sob row lock.
- `admitted_visual_run` envolve o orquestrador inteiro. `effect_resolved` distingue
  efeito terminado de custo conhecido: dinheiro incerto continua reservado.
  Confirmações perdidas de reserva/claim/arquivo conservam prova/hold e objetos
  possivelmente referenciados. Resposta conhecida tardia não vence fence novo
  e encerra a substituta antes de liberar alterações pendentes.
- Edição/revisão de roteiro agora enfileiram comandos, preservando a versão
  atual até o término das criações. Aplicação acontece em nova transação
  proposta → visual após o commit de finish; nunca visual → proposta. Autoria
  é conservada. Alteração de outra fonte já pendente/falhada impede novo comando
  conflitante no laboratório, que conserva formulário para retry.
- Esclarecimento do proprietário: a IA cria roteiro a partir do WhatsApp/contexto;
  o cliente revisa a peça e pede ajustes. Editor manual continua só no laboratório
  DEV. A web mostra espera/falha e consulta aplicação sem antecipar sucesso;
  `pending_change` é opcional nos contratos. Ajuste automático WhatsApp segue BL05.
- `BillingProcessor.save` participa do comercial antes de alterar acesso.
  Revogação de patrocínio já usava `clock_timestamp()` corretamente; regressão
  comprova revogação em transação antiga aplicada após admissão. Usuário/membership
  são revalidados sem criar escritores ou grants de active/papel.
- C05: canal/telefone atuais deixam de compor a identidade da fonte atribuída,
  e a leitura não depende do ator atual do vínculo. Mesmo com relink por outro
  owner válido, a criação original termina e a entrega usa o novo destino.
  Origem exige asset/event do negócio, owner ativo, estado processado e aceite;
  nenhuma mensagem não atribuída ganha origem retroativa.
- `authorize_visual_copy` concentra a validação de fato/texto/CTA antes existente
  no preparo e agora também na guarda. A prova leva o limite factual/proposta/
  preço/promoção para comparação de relógio real na claim/commit após locks,
  evitando iniciar gasto com informação vencida durante espera.
- Rollout: drenar fila/criações com fingerprints antigos antes do novo worker.
  Concluídas preservam revisão pela prova histórica, sem reescrever hashes.
- PROJECT, DECISIONS, SDD geral, fase ativa, índices e
  [protocolo da guarda](design/BL04-effect-guard.md) registram escopo e sequência.
  Mudanças já staged da fatia anterior foram preservadas; nenhum commit/push.
- Próxima entrega delimitada: **parte 2**, modo real explícito na persistência/API
  e conexão dispatcher/worker/runner com percurso simulado; **parte 3**, primeira
  chamada real controlada com fontes, credenciais e teto de gasto explícitos.
  C10, varredura fora do redispatch e limpeza de PUT incerto seguem operacionais,
  mantendo exceções bloqueadas. Nenhum provedor real foi ligado nesta parte 1.
- Validação final: `make ci` aprovado com **1.836 testes**, **100% de linhas e
  branches** (9.284 statements/2.550 branches), Ruff/formatação e mypy (149 módulos),
  PostgreSQL `_test` com logins restritos e Temporal locais. Web: **365 testes**
  com **100% nas quatro métricas** (1.609 statements/2.142 branches/653 funções/
  1.513 linhas), build/formatação e três jornadas Chromium (laboratório pendente,
  conteúdo e aceite). As primeiras execuções web tiveram timeouts em testes
  existentes sob concorrência e passaram sem alterar limites com `--maxWorkers=1`.
  Links locais dos 13 documentos e `git diff --check` conferidos. Caches uv/mypy
  isolados em `/private/tmp`; somente fontes fictícias e providers/storage/HTTP
  simulados, sem chamada paga ou banco da aplicação.

## 2026-10-29 — BL04.2: recuperação sem reserva e provas de concorrência

- O renderer simulado recupera admissão obsoleta/falhada sem tentativa financeira:
  sob locks prévia → ledger tenant, a role correlator comprova ausência de tentativa
  e reserva (inclusive não vinculada), torna a prévia terminal e audita. Só após
  confirmar o commit a role owner conclui o run com o ator/fence originais e aplica
  mudanças elegíveis. Sem tabelas, grants, roles ou efeitos pagos novos.
- Crash e confirmação perdida repetem somente a reconciliação, com prova durável
  e auditoria sem duplicação. Um worker atrasado não reserva nem conclui; uma
  duplicata viva não falha o original. Reserva existente/incerta impede liberação,
  e confirmação perdida da liquidação conserva a admissão bloqueante.
- Reserva e claim usam tempo real em nova instrução após os locks. A reserva
  revalida também após aguardar orçamento; prazo vencido reverte tentativa, reserva
  e agregado. Testes cobrem locks de prévia, ledger tenant e agregado OpenAI.
- Provas integradas de admissão owner → tentativa correlator exercitam a última
  reserva concorrente por tenant/agregado, retenção de custo incerto e ajuste
  tardio sem crédito duplicado. Selecionar a categoria OpenAI no ledger sintético
  não constrói adapter nem chama fornecedor.
- Provas de kit/logo demonstram upload imutável sem alterar a fonte confirmada,
  serialização de draft/confirmação, espera dos runs, bloqueio de novos inícios,
  cancelamento da fila e revisão da prévia com o logo anterior.
- PROJECT, DECISIONS, SDD geral, fase ativa e desenho de atomicidade registram
  escopo e limites. Backend/web estavam limpos ao começar; instruções e SDDs da
  web foram consultados, sem mudança de contrato/API ou arquivos web.
- Permanecem: edição/revisão de roteiro, transições de acesso, recuperação de PUT
  incerto de logo pendente, coordenação global e resultados com reserva/objeto
  incertos. O serviço de recuperação participa do redispatch e de falha conhecida;
  registros fora dessa fila ainda exigem invocação interna explícita, sem varredura
  automática ou ação web/staff. C10 e retenção pós-encerramento seguem adiadas.
- Validação final: `make ci` aprovado com **1.688 testes**, Ruff/formatação e mypy
  (146 módulos); **100% de linhas e branches** (8.989 statements e 2.462 branches),
  sem novas exclusões. PostgreSQL `_test` com logins restritos e Temporal locais,
  fontes fictícias e storage/provedores simulados; nenhum banco da aplicação,
  chamada paga ou homologação externa. Links locais e `git diff --check` aprovados.
  Caches uv/mypy isolados em `/private/tmp` por restrição do ambiente. A web não
  mudou e suas suítes não foram repetidas.

## 2026-10-29 — Recuperação staff C10 adiada

- O proprietário decidiu registrar e implementar futuramente a recuperação de
  pendências de autores sem acesso, na evolução de gestão de acesso/suporte.
  Essa exceção administrativa não bloqueia o encerramento da fatia simulada já
  validada de admissão, continuidade financeira e preservação.
- A regra C10 de recuperação exclusiva de staff e a proteção que impede outro
  owner de assumir/descartar a pendência continuam vigentes. Até a entrega futura,
  a exceção permanece bloqueada; nenhuma função privilegiada, grant, aplicação
  automática ou troca de autoria foi autorizada.
- PROJECT, DECISIONS, SDD, fase ativa, índices e designs registram a prioridade.
  A proposta de suporte fica como referência futura, sem aprovação pendente que
  interrompa a próxima fatia de coordenação. Os demais gates da BL04/provedor real
  permanecem; o adiamento não declara a fase inteira ou a v0 concluída.
- Alteração somente documental, preservando código/testes existentes. Validação:
  links locais, coerência das referências, hashes de código/configuração/testes
  e `git diff --check`. Não repetidas suítes ou chamadas externas: a evidência
  anterior continua `make ci` com 1.642 testes e 100% de linhas e branches.

## 2026-10-28 — BL04.2: admissão e continuidade com provedor simulado

- A admissão `visual_fake` valida proposta, fontes/fingerprint, usuário ativo,
  membership, aceite e plano sob as travas existentes, na ordem proposta → visual
  → comercial. O run e a auditoria são transacionais; a reserva/fence permanece
  em outra transação com a role correlator. Replay ou resultado incerto não
  autorizam segunda execução. Provedor real continua desconectado.
- C08 no recorte visual simulado: vencimento financeiro após admissão permite
  concluir, consultar e entregar a prévia privada. Novas criações e publicação
  continuam bloqueadas. Identidade revogada, bloqueio financeiro e revogação
  explícita de patrocínio não recebem a exceção de vencimento.
- C09: prévias concluídas, proposta, versões do roteiro e snapshots referenciados
  permanecem preservados após os prazos de uso/aprovação. Download privado não
  exige atualizar fatos ou renovar plano; publicação conserva seus gates.
  Entrega de candidata ainda exige versão/estado atuais do roteiro para não
  combinar arte histórica com legenda nova. URLs assinadas continuam temporárias.
- Limpeza conserva tentativas visuais iniciadas e resultados incertos, assim
  como artefatos com chave/hash conhecidos, inclusive leases legadas de purge.
  Drenar workers antigos e conciliar `purging` antes do rollout; não há recuperação
  de bytes já apagados nem política nova de exclusão após encerramento.
- C10 parcial: outro owner não substitui falha nem descarta foto pendente do
  autor original. As roles existentes impedem staff sem membership de recuperar
  a pendência. A [proposta restrita](design/BL04-staff-recovery-review.md), com
  metadados/cancelamento auditado, aguarda aprovação explícita antes de ampliar
  capabilities; nenhuma migration, função privilegiada ou grant foi adicionado.
- Backend e web começaram limpos; instruções/SDDs da web foram consultados.
  A web já usa a listagem e o download privado da API, sem filtro local de plano
  ou prazo; não precisou de alteração neste recorte.
- Validação final: `make ci` passou com 1.642 testes, Ruff/formatação e mypy;
  100% de linhas e branches (8.942 statements e 2.446 branches), sem excluir
  módulos produtivos. PostgreSQL `_test` com logins restritos e Temporal locais;
  efeitos externos simulados, sem banco da aplicação ou provedor pago. Caches
  uv/mypy isolados em `/private/tmp` devido às restrições do ambiente/cache local.
  Links locais da documentação e `git diff --check` também conferidos.
- Permanecem: recuperação staff, coordenação dos demais escritores e da revisão
  por outro owner, continuidade do renderer local legado, prova global de locks
  e recuperação entre commits, guarda/worker visual real e gates BL04.3/BL05.

## 2026-10-28 — Reconciliação de documentação e decisões de continuidade

- PROJECT, SDD, fases, designs, operação e READMEs dos dois repositórios foram
  alinhados ao código e às decisões vigentes. O registro DECISIONS concentra
  produto aceito, implementação pendente e perguntas já respondidas.
- Retiradas das seções normativas as instruções antigas de permissões por
  fornecedor, retenção/exclusão de envios WhatsApp e propostas de grants/holds
  superadas. Jev/retrieval opcional no worker, aceite único, 0057/0058 e os
  limites do fluxo visual simulado são descritos sem tratá-los como homologação.
- O proprietário confirmou C08/C09/C10: concluir criação iniciada se o plano
  vencer e permitir revisão privada, bloqueando novas criações/publicação;
  preservar prévias sem expiração com conta ativa; recuperação de pendência
  cujo autor perdeu acesso exclusivamente por staff, com ação registrada.
  As três regras estão aprovadas e ainda precisam de implementação.
- O prazo de exclusão após encerramento da conta foi adiado para essa fase;
  não implementar exclusão automática nesta etapa. URL assinada, validade de
  fatos, preservação do arquivo e aprovação permanecem conceitos distintos.
- Preservados 52 snapshots backend e quatro frontend, com originais conferidos
  byte a byte e índices de procedência. Changelogs, auditorias e evals datados
  conservam seus registros; a pesquisa de IA/skills antiga aponta ao original.
- Validação documental: 408 links/âncoras locais, integridade dos 56 snapshots,
  coerência das referências e `git diff --check`. Apenas Markdown alterado;
  código, testes, configurações, bancos e serviços não foram modificados.
  Suítes de aplicação não foram repetidas nesta alteração documental.
- Próxima implementação: C08/C09/C10 e coordenação BL04.2 com mocks antes de
  conectar o provedor visual real. Franquias e qualidade/custo seguem BL04.3/F07;
  jornada automática, ajustes e proatividade seguem BL05.

## 2026-10-28 — Aceite único do serviço na contratação

- POST por negócio registra o aceite explícito do aviso versionado, com hash,
  owner, data, auditoria e replay idempotente. A contratação não cria checkout
  sem o aceite atual; assinatura e patrocínio seguem fontes próprias de acesso.
- O contrato substitui permissões individuais de texto, imagem, interpretação
  e transcrição. A web remove os controles de WhatsApp e Informações e
  preferências; contas existentes usam o mesmo check em Plano e acesso.
- Consentimentos antigos não são reescritos ou reativados. Novos pedidos
  editoriais usam uma geração contratual distinta; trabalhos antigos não herdam
  o novo aceite. Mudanças e gerações visuais pendentes impedem o primeiro aceite.
- Desconexão do WhatsApp continua própria do canal; não retira o contrato.
  Configuração de fornecedores, RLS, plano, orçamento e aprovação de publicação
  continuam internos. Nenhuma migration nova ou chamada paga nesta entrega;
  a migration 0058 já existente foi aplicada somente ao banco `_test`, que
  ainda estava na 0057. Validação completa usa PostgreSQL temporário em memória,
  migrations até o head, RLS e logins restritos, além do Temporal local.
- Validação backend: suíte completa com 1.583 testes aprovados; após o relatório
  de cobertura, uma rodada complementar de 24 testes aprovou sete casos novos e
  completou 100% de linhas e branches (8.871 statements e 2.412 branches), sem
  excluir módulos produtivos. Ruff/formatação e mypy passaram. Os dados de dois
  testes visuais antigos foram alinhados ao vínculo com telefone verificado.
- Web: 360 testes, cobertura integral nos quatro critérios, TypeScript, build,
  formatação e três jornadas Chromium com APIs simuladas aprovados. Isolamento
  por negócio, replay, histórico recusado, mudança de vínculo e ausência de
  permissão individual foram exercitados sem chamadas pagas.
- Permanecem: termos comerciais definitivos, integração visual real BL04.2,
  qualidade BL04.3, jornada BL05 e homologação Meta/staging.

## 2026-10-28 — Preservação dos envios e continuidade após troca de número

- A migration 0058 preserva materiais e eventos associados sem expiração,
  rejeitando pedidos ou leases de remoção pendentes até revisão. A limpeza de
  status, mensagens não atribuídas e uploads órfãos permanece separada.
- A API recusa exclusão de materiais WhatsApp de todos os tipos. A edição e
  remoção de fotos desatualizadas do acervo continuam disponíveis.
- O processamento de materiais associados e a entrega simulada continuam
  durante a troca de número e usam o novo vínculo. O envio real de prévias ou
  aprovações não está implementado; aceite único por negócio também é separado.
- Testes direcionados em PostgreSQL descartável, com RLS e roles restritas;
  nenhuma chamada paga ou real à Meta. A migration foi aplicada à base local
  após pausa dos processos, verificação de claims e backup privado; API e
  workers foram reconstruídos e reiniciados.

## 2026-10-28 — Troca de número durante o processamento

- O proprietário definiu que um material já enviado continua sendo processado
  para o mesmo negócio se houver troca de número. Após a troca, a prévia e o
  pedido de aprovação devem ir para o novo número ativo; o cliente não precisa
  esperar a conclusão do processamento para trocar.
- Decisão registrada; o envio para o número ativo e a continuidade após a
  troca ainda não foram implementados e validados no percurso completo.

## 2026-10-28 — Materiais enviados como contexto durável

- O proprietário definiu que o material enviado pelo cliente deve ser
  preservado para contexto e que enviar outra foto é a saída para uma peça de
  que ele não gostou. A expiração automática da foto que motivou a exceção de
  sete dias deixa de ser premissa de produto.
- A interface do histórico já não oferece exclusão de fotos; seu teste passou
  com 29 casos. A API recusa a exclusão de fotos; passaram sete testes
  unitários e quatro testes de integração em PostgreSQL temporário isolado. A
  retenção automática permanece. A [proposta técnica](design/BL04-whatsapp-durable-materials.md)
  descreve o restante da mudança.
- A preservação durável ainda não foi implementada: o código mantém retenção e a
  cópia de fotos do WhatsApp para o acervo é manual. Memória ou skills por
  negócio também não são construídas automaticamente. Nenhuma estrutura ou
  dado foi removido nesta revisão. O proprietário esclareceu que a exclusão de
  fotos permanece no acervo para retirar imagens desatualizadas; no histórico
  do WhatsApp não haverá opção de excluir fotos. O comportamento após o
  encerramento da conta segue para definição.

## 2026-10-28 — Coordenação visual aprovada para desenvolvimento com mocks

- O proprietário aprovou desenvolver e testar a coordenação de geração e
  alterações com travas e ledger existentes, sem criar tabelas nem ampliar
  permissões. A geração real permanece desligada; a retenção de fotos do
  WhatsApp ainda exige uma solução técnica revisada.
- A autorização não substitui a revisão automática nem habilita o POST de
  aceite rejeitado. A revisão automática também rejeitou a extração proposta
  da barreira de geração; nenhuma mudança correspondente foi aplicada.
- Testes diagnósticos na base `_test`, sem rede, reproduziram a inversão entre
  as travas visual e comercial e verificaram que edição de roteiro ou exclusão
  de material WhatsApp podem tornar a prévia indisponível. O primeiro ensaio de
  roteiro usa prévia local sintética, não geração real por IA. As evidências e
  os limites estão no SDD; a correção e a retenção ainda não estão implementadas.

## 2026-10-28 — BL04.2: validação de integração e revisão de bloqueios

- Um teste sintético encadeia briefing, foto, kit, preparo do pedido, reserva e
  adapter de imagem com `httpx.MockTransport`. A resposta, o armazenamento e a
  guarda são simulados; não há rede nem cobrança. Isso valida o encaixe dos
  componentes, não a atomicidade nem a integração ao fluxo do cliente.
- Um teste independente demonstra a visibilidade das evidências de operações
  em andamento com as roles reais e o isolamento entre tenants. Não prova a
  autenticidade completa dos eventos nem autoriza reativar capacidades.
- A revisão automática rejeitou o POST de aceite com reativação de permissões
  legadas por risco de ativação e verificações ainda não comprovadas. O endpoint,
  a tela e os controles existentes permanecem como estavam. A proposta de
  coordenação sem novos grants continua em revisão e não habilita a geração real.
- Validação: ambos os testes direcionados passaram em `_test`, com Ruff; não
  houve chamada paga ou alteração do banco de desenvolvimento.

## 2026-10-28 — Migrations locais até 0057

- Após revisão, o proprietário aprovou aplicar a sequência 0051, 0053, 0054,
  0055, 0056 e 0057 e revisar os controles antigos de IA depois. A base local
  está em `0057_one_business_per_tenant`, com unicidade por organização e
  tabela de aceite; o aceite único ainda não está ligado à jornada.
- Um backup privado posterior à limpeza foi restaurado e migrado em base
  isolada antes da atualização local. Filas, efeitos incertos e Temporal foram
  verificados; API e workers foram pausados e retomados. Foram confirmados
  histórico, RLS e permissões relevantes da tabela de aceite, além de 200 em
  `/health/ready` e `/docs`. A restauração em teste não validou owner/ACLs e o
  backup não inclui objetos ou estado Temporal.

## 2026-10-28 — Limpeza local autorizada de negócios de teste

- O proprietário autorizou remover `Local Spark - validacao local` e `Local
  demo shop`. Os dois registros e suas duas respostas de idempotência foram
  removidos em uma única transação com pré-condições, sem cascata; organização,
  auditorias, eventos processados e patrocínio revogado foram preservados.
- Antes da alteração, foi criado backup privado do PostgreSQL, restaurado em
  base temporária; a limpeza foi validada na cópia. O backup não inclui o
  armazenamento de objetos nem o estado do Temporal. A base permanece em 0050;
  nenhuma migration foi aplicada nesta operação.

## 2026-10-28 — Proteção de um negócio por organização

- Com aprovação do proprietário, a API recusa nova criação com
  `BUSINESS_ALREADY_EXISTS` e serializa pedidos simultâneos por organização;
  replay idempotente e conflito de conteúdo são preservados, sem gravação
  parcial ao recusar a criação. A migration `0057` acrescenta unicidade por
  organização e interrompe antes de mudar o banco se encontrar duplicatas.
- A migration foi aplicada somente à base `_test`; a base de desenvolvimento
  segue em `0050` e contém uma organização com dois negócios. A decisão sobre
  esses registros e a aplicação local das migrations permanece pendente. A
  prontidão exige que a base esteja no head do código.
- Os testes antigos que usavam múltiplos negócios por organização foram
  adaptados para contas distintas, preservando os testes de isolamento. Não
  houve chamada paga nem alteração de assinaturas.
- A violação da restrição por um processo antigo concorrente é convertida para
  o mesmo erro de negócio, com rollback da operação no savepoint. Passaram 23
  testes de integração de cadastro e onboarding, 23 unitários relacionados e
  33 testes de integração adaptados. O CI completo passou com 1.530 testes e
  100% de cobertura, além de Ruff e mypy.

## 2026-10-28 — Uma organização por negócio

- O proprietário definiu uma conta e uma organização para cada negócio. Assim,
  a cobrança já vinculada à organização poderá ser reaproveitada. A proposta
  anterior de adaptar as tabelas de cobrança para vários negócios foi superada.
- A [revisão atual](design/one-business-per-organization.md) apresenta a
  garantia da regra e registra que há uma organização local com dois negócios
  e patrocínio histórico inativo. Nada foi alterado na base; o tratamento dos
  dados existentes e a restrição de unicidade dependem de revisão e aprovação.

## 2026-10-28 — Transição para aceite único: concorrência

- As alterações existentes de autorização de WhatsApp, transcrição e Jev passam
  a compartilhar o bloqueio transacional por negócio já usado pelo aceite. Isso
  evita que uma delas ocorra simultaneamente ao registro do aceite; não muda
  a decisão do cliente nem altera tabelas ou credenciais.
- Validação: quatro cenários de concorrência passaram na base `_test`, sete
  testes unitários relacionados e Ruff passaram. Nenhum provedor foi chamado.
  O POST do aceite e sua integração à web
  continuam pendentes, assim como o tratamento dos registros antigos e a
  cobrança por negócio. A migration 0056 não foi aplicada à base local. A
  proposta de cobrança foi detalhada para revisão, sem executar migrações.

## 2026-10-28 — Decisão: cobrança e aceite por negócio

- O proprietário definiu cobrança e aceite separados por negócio, mesmo quando
  a mesma pessoa possui vários negócios. A implementação ainda cobra por
  organização; nenhuma alteração de banco, cobrança ou integração foi feita.
- A [proposta de revisão](design/review-billing-and-agreement-per-business.md)
  compara o aceite histórico com `0056` e descreve alternativas de cobrança para
  o proprietário decidir antes da implementação. O proprietário aprovou usar
  `0056` e preservar `consents`; a integração ainda está pendente. Os controles
  de IA de Sobre meu negócio deverão sair junto com a jornada de aceite único
  funcional. O proprietário esclareceu que, na jornada comercial inicial,
  o WhatsApp será conectado após contratação e aceite; não se propõe uma fila
  especial para mensagens anteriores ao aceite.

## 2026-10-28 — IA como parte do serviço contratado

- O proprietário corrigiu a jornada: não exigir que o cliente escolha OpenAI,
  TypeSafe, imagem ou transcrição como ativações separadas. A contratação deve
  explicar o uso de IA e registrar uma única versão aplicável do serviço.
- Contas de teste existentes devem conhecer e aceitar os termos atualizados uma
  única vez antes do uso. Os termos anteriores de validação local não são
  convertidos silenciosamente. Preservar registros/tabelas e controles de acesso,
  orçamento, direitos sobre material e aprovação de publicações.
- O proprietário confirmou que a transcrição por IA de áudios enviados também
  integra o serviço, sem confirmação separada. A implementação anterior que
  tentava ativar as capacidades em conjunto foi rejeitada pela revisão automática
  enquanto os gates integrados ainda não estavam validados.
- Os gates por fornecedor permanecem no backend até a substituição funcional;
  essa decisão não torna a geração visual real pronta para clientes.
- Foi preparada a leitura versionada e uma transação interna de aceite por
  negócio, testada em `_test`; o POST e a tela única ainda não estão conectados.
  A confirmação explícita inclui transcrição de áudio. A entrada do WhatsApp
  pode marcar mensagem sem aceite como falha definitiva. A decisão posterior
  determina conectar o canal após contratação e aceite, sem criar fila especial
  para mensagens anteriores; os dados locais existentes seguem em revisão.
  A migration 0056 não foi aplicada à base de desenvolvimento. Documentos
  apresentados seguem como validação local.
- A primeira ativação conjunta foi rejeitada pela revisão automática por falta
  de decisão explícita sobre áudio e gates integrados; o proprietário confirmou
  a inclusão do áudio e a alternativa reduzida foi testada, mas não exposta.
  A retirada de um novo endpoint de desconexão também foi rejeitada; a corrida
  identificada nele foi corrigida e testada com o mesmo lock por negócio.
- Validação: `make ci` passou com 1.513 testes e 100% de cobertura; a web passou
  com 353 testes e 100% de cobertura. Não houve chamada paga de IA nesta rodada.

## 2026-10-28 — Acervo: quarentena e recuperação do negócio

- O autor pode descartar um upload de resultado desconhecido após vencer sua
  reserva e reenviá-lo com nova operação; a chave antiga permanece privada e
  indisponível. PUTs novos usam uma tentativa e prova durável; registros legados
  sem prova não são considerados seguros para retomada ou exclusão.
- A migration 0055 protege a quarentena no banco contra transições de workers
  antigos. Isso não encerra efeitos externos já em andamento nem prova que
  objetos legados excluídos não reapareçam; drenagem e reconciliação são
  obrigatórias. A limpeza física da quarentena e o cancelamento por outro owner
  seguem pendentes. As migrações foram testadas somente na base `_test`.
- Validação da rodada: `make ci` passou com 1.462 testes e 100% de cobertura de
  linhas e branches; a web passou com 336 testes e 100% de cobertura.

## 2026-10-28 — Cancelamento de propostas editoriais após reautorização

- O lock de negócio e uma geração de consentimento impedem reativar propostas
  enfileiradas para OpenAI antes de uma retirada, mesmo após nova concessão.
  Propostas antigas sem prova não são enviadas ao provedor; o histórico não é
  apagado e o processamento local independente continua. A autorização
  Jev/TypeSafe permanece separada da OpenAI.
- A espera da retirada editorial foi retirada da implementação: uma cascata pode
  apagar a proposta que servia como prova do efeito ainda em andamento. A revisão
  automática rejeitou o grant de leitura para a tabela de uso sem revisão de RLS
  e rejeitou também uma reversão combinada de barreiras na prévia; por isso a
  migração 0051 e seus campos de proteção permanecem sem emissor ativo. A retirada
  atual continua imediata, sem prometer espera. A geração real segue bloqueada.
- Implantação mista com workers antigos é insegura: parar tráfego e workers,
  aplicar as migrações e iniciar versões que conheçam o epoch antes do uso.

## 2026-10-28 — BL04.2: execução Temporal de imagem

- Workflow separado com timeout próprio e no máximo uma tentativa, sem alterar
  o histórico de `StaticPreviewWorkflow`. Teste com Temporal real confirma que
  uma falha da activity não repete o efeito. O worker ainda não o registra e
  nenhum provedor foi conectado; a guarda de fontes continua pendente.

## 2026-10-28 — BL04.2: acabamento simulado e ensaio de imagem sintética

- Proprietário definiu que a expiração da retenção de uma foto WhatsApp deve
  aguardar uma geração já iniciada e excluir a origem em seguida; resultado
  incerto permanece em verificação. Prévia concluída continua para revisão após
  excluir a origem. A mesma espera vale para retirar autorização de WhatsApp
  ou de IA de texto durante geração visual. Essas regras ainda não estão implementadas.
- Se a retenção da foto e a própria prévia vencerem durante a geração, o
  proprietário decidiu manter a prévia por sete dias após a conclusão. A regra
  também aguarda implementação.
- A inclusão de foto no acervo reserva a mudança antes do upload e aguarda as
  criações admitidas. Upload com resultado incerto permanece privado e bloqueia
  o negócio; o cliente é orientado a procurar suporte, pois a reconciliação desse
  caso ainda não foi implementada. A proteção de fontes WhatsApp segue pendente.
- Um teste de integração usa Temporal e PostgreSQL reais para percorrer o fluxo
  sintético até a revisão de uma prévia simulada com kit; não chama Meta ou OpenAI.
- Validação final: `make ci` passou com 1.444 testes e cobertura de 100% de
  linhas e branches. Os testes de interface da coleção passaram (28 casos),
  assim como a verificação de tipos do frontend.
- O worker `visual_fake` prepara referências e aplica o acabamento do kit sobre
  uma cena neutra, mantendo marca de simulação. Não gera imagem com IA e não
  habilita o fornecedor real para dados de clientes.
- Uma chamada OpenAI isolada foi autorizada até US$ 1 e executada uma única vez
  com fixture fictícia e foto CC0. O uso estimado foi US$ 0,020615; resultado,
  limites e evidência estão em [evals](evals/bl042-synthetic-brand-finish-2026-10-28.md).
  Isso não é integração real nem prova de fatura ou custo por cliente.

## 2026-10-28 — Número WhatsApp por negócio

- Decisão de produto: a versão inicial terá um número WhatsApp ativo de cliente
  por negócio. Suporte a vários números é uma evolução futura; o compartilhamento
  de histórico e as regras de mensagens serão definidos nessa fase.
- A decisão não restringe contas proprietárias na web nem resolve a limitação
  já identificada para alterações pendentes entre proprietários diferentes.
  Apenas documentação alterada; nenhuma integração real foi homologada.

## 2026-10-28 — Espera para alterações durante criação visual simulada

- A decisão de mudança imediata foi substituída: pedidos de alteração aguardam
  criações já iniciadas; trabalhos na fila são cancelados e novos inícios ficam
  bloqueados. A prévia concluída permanece identificada para revisão.
- O modo simulado cobre parcialmente contexto editorial, catálogo, confirmação de kit e
  alteração/exclusão de fotos do acervo. Fila e falhas são persistidas; a
  interface mostra espera e acompanha o resultado.
- Limitações: outros escritores de fontes, remoção física automática em todos
  os casos, pedidos de outro proprietário e geração real seguem pendentes.
  A revisão automática rejeitou a troca temporária de identidade na sessão por
  risco de vazamento de autorização; não foi aplicada nem contornada.
- A retenção passou a usar a chave de objeto efetivamente registrada na prévia;
  isso corrige a remoção de arquivos sob diretórios de tentativa. Objetos sem
  chave persistida após resultado incerto ainda exigem reconciliação própria.
- Validação: `make ci` passou com 1.363 testes e 100% de cobertura de linhas e
  branches. A migração `0050_visual_pending_changes` foi aplicada à base `_test`
  e ao banco local de desenvolvimento. Nenhuma chamada paga foi realizada.

## 2026-10-28 — BL04.2: decisão de aguardar criações em andamento

- O proprietário substituiu a decisão de alteração imediata: solicitações de
  mudança de kit ou contexto e exclusão/alteração de foto aguardam o término
  das criações já iniciadas. Enquanto pendentes, a fila ainda não iniciada é
  cancelada e novas criações não começam; depois a mudança é aplicada.
- A retirada da autorização mantém a regra de espera e a prévia concluída
  durante essa espera permanece disponível. A prévia concluída antes da mudança
  de fonte também permanece disponível para revisão e deve ser identificada como
  anterior à alteração; publicação segue os direitos e a aprovação aplicáveis.
- Esta entrada registra decisão, não implementação. Os testes anteriores do
  simulador cobrem a regra substituída e ainda precisam ser atualizados.

## 2026-10-27 — BL04.2: orçamento agregado e endurecimento parcial

- Adicionado teto mensal agregado para reservas OpenAI, separado do teto por
  tenant, sem armazenar dados de clientes no agregado. Resultado incerto mantém
  a reserva; chamadas fora deste ledger e diferenças de fatura não estão cobertas.
- O claim também consulta associação e conta ativa. Esta defesa não serializa
  alterações concorrentes e não é a guarda completa exigida para envio real.
- Acabamento experimental produz JPEG compatível com prévias privadas e preserva
  o objeto em caso de commit incerto; um desenho Temporal separado registra os
  gates pendentes. O worker real permanece desligado e não há publicação.
- A disponibilidade visual não é anunciada apenas pela presença de credencial.
- Validação: Ruff, formatação, mypy e testes focados passaram; 68 testes
  mediram 100% de linhas e branches nos três serviços de custo, envio e
  orquestração. A migração `0049` passou por downgrade/upgrade na base `_test`
  e foi aplicada ao banco local de desenvolvimento. Nenhuma chamada paga foi
  feita. O CI completo não foi repetido nesta alteração.

## 2026-10-27 — BL04.2: decisão de alteração imediata de fontes

- Proprietário definiu alteração imediata de kit ou exclusão de foto durante a
  criação, com descarte da prévia antiga. Dois testes concorrentes confirmam
  esse comportamento no fluxo simulado; o envio real ainda não está habilitado.
- Serviço experimental de acabamento prepara cena sem texto e reaplica kit,
  logo e textos verificados; orquestrador isolado com guard injetado foi testado
  com mocks. Ambos permanecem fora do worker até existir guarda efetiva para
  todas as fontes, consentimentos, orçamento e tratamento de falhas.
- Alternativa de travas cooperativas foi prototipada e retirada dos serviços
  existentes: a cobertura integral dos escritores e a recuperação de falhas
  ainda não foram demonstradas. A avaliação está na proposta de atomicidade.
- `make ci` passou com 1.310 testes e cobertura de 100% de linhas e ramos; não
  foram feitas novas chamadas pagas nesta entrega.

## 2026-10-27 — BL04.2: ensaio isolado e componentes experimentais

- Uma chamada real apenas com fixture fictícia e foto CC0 produziu prévia de
  feed; custo estimado US$ 0,026272, sem comprovação de fatura ou custo mensal.
  O [relatório](evals/bl042-guarded-synthetic-feed-2026-10-27.md) registra
  reservas, falhas de fidelidade e o escopo isolado do ensaio.
- Acabamento experimental e executor com CAS do ledger adicionados como peças
  isoladas. Nenhum liga o worker à OpenAI: fonte/consentimento ainda não são
  validados atomicamente com a reserva e o acabamento precisa de avaliação.
- Validação: `make ci` passou com 1.267 testes e 100% de linhas/ramos. Após
  corrigir o fechamento de conexões SQLite no runner do ensaio, seus sete
  testes offline passaram com `ResourceWarning` tratado como erro. Nenhuma
  chamada adicional foi feita.

## 2026-10-27 — Retirada gradual da autorização visual simulada

- Solicitação bloqueia novas admissões, cancela logicamente a fila não iniciada
  e permanece pendente enquanto houver tentativa já admitida. O dispatcher
  marca as entradas canceladas quando as encontra; interrupção ou resultado
  incerto exigem verificação, sem presumir conclusão.
- Prévia cuja tentativa terminou durante a pendência pode ser consultada após a
  retirada, inclusive após nova concessão, mediante validação de identidade,
  hash e demais fontes. Decisão/publicação depois da retirada segue bloqueada.
- Interface informa os estados e atualiza enquanto pendente. Controle integrado
  ao modo fake; envio real à OpenAI e reconciliação automática seguem pendentes.
- CI backend passou com 1.215 testes e 100% de linhas/ramos. Cinco testes
  direcionados de interface e typecheck passaram; migração aditiva `0048` aplicada
  ao banco local, com health e OpenAPI respondendo 200 em nova instância.

## 2026-10-27 — BL04.2: referências e percurso visual simulado

- Preparação do pedido usa fontes validadas, foto WhatsApp e referências do
  acervo, com hash e remoção de metadados, além de paleta, composição e textos
  confirmados. Fontes/nome/logo do kit ainda não são aplicados à peça.
- Jornada fake de desenvolvimento/teste exercita reserva e fence, prévia privada,
  entrega e decisão; imagem e interface indicam simulação. Nenhum provedor real
  foi chamado. A validação de fontes em transação separada impede afirmar que a
  geração real está pronta. Revisão automática rejeitou a migração candidata de
  permissões; proposta e pendências constam no SDD da fase.
- Validação: `make ci` passou com 1.199 testes e 100% de linhas/ramos. No
  frontend, 13 testes e 100% de cobertura focada da tela Conteúdos, typecheck e
  build passaram. Migrações `0046` e `0047` aplicadas ao banco de desenvolvimento
  local; health e OpenAPI retornaram 200 em nova instância da API.

## 2026-10-27 — Avaliação de ferramentas de vídeo, voz e desenvolvimento

- Registrada análise preliminar de HyperFrames, Remotion, VoiceStudio e
  Superpowers, com condições de licença, distinção entre geração e edição e POC
  futura para vídeo. Nenhuma ferramenta foi instalada ou incluída no runtime.

## 2026-10-27 — BL04.2: início dos controles de geração visual

- Consentimento visual independente por negócio, auditado e revogável, com
  interface em Sobre meu negócio; geração real continua em preparação e desligada.
- Ledger oferece reserva na transação do chamador. A integração com intenção
  de envio, fence e provedor ainda precisa ser implementada e validada.
- Captura pontual interna valida owner, consentimento, briefing e kit e calcula
  impressão digital do contexto; ainda não persiste tentativa nem envia mídia.
- Prévias locais usam chave por tentativa para evitar que um worker vencido
  remova o arquivo de uma execução mais nova.
- Nenhuma chamada visual paga foi feita nesta entrega; não há resultado novo ou
  conclusão sobre qualidade e custo por peça aceita.
- Validação: `make ci` do backend passou com 1.147 testes e 100% de linhas e
  ramos. No frontend, 303 testes e cobertura de 100% passaram em execução
  sequencial, após instabilidade em execuções anteriores; typecheck, build e
  jornada Chromium em desktop/celular também passaram. Migração `0045` aplicada
  ao banco local de desenvolvimento; health e OpenAPI responderam 200 em uma
  nova instância da API.

## 2026-10-27 — BL04.1: comparação e recuperação de orçamento

- Jev reconhece pedidos explícitos de divulgação nos critérios sem promover preços e horários isolados a publicações. Teste real do adapter reconheceu o caso anterior; a [comparação Jev/OpenAI](evals/intent-comparison-2026-10-27.md) documenta outros erros e seis respostas OpenAI incompletas no recorte comparável.
- Orçamento recusado antes da submissão gera `budget_blocked`; retomada serializada exige ausência de tentativa no ledger, revalida origem/acesso e usa espera Temporal limitada. Resultado incerto continua sem reenvio; desabilitar o interpretador não faz fallback legado para eventos que já exigem briefing. Migração aditiva 0044.
- Avaliação real apenas com fixtures sintéticas; teto autorizado US$ 1, custo superior conservador estimado US$ 0,0172870085, incluindo uma reserva de chamada incerta. Não é fatura nem custo mensal. O runner é offline por padrão e não repete casos já submetidos entre journals.
- Validação: `make ci` passou com 1.113 testes e 100% de linhas/ramos no backend, incluindo PostgreSQL `_test` e Temporal; Ruff e mypy aprovados. Downgrade e reaplicação da 0044 testados no `_test`. Migração 0044 aplicada ao banco local de desenvolvimento e nova instância respondeu 200 em readiness e OpenAPI; reiniciar a API de debug para carregar o novo head. Sem homologação comercial, Meta ou teste de conversa com memória.

## 2026-10-27 — Proposta de vídeo real e voz opcional

- Registrado [plano de vídeo real e voz](design/video-real-and-voice.md): roteiro sob pedido ou proativo, gravação guiada de mãos, produtos e espaço, original, edição leve ou motion, preview e aprovação por peça.
- Clonagem de voz permanece F05 após piloto; pesquisa técnica autorizada separadamente, avaliando modelo, pesos, licença, consentimento, qualidade e custo. O projeto citado pelo sócio não foi identificado. Vídeo, quantidade e preço ainda não compõem automaticamente o plano inicial.

## 2026-10-27 — BL04.1: candidato Jev no worker local

- Interpretador Jev opcional e pinado, com autorização específica TypeSafe por negócio, reserva diária por tenant, identificador idempotente e tratamento conservador de resultado incerto; sem chamada paga nos testes.
- Ambiguidade registra esclarecimento pelo adaptador simulado. A autorização e as fontes são revalidadas; desabilitar o provedor não substitui consentimento TypeSafe por consentimento OpenAI.
- Roteiro pode usar o nome de item ativo e versionado do acervo como fonte, sem cadastrar fato artificial nem inferir preço; edição exige revalidar a versão da fonte e rejeita alegações comerciais não confirmadas.
- Decisão de produto: oferta inicial de R$ 99 com foto e story; vídeo e limites de quantidade serão definidos depois. Regra estática vale apenas para a primeira oferta e deverá ser substituída por permissões persistidas para novos planos.
- Ensaios Jev autorizados: 29/30 intenções e 6/7 cenários do adapter corresponderam ao gabarito; houve erro em negação e um pedido implícito de divulgação exigiu esclarecimento. Custo estimado total US$ 0,000793884 e reserva conservadora total US$ 0,099456, dentro de US$ 0,10, sem cobrança incerta. As amostras não aprovam produção.
- Migração 0043 aditiva aplicada no banco de testes e no banco de desenvolvimento local; uma instância nova respondeu 200 em readiness e OpenAPI. Reiniciar a sessão de debug após a migração. Produção e staging continuam bloqueados. Faltam eval PT-BR conclusivo, franquias, conversa, geração visual e demais gates descritos na spec BL04.
- Validação local: 843 testes unitários, 124 testes direcionados, integração do roteiro com edição e invalidação, 299 testes da web e build passaram. A execução de `make ci` foi interrompida durante os testes de integração; não há resultado consolidado de cobertura do backend para esta entrega.

## 2026-10-27 — Cenários de QA e avaliação inicial do OpenCode

- Registrados três cenários fictícios e um guia manual com passos disponíveis,
  limitações atuais, testes planejados e pontos de observação. Nenhum negócio,
  imagem, pagamento, publicação ou registro de cliente foi criado nesta mudança.
- OpenCode avaliado pela documentação oficial como candidato para QA e análise;
  sem instalação, integração, decisão comercial ou substituição dos traces do produto.


## 2026-10-27 — BL04.1: integração experimental do briefing

- Material WhatsApp e áudio transcrito podem alimentar resolução privada do
  acervo com intérprete injetado em desenvolvimento/teste; intenção persistida,
  idempotência, autorização, estado incerto e snapshot revalidado. Texto bruto
  não entra no histórico do Temporal; alterações na origem são detectadas.
- Proposta recebe projeção mínima do acervo e expõe resumo owner-only na web.
  Prévia é bloqueada para briefing experimental até revalidação de ponta a ponta;
  remoção de briefing não permite fallback à proposta legada. Negação explícita
  pede esclarecimento, que ainda não é entregue ao cliente.
- Adapter estruturado OpenAI de interpretação testado com mocks, sem integração
  de provider pago. Jev continua candidato em avaliação. Worker normal mantém
  comportamento anterior; não há IA semântica real habilitada nesta entrega.
- A migração 0042 é aditiva; avaliação de acesso, contexto, consentimento,
  orçamento, reconciliação e testes devem preceder habilitação de provider real.
- Validação final: backend `make ci` com 996 testes, Ruff e mypy aprovados
  e 100% de linhas/ramos; web 296 testes com 100% nos quatro critérios,
  typecheck/build e Chromium desktop/móvel. Migrações aditivas 0041/0042
  aplicadas no banco local após validação no `_test`. Uma instância recém-carregada
  respondeu 200 em `/health/ready` e OpenAPI; o processo de debug anterior deve
  ser reiniciado para atualizar o head em cache. Nenhuma chamada paga neste passo.


## 2026-10-27 — Primeiro ensaio Jev com dados fictícios

- Conta e chave configuradas localmente; cinco chamadas de `jev-1.14.0` em
  mensagens sintéticas de desenvolvimento, sem dados de clientes. O modelo
  acertou 5/5; baseline acertou 2 e se absteve em 3. Mediana 179,676 ms;
  2.357 tokens de entrada e custo estimado US$ 0,000098994 no total.
- Amostra pequena e não cega, insuficiente para adoção ou aferir precisão real;
  comparação ampla, novo holdout e integração continuam pendentes. Registro em
  [eval Jev](evals/jev-intent-ptbr-v1.md). Não foram alterados código ou banco.

## 2026-10-27 — Início BL04: bases isoladas, avaliação e ensaio sintético

- Busca owner-scoped de candidatos no acervo, snapshot mínimo e revalidação de
  versões, preço, promoções e fotos; orquestrador interno interpreta fora das
  transações e rejeita seleção inválida. Não há consumidor no fluxo editorial,
  nem resolução automática por modelo real ou persistência de snapshot.
- Adapter de imagem OpenAI isolado, sem retries e com resultado incerto após
  submissão; ledger `0041` reserva limite técnico em micros de USD por tenant,
  com idempotência, lock, RLS e retenção de reservas incertas. Ainda não estão
  integrados a prévias, consentimento visual, Temporal ou plano comercial;
  limite padrão é zero e não habilita chamadas reais de clientes.
- Cópia criativa opcional em desenvolvimento/teste, ligada a um fato e protegida
  pelas verificações existentes; validação lexical não garante veracidade.
  Classificador conservador solicita esclarecimento para negações explícitas.
- Avaliação Jev preparada com 50 casos PT-BR sintéticos e chave opcional
  `TYPESAFE_API_KEY`; nenhuma chamada real ou adoção. O holdout foi contaminado
  durante correção do baseline e será substituído antes de avaliação cega.
- Uma chamada de imagem real com marca fictícia e foto CC0, autorizada até US$ 1,
  estimada em US$ 0,024627, documentada no [eval](evals/bl04-visual-synthetic-story-2026-10-27.md).
  O resultado não garante fidelidade do logo/texto nem qualidade comercial.
- A [spec BL04](phases/BL04-context-and-ai-production.md) e o [desenho de
  integração](design/BL04-integration-safety.md) distinguem as unidades prontas
  da etapa durável de ponta a ponta ainda pendente.
- Validação final: `make ci` com cache isolado do mypy, Ruff e mypy aprovados,
  **930 testes aprovados e 100% de cobertura de linhas/ramos**. A migração 0041
  foi aplicada apenas na base dedicada `_test`; a base de desenvolvimento não
  foi alterada. Houve uma única chamada real de imagem no ensaio sintético.


## 2026-10-27 — Correção local da consulta ao acervo

- A consulta do catálogo falhava com 500 porque o banco de desenvolvimento
  ainda estava na migração `0037_brand_kits`. Após pausar a cobrança, aplicadas
  as migrações `0038`–`0040` previamente aprovadas; `0038` preserva os eventos
  na auditoria financeira antes de retirar a outbox sem consumidor.
- Cobrança reconstruída e reiniciada. Confirmados head `0040`, existência das
  tabelas, API `/health/ready` e leitura do catálogo do negócio informado pelo
  serviço com a role restrita e RLS, sem expor seu conteúdo. A resposta HTTP
  autenticada deve ser verificada novamente na sessão do cliente.

## 2026-10-27 — BL03.1/BL03.2: acervo opcional do negócio

- Produtos, serviços, promoções com validade e fotos privadas dos itens ou do
  espaço em Sobre meu negócio; opcional, progressivo e independente do plano.
  Fichas distinguem rascunho, confirmação e arquivamento. Histórico de versões
  é exposto pela API; interface concentra cadastro/revisão, sem tela de histórico.
- API owner-only com RLS/FKs por tenant/negócio, snapshots imutáveis, CAS,
  idempotência, auditoria transacional e migrações novas 0039/0040. Upload
  PNG/JPEG/WebP até 2 MiB com direitos; miniaturas e URLs privadas temporárias.
  Promoção autorizada de foto WhatsApp copia o objeto para acervo independente.
- Intents/leases, fencing e reconciliação protegem upload e remoção: repetição
  em andamento preserva operação, erros/cancelamento ambíguos aguardam o escritor
  e efeitos tardios são compensados. Remoções pendentes podem ser retomadas por
  owner; varredura global automática permanece F08.
- Proprietário aprovou manual/fotos agora e solicitou importação automática de
  imagens de cardápio/tabela de serviços depois. BL03.3 especifica extração e
  preenchimento de rascunhos com fontes e revisão de ambiguidades; ainda não há
  OCR, retrieval para geração, JEV, Motion ou geração visual integrada.
- [Roadmap até produção e evolução](design/delivery-roadmap-2026-10-27.md)
  registra recomendação de formato, concorrência, custos, Meta, AWS e piloto.
- Validação: `make ci` com **806 testes**, Ruff, mypy e **100% de linhas/ramos**;
  web com **293 testes e 100%** nos quatro critérios, build/typecheck/Prettier e
  jornada desktop/celular com APIs e imagens fictícias. Migrações testadas apenas
  no banco `_test`; desenvolvimento permanece em 0037 e precisa atualizar até
  0040. `.env` local ganhou somente configurações ausentes do object storage;
  bucket local validado com upload/leitura/URL temporária/exclusão de objeto
  sintético. Sem uso de dados reais ou chamadas pagas.

## 2026-10-27 — Auditoria e simplificação aprovadas P1–P15

- Jornada web centrada em **Início**, **WhatsApp** e **Conteúdos**; histórico de
  envios secundário, telefone como etapa do canal e IA autorizada em Sobre meu
  negócio. Organização/negócio ativos compartilhados, sem seletores repetidos.
  Campo semanal retirado preservando o valor histórico. Guia estático removido
  com redirect; editor de ideia/roteiro/render somente no laboratório DEV.
- APIs/tabelas de materiais, propostas, roteiros, versões, decisões, retenção e
  consentimento permanecem: a jornada automática usa esses contratos.
- P9 remove gravação na outbox financeira sem consumidor. Migração nova
  `0038_retire_billing_outbox` copia eventos faltantes para `billing_audit`,
  aborta em conflito de tenant e permite downgrade com RLS/permissões. Jobs,
  Stripe e reconciliação preservados. Aplicada somente à base `_test` nesta
  revisão; atualizar executáveis junto da migração no ambiente de uso.
- Removidos helper `actor_for_subject`, stub `seed_development.py` e declaração
  sem serviço do volume Keycloak. Contas/IDs/MFA e volumes reais preservados.
- P14 retira novos eventos-recibo de criação de negócio/alteração de kit;
  auditoria e idempotência continuam atômicas. Relay sai do startup normal e
  debug, mantendo profile manual, tabelas e handlers para históricos.
- PROJECT/SDD/README consolidados; snapshots integrais com SHA-256 em
  `docs/history/2026-10-27-pre-consolidation`. Avatar/voz do cliente ficam após
  o primeiro piloto comercial (P15), sem eliminar a F05 do produto.
- [Auditoria de produto e IA](audits/product-flow-and-ai-2026-10-27.md) registra
  decisões, evidências, capacidades faltantes e comparação proposta entre
  OpenAI/Claude/chamada direta/harness. Nenhuma troca de modelo ou chamada paga.
  BL03 continua próxima; acervo e IA visual não foram implementados nesta limpeza.
- Validação final: `make ci` passou (Ruff, formatação, mypy e **722 testes**,
  **100% de linhas/ramos**). Web: **257 testes**, **100% nos quatro critérios**,
  build/typecheck, Prettier e quatro jornadas Chromium aprovadas. Migração
  validada com preservação/rollback/RLS em `_test`; base do usuário intocada.

## 2026-10-27 — BL02 API de kit aplicado e snapshot F03

- Catálogo derivado do manifesto `cafe-pausas/v1`, com fotos limpas de origem
  para o editor e gate `public_demo`: seleção local/teste; produção somente
  após status aprovado. API owner-only salva rascunhos, confirma, mostra
  histórico e valida cores, fontes, textos e composição por formato.
- Versões imutáveis usam CAS (`expected_version`), replay exato por
  `operation_id`, RLS por tenant, audit e outbox `brand_kit.changed` entregue
  a workflow/activity idempotente. F03 copia versão e documento confirmado na
  criação da proposta, sem trocar estilo em execução tardia.
- Logo privado com autorização de uso, validação PNG/JPEG/WebP, dimensões,
  limite de corpo HTTP antes de parse, normalização sem EXIF e URL temporária.
  Intent e lease protegem upload concorrente; reconciliação de pendência é
  owner-scoped. Varredura global fica para F08 após desenho de permissão.
- Backend integrado ao editor web BL02. Uma peça visual nova que use o
  kit, revisão de qualidade comercial e homologação da Meta pertencem às
  próximas fases. Migração `0037_brand_kits` aplicada no banco local; relay e
  worker reconstruídos para reconhecer o novo evento. A imagem Docker inclui
  somente o manifesto do kit, com leitura do catálogo verificada sem rede.
- Validação final: `make ci` passou (Ruff, formatação, mypy e **718 testes**, com
  **100% de cobertura de linhas e ramos**); web com 220 testes e 100% de
  cobertura, build e duas jornadas Chromium desktop/mobile aprovadas.

## 2026-10-27 — Roadmap BL reorganizado em torno do primeiro conteúdo personalizado

- A ordem vigente agora é BL01 vitrine piloto local, BL02 escolha e edição
  guiada do kit por negócio e formato, BL03 acervo privado progressivo em
  “Sobre meu negócio”, BL04 recuperação automática e nova peça com gate de
  qualidade/custo, BL05 jornada WhatsApp local/proativa e BL06 expansão de
  nichos e catálogo em objetos/CDN.
- A renumeração substitui BL02 (prova de reaplicação), BL03 (expansão),
  BL04 (escolha) e BL04.5 (acervo) usados nos registros anteriores; esses
  registros permanecem históricos. Escolha/edição, acervo e IA visual no
  pipeline continuam **planejados**, enquanto o kit/vitrine BL01 já existe
  localmente.
- Decisões de produto confirmadas: o acervo fica em seções de “Sobre meu
  negócio” e é opcional/progressivo; o editor de kits permite alterar também
  a composição de feed, story e capa vertical por controles guiados com
  prévias. Áudio/texto livre continuará sem exigir escolha manual de item.
- Validação desta mudança documental: revisão de referências, estados e
  `git diff --check`; testes de código não foram necessários.

## 2026-10-27 — Peças finais no kit e catálogo do negócio

- O kit fictício de cafeteria ganhou três JPEGs 4:5 com texto/CTA no próprio
  arquivo: editorial de produto, oferta ilustrativa e destaque de cardápio.
  Manifesto e validador rastreiam fotos de origem, receitas, hashes e os três
  formatos. O fluxo de promoção mostra entrada e arquivo final distintos.
- BL04.5 especifica produtos/serviços, preço/validade, promoções e fotos do
  item/ambiente com armazenamento privado, revisão do dono e recuperação
  automática e seletiva após texto/áudio livre, sem escolha manual de item no
  pedido. BL03 diferencia biblioteca pública em objeto/CDN do
  bootstrap local atual; não há API de catálogo nem cadastro estruturado ainda.
- Validação: 16 testes do catálogo passaram; lint/tipos e 642 testes da suíte
  completa passaram com 100% de cobertura. Um teste Temporal falhou enquanto
  o serviço local iniciava e passou isoladamente após ficar disponível.
  Avaliação visual por comerciantes e publicação do catálogo em produção
  permanecem pendentes.

## 2026-10-26 — Entradas do kit e fidelidade do negócio

- O manifesto do piloto descreve seis cenários WhatsApp e a origem da mídia de
  cada um. O validador rejeita referências ausentes e evita que demos de foto
  do produto/local troquem a imagem de entrada por outro cenário.
- SDD/BL01–BL02 separam imagem fictícia de vitrine e material real do cliente:
  um local físico não pode parecer outro; prato, porção e embalagem de delivery
  precisam ser fiéis. Texto sem foto usa arte conceitual ou pede material.
- Validação local: `make ci` com 639 testes e 100% de cobertura no app;
  qualidade visual comercial, ensaio consentido e pipeline de edição real
  seguem pendentes.

## 2026-10-26 — BL01 técnica e ensaio inicial BL02

- Catálogo `cafe-pausas/v1` com dez posts fotográficos distintos, dois stories,
  reel silencioso de 8,96 s, receitas editáveis, fontes com licença, hashes e
  proveniência. Validador/exportador bloqueia mídia alterada, direitos incompletos
  e referências quebradas; a vitrine web usa o pacote estático.
- BL02 compara foto CC0 de um segundo negócio fictício em quatro rotas. Três
  chamadas Flare/medium custaram US$ 0,074311 juntas; a referência extra
  aumentou custo neste caso. Texto/preço/CTA exatos foram compostos localmente
  para todas as rotas. [Resultado e limites](evals/brand-kit-transfer-v1.md).
- A vitrine pública `/kits` entra antes do cadastro; acesso real a recursos pagos
  seguirá autorização de API por plano em BL04/BL05, sem travar checkout.
- Validação: validador do catálogo, testes unitários e FFprobe do MP4; `make ci`
  e testes/browser web registrados no changelog da web. Revisão de titular
  consentido, custos operacionais e qualidade comercial ainda pendentes.

## 2026-10-26 — Kits por nicho e cadência vinculada ao plano

- BL03 passa a prever cafeteria, manicure com agenda e personal trainer, cada
  um com peças e gate de qualidade próprios. BL04 detalha edição opcional de
  cor/fonte/logo com três prévias por receita e versão aplicada ao negócio.
- Novo [SDD de planejamento](design/editorial-planning-and-evidence.md): plano
  limita peças por formato/canal, F03 sugere ritmo explicável dentro da franquia,
  cliente aceita/reduz/pausa e upgrade exige preço aceito. Preços/volumes
  dependem da medição BL02, não de uma quantidade presumida.
- Biblioteca publicável própria fica separada de padrões observados em
  concorrentes e resultados agregados autorizados dos clientes. Pesquisa
  automática depende de APIs/permissões reais; TikTok Research API não atende
  uso comercial. Estado: especificação; sem backend de recomendação novo.
- Validação: `git diff --check`; não houve mudança de código backend.

## 2026-10-26 — UI da vitrine antecipada para BL01

- A navegação visual dos kits começa em paralelo à produção do primeiro kit:
  `/app/kits` na web simula Instagram, Facebook e TikTok com mídia fictícia
  estática, pautas e exemplos de WhatsApp/cadência. A tela marca capa de vídeo
  e demais peças como protótipo; não escolhe kit, publica ou consulta rede.
- BL03 passa a completar a vitrine com catálogo e mídias finais de três kits,
  após a prova de reaplicação BL02. Backend ainda não ganhou API ou catálogo.
- Validação: revisão documental e `git diff --check`; testes web no changelog
  do repositório frontend.

## 2026-10-26 — Reordenação para a biblioteca de kits

- Nova [trilha BL01–BL05](phases/BL-brand-library.md): kit mestre com dez posts,
  story e reel + fontes editáveis; prova de reaplicação pelo pipeline real;
  vitrine interna de três kits; escolha versionada; jornada WhatsApp com kit.
- Limite corrigido para **zero ou uma imagem de referência do kit da mesma
  receita/formato** por geração, além da mídia original do cliente quando houver.
  Custo/qualidade são medidos por peça aceita antes de ampliar a vitrine.
- O índice das fases substitui a ordem anterior que melhorava o template
  universal antes de validar uma biblioteca reutilizável. Status: documentação
  e critérios definidos; nenhum kit, UI ou adapter novo entregue nesta mudança.
  Validação: `git diff --check`.

## 2026-10-26 — Kit selecionado como referência da geração

- A receita editável e um manifesto compacto do kit escolhido passam a orientar
  o briefing de produção real. Exemplos visuais são selecionados por formato,
  sem enviar os dez posts da vitrine a toda chamada nem copiar sua marca fictícia.
- Definido eval controlado: sem kit, kit compacto, kit + referência visual e
  composição local, com qualidade, tentativas/tokens e custo por peça aceita.
  Menos erros e custo menor são hipóteses, não resultados comprovados.
- Estado: especificação; nenhuma nova integração ou geração executada.
  Validação: `git diff --check`.

## 2026-10-26 — Correção: showroom reutiliza kits prontos

- Corrigida a hipótese anterior de gerar dez pautas/posts com dados de cada
  visitante. A biblioteca guarda campanhas demonstrativas criadas e revisadas
  uma vez por versão/segmento, com marca fictícia e arquivos estáticos completos.
- Instagram/Facebook/TikTok são **simuladores internos da nossa web**; nenhuma
  conta pessoal é aberta ou lida nessa etapa. Abrir/comparar kits não chama IA;
  custo de criação do catálogo é amortizado. Dados do negócio entram somente na
  personalização/produção posteriores, com gate e custo próprios.
- Estado: somente especificação. Validação: `git diff --check`.

## 2026-10-26 — Showroom do futuro perfil na escolha do kit

- Histórico da hipótese inicial, substituída pela correção acima: foi proposto
  montar pautas e miniaturas por visitante. A experiência de comparação de
  formatos permanece, mas os exemplos agora são ativos reutilizáveis.

## 2026-10-26 — Biblioteca de identidade visual proposta

- Novo [contrato de produto](design/brand-library.md): kit de marca sugerido,
  três direções com prévias comparáveis e escolha/edição/aceite do cliente.
  Separação entre kit do negócio, direção visual e receita de publicação.
- F03/F04/F06 passam a prever kit e receitas versionados, com aprovação da peça
  separada. A escolha de renderer será medida por qualidade, fidelidade e custo
  por peça aceita; composição local com foto real concorre com edição por IA.
- Estado: **somente especificação**. Nenhuma UI, tabela, integração ou peça
  comercial foi criada nesta mudança. Validação: `git diff --check`.

## 2026-10-26 — Eval de contexto completo para uma geração visual

- Fixture sintético de cafeteria com dados atuais de onboarding/editoria e
  campos futuros de marca, catálogo, concorrência, histórico, direitos e orçamento;
  foto CC0 e logo fictício acompanham o caso. Inventário dos campos da web e
  contrato de ferramentas de leitura em
  [eval visual](evals/visual-context-eval-v1.md).
- Runner offline valida fatos/mídia e cria briefing/planilha de revisão; modo
  `--live` limita a uma chamada por execução e mede tokens/custo. Nove testes
  verificam fatos vencidos, arte pronta, ausência de foto, isolamento por tenant,
  instrução externa, consentimento, orçamento e cálculo. Nenhum cliente ou
  banco foi alterado.
- Primeira peça Flare/high custou US$ 0,060232; aparência melhor, texto literal
  e fidelidade comercial reprovados. Scripts/eval são laboratório, não integração
  de geração ao serviço de prévias.
- Comparação exploratória com a mesma entrada: Flare/medium US$ 0,026272
  (13,33 s) e Sunburst/high US$ 0,060232 (32,57 s). Medium pareceu próximo em
  aparência nesta amostra, mas as três peças tiveram problema de texto literal
  e não foram aprovadas para uso comercial.

## 2026-10-26 — Medição direta de uma edição visual e impacto técnico

- Após recarga da API, uma edição de foto CC0 com `gpt-image-2.5-flare`
  retornou imagem em 19,56 s; 1.080 tokens de imagem de entrada, 189 de texto e
  1.510 de imagem de saída correspondem a US$ 0,054885 nas tarifas Standard.
  Arquivo e metadados ficam privados em `.local/evals/`.
- [Ensaio](evals/ai-visual-spike-2026-10-26.md), PROJECT, F04 e
  [plano criativo](design/creative-production-quality.md) agora distinguem custo
  de uma chamada, custo por peça aceita e custo mensal. O plano registra quais
  contratos atuais são reaproveitados e onde a camada criativa precisa mudar.
  Código de produção não foi alterado nesta medição.

## 2026-10-26 — Promessa de constância e iniciativa do produto

- Produto definido pela entrega de conteúdo relevante que busque contatos e
  clientes, com ou sem pedido diário do comerciante. Cliente não opera IA,
  prompts, roteiro ou editor; prévia e aprovação continuam simples no WhatsApp.
- Proatividade mínima de F03 movida para antes do piloto: cadência, pausa,
  biblioteca/fatos vigentes, ausência de novo input, pergunta quando faltar
  contexto e aprovação explícita. Pesquisa extensa de concorrentes permanece
  posterior. Roadmap e plano criativo alinhados; nenhuma automação proativa nova
  foi implementada por esta atualização documental.

## 2026-10-26 — Geração visual por IA como percurso principal

- SDD geral, F04 e plano criativo esclarecem a decisão: contexto, marca, material
  e pedido do cliente viram briefing para modelo visual gerar/editar a peça
  completa. Preservação de arte pronta e acabamento exato continuam disponíveis.
- Estado honesto: integração de IA de imagem/vídeo no produto ainda não existe;
  o ensaio externo não a implementou. Próxima fatia F04.1b integra adapter,
  orçamento, prévia e avaliação; F04.2b/F05 tratam vídeo/avatar com gates próprios.
  Nenhum código de produção foi alterado por esta decisão documental.

## 2026-10-26 — Ensaio visual com IA e custo de referência

- Foto de croissant CC0 gerou conceito de fotografia e post com IA, guardados
  somente em `.local/evals/ai-visual-2026-10-26/`, ao lado do template v4.
  [Registro](evals/ai-visual-spike-2026-10-26.md) separa melhora percebida,
  risco de alterar produto/cenário e custo de referência de medição real.
- Uma chamada à OpenAI Images API com a chave local recebeu 429
  `credit_balance_exhausted`; não houve saída nem `usage`. A ferramenta de
  imagem integrada não informou modelo/custo. Nenhum preço real por peça foi
  inferido. Documentação apenas; código de produção e testes não mudaram.

## 2026-10-26 — Plano de qualidade criativa

- Diagnóstico no código: IA atual propõe texto/roteiro; Pillow e FFmpeg produzem
  layouts e cenas fixas, com falhas observadas de duplicação e destaque do
  produto. Nenhuma peça atual está aprovada para publicação comercial.
- [Plano de produção](design/creative-production-quality.md) define rotas para
  feed, story, carrossel, reel real, motion, geração visual e avatar; gate de
  material autorizado, direção/kit de marca, avaliação em celular e custo por
  peça aceita. F03/F04 passam a comparar edição de imagem por IA com a base
  local antes da expansão; F05 continua opcional com orçamento/consentimento
  próprios. Alteração documental; nenhuma integração visual paga foi chamada.

## 2026-10-26 — Ensaio de editores locais e teto unitário

- [Benchmark privado](evals/open-source-editors-2026-10-26.md): PhotoCraft CLI
  v0.16.0 editou foto/arte; FilmCraft CLI v0.13.0 exportou MP4 H.264 de oito
  segundos. Comparação local com a receita atual está em `.local/evals/`, fora
  do Git. A falha de preenchimento RGBA no PhotoCraft exigiu inspeção visual e
  correção. Nenhuma IA visual, publicação, autorização da proprietária ou custo
  AWS foi testado.
- SDD/PROJECT/F04 registram motores como candidatos opcionais, a necessidade
  de classificar arte pronta e o limite de desenho de R$ 50 de custo mensal
  total por cliente no plano de R$ 99. Franquia e viabilidade comercial dependem
  de medir custo por peça aceita, revisão consentida e staging.

## 2026-10-26 — Candidata automática e aprovação simulada

- Workflow Temporal do material pede roteiro e prévia privada sem marcar o
  roteiro como aceito; sem fato confirmado, registra pedido de esclarecimento.
- Entrega simulada, decisão idempotente e publicação falsa vinculam proprietário,
  candidata, hash, legenda, destino e horário. Sem aceite, nada é publicado;
  contexto alterado e prazo vencido bloqueiam a ação. Resultado incerto do
  dispatcher é retido para revisão, sem segunda publicação automática.
- Cenários adicionais de cafeteria continuam sintéticos. A amostra pública do
  [perfil indicado](evals/priscila-public-reference-2026-10-26.md) foi examinada
  para orientar linguagem e avaliação visual, sem versionar nem modificar mídias
  alheias e sem tratar dados públicos como fatos confirmados do negócio.
  Avaliação humana com autorização e custo staging ainda não ocorreram. Meta
  real, resposta a ambiguidade e ajuste automático pendentes.
- Validação: migrações 0035/0036 em banco `_test`, integração de aprovação/RLS e
  workflow simulado; 618 testes backend com 100% de linhas/ramos, Ruff e mypy
  aprovados. O corpus editorial local passou 12 verificações de segurança, com
  quatro casos que corretamente pedem confirmação; nove artes sintéticas foram
  renderizadas sem chamadas pagas. Cinco vídeos sintéticos também foram
  renderizados com FFmpeg no contêiner, todos aguardando revisão humana. Um
  ensaio privado com duas mídias públicas
  da cafeteria identificou texto duplicado em arte já pronta e pouco destaque
  do produto em frame bruto; [registro visual](evals/priscila-public-reference-2026-10-26.md).

## 2026-10-26 — Sequência orientada por qualidade

- SDD geral, contexto vivo e roadmap alinhados: avaliação factual, criativa,
  visual e de custo por receita precede sua automação/publicação comercial.
  F04.3/F06 continuam testáveis localmente com Meta simulada; a homologação
  externa permanece obrigatória antes de clientes reais.
- O plano da v0 passa a colocar candidata pelo WhatsApp e aprovação/publicação
  simulada antes de avatar e expansão de formatos. Escopo final da v0 preservado.
  Mudança documental; nenhum gate comercial foi aprovado por esta revisão.

## 2026-10-26 — F04.2b: enquadramento integral e avaliação repetível do vídeo

- Vídeo v4 preserva o clipe inteiro em retrato ou paisagem, com fundo desfocado.
  `render_key` versionado mantém prévias v3 imutáveis. Smoke FFmpeg com vídeo
  horizontal sintético confirmou bordas vermelha/azul, H.264 1080×1920 e 7,96 s.
  Em clipe vertical, as faixas superior e inferior da fonte permanecem visíveis
  fora dos painéis de título e CTA.
- Quatro cenários sintéticos PT-BR geram MP4s, folha de contato, hashes e
  medidas de render. Nesta execução local, tempo de parede foi 3,7–10,3 s,
  CPU acumulada 16,9–33,2 s e saída 63–79 KiB. São arquivos simples e custos
  locais; não extrapolar para mídia real, carga concorrente ou custo AWS.
- Avaliador de revisão consentida exige 20 peças, quatro segmentos, cinco fotos
  e cinco clipes, revisão em celular, ≥90% de legibilidade/visibilidade/cortes,
  ≥80% de aceite sem ajuste e zero falha crítica. Nenhum material real foi
  avaliado; gate comercial permanece fechado. Seleção semântica de trechos e
  medição p50/p95/COGS em staging ainda faltam.
- Validação: testes do renderizador e avaliador, benchmark real no worker e
  `make ci` com 589 testes, Ruff/mypy e 100% de linhas e ramos.

## 2026-10-26 — F04.2b: abertura, CTA e dois cortes na prévia de vídeo

- Template de vídeo v3 usa textos do roteiro aceito para abertura e CTA, preserva
  o fato confirmado literalmente e mostra a foto real inteira sobre fundo
  desfocado. Clipes autorizados de pelo menos 4,5 segundos fornecem um trecho
  inicial e um segundo trecho para o CTA; clipes curtos usam CTA de marca.
- Saída permanece privada, vertical, H.264, oito segundos e sem áudio. O hash
  versionado mantém as prévias anteriores imutáveis e exige novo render para a
  receita v3. Não há envio/publicação nesta entrega.
- O proprietário pode revisar o ritmo em até quatro versões privadas: equilíbrio
  2/4/2 s, mais cena 3/3/2 s, mais leitura 1/5/2 s. A API exige última versão,
  mesmo formato, roteiro/contexto vigente, operação idempotente e fonte válida;
  falha pode repetir o mesmo ritmo. A web acompanha e reproduz cada versão.
- Gates pendentes: avaliação com comerciantes consentidos e em celular, custo em
  staging, edição avançada de clipes e eventual fala/legenda alinhadas ao arquivo real.
- Validação: `make ci` com 580 testes e 100% de linhas/ramos; smoke FFmpeg no
  worker com clipe sintético de três cores confirmou cortes distintos no início
  e no CTA, inclusive com ritmo de mais cena, H.264 vertical sem áudio e duração
  7,96 s. Prévia de foto sintética também renderizou. Nenhuma chamada paga ou
  conteúdo de cliente foi usado.

## 2026-10-26 — F04.1b: ajustes visuais e gate de revisão humana

- Foto/story podem gerar até quatro versões privadas ligadas à peça anterior, escolhendo equilíbrio, foto ou texto em destaque. Concorrência, replay idempotente e contexto/roteiro obsoleto são tratados no serviço; vídeo e mudança de fato não passam por esse fluxo.
- A avaliação de peças reais consentidas recebe CSV privado e calcula todos os gates de amostra, segmentos, formatos, legibilidade, aceitação e erro crítico, sem confundir o corpus sintético com homologação.
- A revisão com comerciantes e a medição real de COGS em staging ainda são gates externos antes do piloto. Validação: `make ci` com 571 testes, 100% de linhas e ramos; migração 0034 aplicada ao desenvolvimento após backup e ciclo downgrade/upgrade aprovado no banco `_test`.

## 2026-10-25 — F04.1b: primeira revisão da arte estática

- Template v4 preserva fotos inteiras, mostra fundo desfocado nas faixas vazias,
  aplica contraste conforme a cor da marca e mantém preço/fato em painel opaco.
  O hash da receita muda; arquivos antigos continuam imutáveis.
- Corpus sintético de oito cenários e `scripts/evaluate_static_art.py` geram folha
  de contato, medidas de bytes/latência e formulário de revisão humana local.
  Não houve uso de dados de clientes nem chamada a provedor pago.
- Revisão com comerciantes consentidos, ajuste visual versionado e custo real
  em staging continuam pendentes; esta entrega não libera piloto comercial.
- Validação: `make ci` com 545 testes e 100% de linhas/ramos, Ruff e mypy;
  oito imagens e folha de contato geradas localmente sem dados reais. Worker
  local reconstruído para usar o template v4 nas novas prévias.

## 2026-10-25 — F03.3b: edição versionada do roteiro

- A API grava histórico, hash, autor, contexto, fonte e revisão por versão; edição é idempotente e usa versão esperada. Testes concorrentes confirmam uma única versão vencedora e replay da mesma operação. Fato e proveniência não mudam silenciosamente; padrões explícitos de preço/promoção/garantia sem fato confirmado são recusados.
- Uma edição exige novo aceite. Prévia criada para versão anterior deixa de aparecer e não pode ser reaberta; renderizações em curso revalidam a versão.
- Migration 0033 adiciona histórico e versão de roteiro às prévias. Avaliação PT-BR com material consentido e comparação de modelos seguem pendentes antes de liberar clientes reais.
- O eval sintético v2 contém dez cenários e produz planilha para revisão humana; o modo live mantém limite explícito de chamadas. Execução baseline: 10/10 storyboards válidos estruturalmente, com 3 casos sem fato confirmado corretamente abstidos. Ainda não mede utilidade real.
- Validação: `make ci` com 539 testes, 100% de linhas e ramos, Ruff e mypy; migration 0033 revertida/reaplicada no `_test` e aplicada à base local após backup verificado. Worker local reconstruído. Nenhuma chamada à Meta/OpenAI foi necessária.

## 2026-10-25 — Ordem das próximas entregas após F04.2

- Corrigido o status do índice: já existe prévia privada de vídeo curto, mas edição direta e publicação continuam pendentes.
- Sequência explícita: F03.3b edição/versionamento e avaliação do roteiro; F04.1b qualidade visual da arte; F04.2b narrativa, edição e avaliação do vídeo; F04.3 geração e entrega da candidata pelo WhatsApp. Os gates criativos permanecem obrigatórios antes do piloto.
- Atualização documental; nenhuma capacidade de produto foi ativada. Validação: `git diff --check`.

## 2026-10-25 — F04.2: primeira prévia de vídeo curto

- Roteiro `short_video` aceito gera MP4 H.264 privado, vertical e silencioso de aproximadamente oito segundos, com três cenas e fato confirmado em texto. Usa foto autorizada, o trecho inicial de um clipe autorizado sem áudio, ou apenas a identidade da marca.
- O fluxo reutiliza pedido idempotente, worker Temporal, revalidação de fatos/materiais, link temporário e limpeza da F04.1. A migration 0032 registra tipo de mídia e duração; fonte de vídeo é limitada e inspecionada antes de renderizar.
- Artes e vídeos passam a usar uma fonte PT-BR incluída no worker, com licença preservada; a versão dos dois templates sobe para invalidar prévias antigas que poderiam exibir acentos como quadrados.
- Web reproduz o vídeo no card da ideia. Ainda faltam edição de trechos, fala/legenda alinhadas ao áudio, avaliação com negócios reais, envio pelo WhatsApp e publicação.
- Validação: `make ci` com 535 testes backend e 100% de linhas/ramos; 188 testes web com 100% dos quatro critérios. Render real de foto e clipe no Docker, com H.264 vertical sem áudio; migration 0032 revertida/reaplicada no `_test` e aplicada localmente após backup verificado. Worker local reconstruído.

## 2026-10-25 — Jornada WhatsApp e gates de qualidade especificados

- F04.3 passa a orquestrar geração e envio de prévia no WhatsApp sem exigir a web; F06 registra aprovação explícita da peça final, separada da confirmação de fato da F02. A web continua como alternativa.
- F03.3b detalha edição/versionamento de roteiro e avaliação PT-BR; F04.1b detalha avaliação visual com comerciantes consentidos, ajustes de template e bloqueio de erro factual antes do piloto.
- Alteração somente de SDD; nenhuma API, envio, renderização ou publicação nova foi ativada. Validação documental: referências entre fases e `git diff --check`.

## 2026-10-25 — F04.1: prévia estática privada

- Roteiro aceito gera arte JPEG de foto ou story com template de marca, foto real opcional, fato confirmado e CTA genérico. API do proprietário oferece pedido, estado e link temporário; a interface web mostra a prévia sem publicar.
- Migration 0031 cria registro isolado por tenant, chave de render estável e estados duráveis. Temporal faz claim, retry até três vezes e fencing; o worker verifica hash da foto e revalida entradas após upload. Falhas e mudanças de contexto não criam entrega final duplicada.
- Exclusão/expiração de roteiro ou foto oculta a prévia e agenda remoção do objeto, inclusive upload parcial; a linha só sai após o armazenamento confirmar. O roteiro local `baseline-v1` não exige consentimento para OpenAI.
- Validação: `make ci` aprovado com 501 testes, 100% de linhas e ramos, Ruff e mypy; migration 0031 revertida/reaplicada no banco `_test` e aplicada localmente após backup verificado. Worker e dispatcher locais reconstruídos. Integração externa Meta e avaliação visual com comerciantes continuam pendentes. F04.2 acrescentará vídeo e legenda.

## 2026-10-24 — F03.3: roteiro estruturado e revisão local

- Ideias passam a incluir até três cenas, fala, texto na tela e origem de cada fato/material; afirmações comerciais são montadas de fatos confirmados e vigentes, mesmo quando a ordem vem da IA.
- Proprietário pode aceitar ou pedir ajustes por API, com operação idempotente, bloqueio transacional, auditoria e isolamento por tenant. Aceite não publica.
- Migration 0030 registra decisão e comentário. Faltam edição direta, ciclo automático de revisão, leitura visual e benchmark PT-BR antes de uso comercial.
- Validação: `make ci` passou com 459 testes e 100% de linhas/ramos; inclui revisão concorrente, replay, isolamento e auditoria. Migration 0030 aplicada no `_test` e na base local após backup em `.local/backups/`; worker local atualizado com o código novo. Homologação Meta externa pendente.

## 2026-10-24 — Caminho de entrega consolidado

- Índice das fases atualizado para refletir F02.2c6 e o estado real de F03. Próxima
  entrega definida como F03.3: briefing e roteiro revisável a partir dos materiais,
  com avaliação factual antes de ativação comercial.
- F04 e F06 seguem em adapter fake até homologação externa Meta; avatar F05 é
  opcional para a primeira publicação. Nenhuma capacidade de produção foi ativada
  por esta atualização documental.
- F03.3 exige benchmark PT-BR de qualidade, latência e custo por roteiro aprovado
  antes de substituir o `gpt-5-mini` configurado, agora deprecated; baseline sem IA,
  Luna e Sol são candidatos, sem escolha automática de modelo.

## 2026-10-23 — F02.2c6: recibos e revisão dos envios WhatsApp

- Migration 0029 liga recibos `sent`, `failed`, `delivered` e `read` ao ID Meta sem confundir aceite HTTP com entrega; eventos repetidos ou fora de ordem não regridem estado.
- Decisão do proprietário prepara resposta curta na mesma transação. Pergunta e confirmação compartilham teto diário de tentativas por organização, com bloqueio transacional; resultados incertos não são reenviados.
- API e web administrativas exibem metadados de falhas/incertezas e permitem registrar análise/encerramento sem reenvio. Leitura e revisão exigem staff e auditoria; conteúdo e telefone permanecem fora da projeção.
- Validação local: `make ci` passou com 455 testes e 100% de linhas/ramos; testes cobrem recibos, limite, resposta final, RLS, revisão e auditoria idempotente. Migration 0029 revertida/reaplicada no `_test` e aplicada no banco local após backup em `.local/backups/`. Smoke Meta e custos monetários seguem pendentes; envio real permanece desligado.

## 2026-10-23 — F02.2c5: respostas WhatsApp e confirmação vinculada

- Migration 0028 cria fila durável com destinatário cifrado, prazo de 24 horas e ID Meta. Envio Cloud API fica desativado por padrão e requer chave, token e número configurados.
- Dispatcher revalida vínculo, consentimento, proprietário, telefone e plano; não reenvia tentativas de resultado incerto. `Confirmar`/`Descartar` usam o ID da pergunta ou, sem citação, uma única pergunta aceita nos últimos 30 minutos para o mesmo negócio/remetente. Ambiguidade não altera fatos.
- A aceitação da API ainda não prova entrega; recibos de status, reconciliação, resposta final no canal e smoke Meta seguem pendentes. Nenhuma mensagem real foi enviada.
- Validação: `make ci` com 452 testes, Ruff, mypy e 100% de linhas/ramos. Migration 0028 aplicada no banco local após backup, revertida/reaplicada no `_test`; worker e dispatcher locais reconstruídos com envio desativado.

## 2026-10-23 — F02.2c4: inbox vinculada → decisão editorial

- Migration 0027 dá ao papel restrito do worker a inserção idempotente de decisões de texto, sem abrir acesso ao texto de mensagens para a API.
- O processamento do material grava a proposta na mesma transação; usa o fuso do negócio, o ID do evento e o proprietário do vínculo. A API do dono lista propostas e permite confirmar ou descartar em qualquer ambiente.
- Resposta WhatsApp, comandos de aceite no canal, LLM e publicação continuam pendentes da próxima fatia; smoke externo requer WABA liberada.
- Validação: `make ci` com 450 testes, 100% de linhas/ramos, Ruff e mypy. Migration 0027 aplicada no banco local após backup e revertida/reaplicada no `_test`.

## 2026-10-23 — F02: primeira fatia do assistente editorial conversacional

- Migration 0026 guarda decisões por tenant/negócio e `operation_id`, com RLS e auditoria. O texto original não é persistido nessa tabela.
- Simulador autenticado somente em ambiente local/teste classifica duas entradas claras de preço/agenda de hoje, pede confirmação e permite confirmar ou descartar. Confirmação cria um fato temporário versionado; entradas ambíguas ficam para revisão.
- WhatsApp real, LLM e publicação seguem pendentes; o simulador não envia mensagens externas.
- Validação: `make ci` passou com 450 testes, Ruff, mypy e 100% de linhas/ramos. Migration 0026 aplicada no banco local após backup e revertida/reaplicada no `_test`.

## 2026-10-23 — F03.2c: consumo editorial diário

- Migration 0025 cria projeção SQL restrita a staff para uso editorial do dia UTC,
  por organização, sem liberar leitura direta da tabela do ledger. Endpoint
  auditado devolve tokens reservados, observados, chamadas medidas e incertas.
- Estados de quota usam o limite atual: aviso em 80%, esgotado em 100% e ausência
  de configuração explícita. Custo monetário segue desconhecido até haver tarifa
  versionada; não há alerta automatizado fora do painel.
- Validação: `make ci` com 444 testes, 100% de linhas/ramos, Ruff e mypy;
  teste de integração cobre isolamento de tenant, staff/cliente e agregação.
  Migration 0025 aplicada no `_test` e na base local após backup verificado.

## 2026-10-23 — F03.2c: etapas editoriais correlacionadas

- Auditoria de novos pedidos usa o ID interno único, associado ao `operation_id`
  externo, para não misturar negócios que reutilizem o mesmo ID. Claim do dispatcher
  registra etapa em transação; replay da mesma etapa é deduplicado.
- Migration 0024 cria projeção SQL restrita a staff para ação/data por pedido;
  endpoint auditado não devolve texto, mídia, prompt nem rascunho.
- Histórico legado pode ser parcial. Fluxo WhatsApp/publicação, custos em moeda,
  alertas e avaliação semântica ainda não estão concluídos.
- Validação: `make ci` com 443 testes e 100% de linhas/ramos, Ruff e mypy;
  migration 0024 revertida/reaplicada no `_test` e aplicada no banco local após
  backup em `.local/backups/`.

## 2026-10-23 — F03.2b: abstinência; F03.2c: diagnóstico inicial

- Pedidos editoriais sem fato vigente confirmado terminam com código
  `EDITORIAL_FACTS_REQUIRED` antes da reserva ou chamada paga, mesmo com material.
- Runner sintético registra esses casos como necessidade de confirmação, com zero
  tokens, e conserva os dados do relatório fora do Git.
- Nova rodada live sintética: 3/3 respostas elegíveis válidas, 2/2 casos sem
  fatos bloqueados, 821 tokens de entrada/1.335 de saída. Revisão humana ainda
  encontrou afirmações não fundamentadas; decisão de liberação comercial é
  **não**, até corrigir o contrato e passar por nova avaliação.
- Guarda adicional exige ID de fato citado; título e ângulo expostos são
  reconstituídos de um fato confirmado, enquanto formato/hipóteses/perguntas
  permanecem do modelo para revisão. Testes cobrem a remoção de uma promoção
  inventada do rascunho persistido.
- Migration 0023 cria uma função de projeção de metadados para staff, sem
  liberar leitura cruzada das tabelas editoriais ao papel da API. Endpoint
  `/admin/editorial-operations` audita a consulta e devolve só metadados de até
  100 pedidos por filtro de organização, sem texto, rascunho ou mídia.
- Custo monetário aparece como desconhecido. A linha do tempo completa e a
  leitura excepcional de conteúdo seguem para a continuação da F03.2c.
- Validação: `make ci` com 443 testes e 100% de linhas/ramos; migration 0023
  revertida/reaplicada no banco `_test` e aplicada ao desenvolvimento após
  backup verificado. Eval sintético pago repetido após a guarda, sem dados de
  clientes. A web passou 170 testes/100%, build e Chromium mobile.

## 2026-10-23 — Política planejada de aprendizado e diagnóstico

- F03.2c explicita retenção e personalização por contexto versionado/feedback,
  sem treino automático por cliente ou dataset compartilhado de WhatsApp.
- Visão admin por operação reúne etapas e gastos; leitura de conteúdo fica em
  caminho restrito e auditado. Mudança documental, sem UI/API nova.

## 2026-10-23 — F03.2b: primeiro smoke e avaliação sintética

- Adapter ajustado após o modelo consumir o limite antigo em raciocínio:
  esforço baixo, 1200 tokens de saída e limites no JSON Schema.
- Cinco casos PT-BR sintéticos versionados e runner com `--live` explícito;
  relatório local ignorado pelo Git. Última rodada: 5/5 respostas completas,
  5/5 guardas automáticos, 1.276 tokens de entrada e 1.945 de saída.
- Revisão humana encontrou uma inferência não fundamentada em caso sem fato
  confirmado. Coorte comercial permanece desativada; dados reais não foram usados.
- Worker local lê modo OpenAI, mas a base tinha zero consentimentos ativos,
  pedidos em andamento ou propostas OpenAI persistidas ao fim da avaliação.
- `make ci`: 442 testes, 100% de linhas e ramos, Ruff e mypy aprovados.
- Comparação sintética com `gpt-5.4-mini`: 5/5 respostas completas, 4/5 nos
  guardas; sem troca do modelo local nem escolha de modelo para produção.

## 2026-10-23 — Contrato futuro de conversa editorial no WhatsApp

- F02 define respostas curtas por ação editorial, confirmação explícita para
  preço/horário e limites entre falar com o dono e atender consumidores.
- Jev fica candidato a roteamento fechado após eval; extração de campos livres
  e redação exigem outros componentes. Documentação apenas, sem execução nova.

## 2026-10-23 — F03.2a: sugestões editoriais revisáveis

- Migration 0022 separa consentimento de IA, pedidos idempotentes e ledger de
  tokens reservados por tenant. RLS owner/worker, Temporal com ID determinístico,
  reconciliação de estado incerto e exclusão de sugestões derivadas de material.
- Baseline local por padrão. OpenAI Responses API opcional (`store=false`, JSON
  Schema estrito, saída limitada), com consentimento e quota antes da chamada;
  sem retry pago. Fatos vencidos, plano revogado e material ausente bloqueiam uso.
- A sugestão é um rascunho, sem publicação ou confirmação automática de fatos.
  Teste real do provedor, eval PT-BR e custo monetário aferido ficam pendentes.
- Validação: 442 testes backend com 100% de linhas/ramos, Ruff e mypy;
  migration 0022 revertida/reaplicada no `_test` e aplicada no banco local após
  backup verificado. Web: 167 testes/100% nos quatro critérios, typecheck,
  build, formatação e jornada Chromium. Workers reconstruídos e em execução.
  API local em debug precisa reiniciar para carregar a rota nova.

## 2026-10-23 — F03.1: contexto editorial confirmado

- Migration 0021 cria cabeça e versões imutáveis por tenant/negócio, com RLS
  restrito ao proprietário. API salva com versão esperada e ID de operação,
  rejeita concorrência, oferece histórico e restauração auditada.
- Fatos têm tipo, origem declarada e validade; preço, horário e oferta exigem
  prazo. Preferências ficam separadas de hipóteses. A área do cliente permite
  corrigir e restaurar versões sem publicar ou afirmar conteúdo gerado.
- Sem LLM/Jev, pesquisa externa ou chamadas pagas nesta entrega. F03.2 tratará
  interpretação estruturada, propostas e orçamento após fixar o contexto.
- Validação: 417 testes backend/100% de linhas e ramos, Ruff/mypy, concorrência
  PostgreSQL e rollback/upgrade da 0021 no `_test`. Banco local migrado após
  backup verificado. Web: 158 testes/100% em quatro critérios, build e jornada
  Chromium de edição e restauração.

## 2026-10-23 — F02.2c3b: transcrição de áudio controlada

- Migration 0020 adiciona transcript cifrado ao asset e ledger privado de
  segundos reservados; idempotência por evento e orçamento diário por tenant.
- Worker normaliza áudio a WAV, usa `gpt-transcribe` somente com chave e limite
  explícitos, e não repete chamada paga após submissão. Dispatcher converte
  submissões antigas sem conclusão em estado incerto. API e web mostram texto
  e estados ao proprietário; exclusão do asset remove o transcript.
- Consentimento específico por negócio é exigido para enviar áudio à OpenAI;
  aceite antigo de materiais não basta. O dono ativa/revoga pela API e web.
- Sem credenciais OpenAI configuradas, integração permanece desligada. Smoke
  real Meta/fornecedor e interpretação semântica continuam pendentes.
- Validação: 410 testes backend com 100% de linhas/ramos, Ruff e mypy;
  migration 0020 revertida/reaplicada no `_test` e aplicada localmente após
  backup verificado. Testes cobrem reserva, replay, teto, consentimento,
  conversão, falha incerta e reconciliação. Sem chamada paga real.

## 2026-10-23 — F02.2c3a: materiais de um mesmo envio

- Migration 0019 adiciona identidade estável de grupo à fila e aos assets,
  preservando materiais anteriores como grupos unitários. O correlator usa
  tenant, negócio, remetente e janela fixa de dez minutos; o processamento
  persiste essa identidade e a API a expõe apenas ao proprietário.
- Biblioteca web reúne itens do mesmo envio. Testes cobrem concorrência,
  isolamento entre negócios, virada da janela e persistência até o recibo.
- Validação: 374 testes backend com 100% de linhas/ramos, Ruff e mypy.
  Migration 0019 revertida/reaplicada no `_test`; backup verificado da base local
  antes da atualização para 0019. Integração PostgreSQL passou com logins
  restritos; correlator e worker locais foram reconstruídos e a API respondeu
  200 em `/health/ready`. Nenhum conteúdo Meta real foi processado.
- A transcrição com provedor, reserva de orçamento e ledger forma F02.2c3b.
  Ainda não existe interpretação semântica por LLM/Jev ou harness de agentes;
  WABA real continua restrita.

## 2026-10-22 — F02.2c2: reconciliação de uploads interrompidos

- Cada upload ganha intenção durável, chave S3 única por tentativa e auditoria antes
  de chamar o storage. A finalização do asset remove a intenção no mesmo commit.
- Dispatcher reconcilia intenções vencidas em lotes com lease/fencing, retry e
  auditoria; nunca reivindica uma chave ligada a asset finalizado. A finalização
  trava a intenção e rejeita uma tentativa já reivindicada pela limpeza. Cliente
  S3 agora tem timeouts explícitos. Migration 0018 aditiva com papel restrito.
- Validação: 372 testes backend com 100% de linhas/ramos, Ruff, formatação e mypy;
  sucesso, revogação após upload, corrida com limpeza, falha/retry do storage,
  fencing e isolamento do
  login da API. Migration 0018 revertida/reaplicada no `_test`, aplicada no banco
  local após backup verificado. Worker e dispatcher reconstruídos e em execução.
  Readiness da API local retornou 200. Nenhum evento Meta real ou conteúdo de
  cliente foi usado.
- Pendente: agrupamento/transcrição (F02.2c3), smoke Meta após desbloqueio da
  WABA, staging e inventário periódico do bucket para operação em escala.

## 2026-10-22 — F02.2c1: retenção e exclusão de materiais

- Migração 0017 adiciona prazo de 30 dias aos assets e estado de exclusão com
  lease/fencing e privilégios RLS. API oferece pedido idempotente de exclusão ao
  proprietário; materiais pedidos/vencidos somem da biblioteca e não geram links.
- Dispatcher limpa inbox/fila cifradas vencidas e apaga objetos S3 antes dos
  registros correspondentes. Falha de storage mantém a intenção para retry.
  A web mostra prazo e confirmação de exclusão; links já emitidos duram até 2 min.
- Validação: 367 testes backend com 100% de linhas/ramos; 149 testes web com
  100% nos quatro critérios; uma jornada Chromium de exclusão; Ruff, mypy,
  typecheck, build e formatação aprovados. Migração 0017 revertida/reaplicada no
  `_test`, aplicada localmente após backup. Arquivo sintético removido no
  SeaweedFS e dispatcher atualizado em execução.
- A API iniciada antes da migração pelo depurador VS Code precisa reiniciar com
  F5 para reconhecer o novo head; readiness local fica 503 até esse reinício.
- Reconciliação de upload órfão, agrupamento/transcrição, Meta real e staging
  permanecem pendentes antes de conteúdo real.

## 2026-10-22 — Diagnóstico do sandbox Meta

- App/WABA e número de teste configurados somente no `.env` local; sem segredos
  ou IDs transitórios versionados. Callback HTTPS temporário limitado à rota
  WhatsApp respondeu ao desafio e aceitou POST vazio sintético com HMAC válido;
  requisição sem assinatura recebeu 403 e outras rotas receberam 404.
- Primeiro envio de teste recebeu status `failed` com erro Meta `131031`
  (`Business Account locked`). Inbox local não recebeu subevento real. A Meta
  mostra a WABA de teste como restrita permanentemente e exige verificação da
  empresa antes de iniciar/responder conversas ou adicionar números. Verificação,
  remoção da restrição e confirmação de `subscribed_apps` da WABA estão pendentes;
  mídia e conteúdo de clientes permanecem fora do teste.

## 2026-10-22 — F02.2b2: consumo e biblioteca de materiais

- Migration 0016 adiciona consentimento por negócio, leases/fencing/tentativas
  na fila e recibos privados com RLS. Dispatcher inicia workflow Temporal por
  evento; activity revalida vínculo, proprietário, telefone, consentimento e
  acesso comercial antes e depois de buscar mídia.
- Texto cifrado e originais de foto/áudio/vídeo vão para biblioteca S3 privada;
  Meta download impõe hosts permitidos, limites de tamanho, MIME, checksum e
  inspeção local. API lista recibos e cria URL assinada de dois minutos só para
  proprietário. Revogar consentimento desconecta o canal.
- Compose local usa SeaweedFS 4.39 como storage S3. Migração 0016 validada com
  downgrade/reaplicação no banco `_test`; escrita/leitura/remoção de objeto
  sintético e URL assinada passaram no storage local. Backup da base de
  desenvolvimento salvo antes de aplicar a migration 0016.
- Validação final: 361 testes backend, 100% de linhas/ramos, Ruff, formatação,
  mypy, Compose e build das imagens API/worker passaram. API nova respondeu
  `/health/ready` e expôs três rotas de materiais em contêiner temporário.
- Sem App/WABA e staging, não houve smoke Meta real. Transcrição, resposta,
  geração, retenção/exclusão de assets e produção permanecem pendentes.

## 2026-10-22 — Marca Meu Braço Direito

- Produto renomeado na interface, metadados, logotipo, favicon, e-mails e
  documentação. Pacotes e identificadores técnicos usam `meu-braco-direito`;
  backend configura por `MEU_BRACO_DIREITO_`. Nomes, caminhos e remotos Git preservados.
- Cookies, CSRF, Web Locks e canal de logout atualizados em conjunto, mantendo
  tokens só em memória e as proteções HttpOnly/Origin. Novo login é necessário.
- Migração preserva IDs, senhas/MFA, vínculos, políticas RLS e chaves de idempotência
  de checkouts anteriores. E-mails pendentes recebem a marca nova ao enviar,
  conservando seus links/tokens. Contas de demonstração mantêm IDs estáveis.
- Ambiente local atualizado após backup SQL completo e cópia dos volumes parados;
  originais preservados. PostgreSQL, Temporal e workers usam os nomes novos.
  IDs de usuários/credenciais/negócios/organizações/checkouts comparados ao backup.
  Nenhum workflow ativo ficou na fila antiga; histórico Temporal preservado.
- Testes de navegador ajustados aos seletores e títulos atuais e ao HTML UTF-8
  no retorno externo simulado. Documentação operacional em
  [renomeação do produto](product-rename.md).
- Validação: 136 testes web com 100% de linhas/statements/funções/branches;
  289 testes backend em modo CI com 100% de linhas/branches; tipos, formatação,
  lint, build web e imagens Docker aprovados. Nove jornadas Chromium passaram
  com API/SMTP reais em banco exclusivo `_test`; checkout externo simulado,
  sem pagamento adicional. Screenshots desktop/mobile revisados.
- Migração de uma cópia do banco anterior validou conflito de roles com rollback
  atômico, upgrade, downgrade/reaplicação e preservação de IDs/chaves Stripe.
  Instalação local passou em readiness e título OpenAPI. Nenhuma pendência de
  implementação da marca; reinício do processo F5 continua necessário.
- Reiniciar a API em F5 para reler `.env` e autenticar novamente. Sem publicação,
  commit ou push; configurações de marca em contas externas não foram alteradas.

## 2026-10-22 — F02.2b1: correlação privada de mensagens

- Migration 0015 cria papel/login restrito de correlação e fila cifrada de
  materiais com identidade única, tenant/negócio, retenção e RLS.
- Processo separado associa apenas mensagens posteriores a vínculo ativo;
  descarta comandos e formatos não aceitos, audita e permite concorrência por
  `SKIP LOCKED`. A fila ainda não é consumida por IA ou Temporal.
- Migração 0015 validada com upgrade/downgrade/reaplicação em PostgreSQL
  temporário `_test`; a base local renomeada está em 0015. 289 testes com
  100% de linhas/ramos, Ruff, mypy e configuração Compose passaram. Não houve
  smoke Meta real nem envio de conteúdo ao Temporal.
- Após a migração de marca entrar na cadeia Alembic, uma segunda base temporária
  confirmou upgrade completo desde zero, downgrade até `0015_product_brand`,
  reaplicação da rota e seis testes direcionados. Containers de teste removidos.

## 2026-10-22 — Correção do CI da F02.2a

- GitHub Actions define explicitamente `TEST_META_DATABASE_URL` na porta 5432 do
  serviço PostgreSQL do CI; antes, pytest carregava a URL de exemplo local na
  porta 55432 e falhava na checagem de isolamento do banco `_test`.
- Preparação do banco de teste cria o login restrito `meu_braco_direito_ingest` e concede
  `meu_braco_direito_meta`, necessário aos testes da inbox e do vínculo WhatsApp.
- Pytest exige todas as URLs e o endereço Temporal explícitos sob `CI`, evitando
  que um ambiente remoto use por engano valores do exemplo local.
- Validação local: YAML/URLs do workflow conferidos, setup dos logins executado
  no banco `_test`, guarda de URL ausente exercitada, 278 testes em modo `CI=true`
  com 100% de linhas e ramos, Ruff e mypy aprovados. Execução remota do Actions
  ainda depende de push.

## 2026-10-22 — F02.2a: vínculo comprovado do WhatsApp

- Migration 0014 acrescenta índice cego do remetente à inbox e tabelas de desafio
  e vínculo com RLS por dono/tenant, expiração e unicidade de remetente ativo.
- API cria código único de 15 minutos após verificar dono, telefone e plano; confirma
  somente mensagem assinada do mesmo número. Corridas de confirmação, troca de
  telefone e repetição não vinculam um negócio incorreto; vínculo e revogação
  têm auditoria durável.
- Webhook sintético e testes de falha/concorrência exercitam a prova localmente.
  UI, smoke Meta real, resolução do remetente e mídia/IA continuam pendentes.
- Migration 0014 revertida e reaplicada no banco `_test` e no desenvolvimento
  local, após backup `.local/backups/meu-braco-direito-before-0014-2026-10-22.dump`.
  As tabelas novas estavam vazias antes da reaplicação da política RLS; nenhum
  dado de vínculo foi descartado. 278 testes, 100% de linhas e ramos, Ruff e
  mypy aprovados com comandos equivalentes da `.venv`.

## 2026-10-21 — F02.1: entrada segura do WhatsApp

- Handshake e callback WhatsApp Cloud API com HMAC do corpo bruto, limite de 256 KiB,
  filtro do número/WABA configurados e separação de mensagens/status. Configuração
  ausente desabilita o webhook; nenhum segredo entra em logs/resposta.
- Migration 0013 cria inbox cifrada com dedupe por subevento, RLS e papel isolado.
  Reentregas concorrentes não duplicam registros; login normal não lê a inbox.
  Eventos ficam em quarentena até vínculo comprovado na F02.2.
- Role local criada no cluster existente; banco `_test` validou downgrade/upgrade.
  Backup local `.local/backups/meu-braco-direito-before-0013-2026-10-21.dump` antecedeu
  upgrade aditivo do banco de desenvolvimento. Dados existentes preservados.
- 271 testes backend/100% linhas e ramos; Ruff e mypy passaram. `make ci` não
  executou porque `uv` não está no PATH deste shell; comandos equivalentes da
  `.venv` passaram. Sem teste real Meta, envio, transcrição ou publicação.

## 2026-10-21 — Revisão da análise externa de IA e conhecimento do negócio

- SDD geral, fases F02–F08, PROJECT e interfaces incorporam contexto do negócio
  versionado, separado em fatos confirmados, preferências e hipóteses. Aprovação
  de conteúdo não autentica preço/horário/promoção; dono pode revisar e corrigir.
- Ledger mínimo com reserva atômica é pré-requisito de qualquer operação paga em
  F03/F04, e F07 fica responsável pela evolução comercial/relatórios.
- Geração passa a ter contratos por capacidade, FFmpeg para receitas compatíveis e
  benchmark limitado/consentido. HeyGen, Runway, Kling e Veo são candidatos sujeitos
  a spike, contrato, custo e qualidade; nenhum foi ativado por esta decisão.
- Revisão documental apenas: sem código, migration, teste de execução, acesso a
  credenciais ou mudança de status das fases. ADR em
  `docs/design/business-context-and-generation.md` registra critérios e rejeições.

## 2026-10-21 — Correção do telefone do negócio

- `/app/phone` mostra o destino E.164 do SMS; DDD e número brasileiros recebem
  `+55` automaticamente. Proprietários podem corrigir o telefone depois do
  onboarding. A alteração invalida códigos pendentes e exige nova verificação.
- `PATCH` protegido por owner/RLS e migration 0012 aditiva. Validado com 254
  testes backend, 100% de cobertura e downgrade/upgrade da migration no banco
  `_test`; aplicada também ao banco local sem alterar perfis existentes.

## 2026-10-21 — Conta de operador após revogação

- A consulta de convite agora informa também quando a identidade já foi operadora
  e teve o acesso revogado. A conta sem negócio vê `/staff-access-revoked` após
  login, em vez de entrar automaticamente no onboarding comercial.
- Um novo convite pendente continua sendo apresentado primeiro para permitir a
  reativação por aceite, novo login e MFA. Testes de API e interface cobrem a
  perda do acesso administrativo e o destino após revogação.

## 2026-10-21 — Aceite de convite e e-mails

- Convite válido acessado por outra conta responde
  `INVITATION_EMAIL_MISMATCH`; token expirado, revogado ou já usado mantém
  `INVALID_INVITATION`. A migration 0011 permite consultar apenas o convite
  correspondente ao token apresentado, preservando o isolamento entre contas.
- E-mails transacionais novos usam HTML padronizado e alternativa em texto.
  O worker também reconhece mensagens anteriores pelo assunto e extrai o link
  do corpo, inclusive quando a API em debug ainda está com código antigo.
- `GET /staff/invitations/pending` identifica o convite válido da própria conta
  para separar a entrada de operador do onboarding de negócios.

## 2026-10-21 — Reconciliação e F01.6 local

- Billing agenda consultas canônicas à Stripe para checkouts abertos sem assinatura
  ativa, mesmo se o webhook não chegar. Jobs duráveis têm dedupe por janela de cinco
  minutos, batch limitado e reaproveitam Temporal/lease/fencing. Migration 0008.
- Operadores com MFA convidam por e-mail criptografado, com expiração de 48 horas,
  idempotência, aceite por e-mail verificado e TOTP individual. Revogação cancela
  convite ou encerra sessões de staff; ações são auditadas e RLS impede concessão
  direta por clientes. Migration 0009 e telas `/admin/staff`/`/staff-invite`.
- Verificação de telefone do negócio preparada com Twilio Verify, cooldown, cinco
  tentativas, expiração e checagem `approved` antes de marcar o perfil. A UI
  `/app/phone` mostra indisponibilidade quando não há provedor. Migration 0010.
  Nenhuma entrega real de SMS/WhatsApp ocorreu: conta/credenciais não existem.
  Compose repassa somente as variáveis do provedor à API; o cliente web não recebe
  segredos. Adapter compartilha pool HTTP por processo e o fecha no shutdown.
- Migrações 0009/0010 testadas com downgrade/upgrade em `_test` e aplicadas ao banco
  local após backup; contagens de contas, tenants, negócios, perfis e jobs preservadas.
  Workers billing/auth-mail reconstruídos. API do usuário em F5 requer reinício.
- Readiness compara a revisão do banco com o head Alembic do código, recusando API
  nova sobre schema antigo; scheduler divide candidatos entre workers com
  `SKIP LOCKED` e cobre assinatura anterior vencida.
- Backend: 244 testes/100% linhas/branches, lint/tipos e integração PostgreSQL/Temporal;
  web: 107 testes/100% nos quatro critérios, tipos/build e oito jornadas Chromium,
  inclusive envio/cancelamento de convite ao Mailpit em banco `_test`. Staging AWS
  e envio real de código ficam pendentes; sem deploy, commit ou push.

## 2026-10-21 — Oportunidades de checkout no admin

- Endpoint administrativo paginado lista checkouts atuais abertos ou expirados sem
  acesso ativo, com nome do negócio, e-mail de quem iniciou a contratação e telefone
  informado (indicando se foi verificado). Não retorna link Stripe nem cartão.
- Consulta exige staff/MFA, RLS e auditoria; assinatura/patrocínio ativos não viram
  oportunidade. Índice 0007 para paginação recente, aplicado localmente e testado
  com upgrade/downgrade/upgrade no banco `_test`.
- 219 testes backend com 100% de linhas/branches; mypy aprovado. Sem cobrança nova.
- Smoke somente de leitura na base local confirmou que o negócio informado aparece
  entre as oportunidades abertas. Browser no banco `_test` validou a lista do admin.

## 2026-10-21 — Contrato para novos operadores

- F01.6 explicita convites/revogação auditados de staff, e-mail verificado,
  MFA individual e bootstrap administrativo controlado. Ainda planejado;
  o operador demo permanece restrito ao desenvolvimento local.
- Corrigido no frontend o reuso do campo de senha no passo de MFA, sem mudança
  no backend. Sem alteração de credenciais, cobrança ou dados de clientes.

## 2026-10-21 — Sessão no retorno do checkout

- Reproduzido em Chromium: login em 127.0.0.1 e retorno para localhost geram
  INVALID_SESSION, pois o cookie de refresh é host-only. Pagamento sandbox do
  titular já estava confirmado; nenhuma nova cobrança foi necessária.
- API valida Origin pela allowlist e congela na intenção antes do processamento.
  Migration 0006 adiciona return_origin nullable; legados usam configuração vigente,
  checkouts criados e sua idempotência preservam parâmetros. Produção exige origem
  exata; sem URLs arbitrárias, cookies compartilhados ou token no navegador.
- Testes de origem, replay, worker com configuração alterada, legado e URLs Stripe;
  jornadas browser para restauração após saída/retorno nos dois aliases locais.
- README usa --all-snapshot para a CLI atual. Sem commit/push/deploy.
- Validação: make ci com 218 testes/100% linhas e branches; web com 84 testes/100%,
  tipos/build e sete jornadas Playwright aprovadas. Retorno externo simulado sem
  pagamento; API/SMTP/DB _test reais. Downgrade/reaplicação da 0006 no banco de teste.
- Migration local aplicada preservando contagens de cadastros, sessões e cobrança,
  incluindo a assinatura de teste ativa. Worker billing reconstruído/atualizado;
  API do usuário em F5 precisa reiniciar. Sem nova assinatura ou cobrança.

## 2026-10-20 — F01.5: contratação e acesso

- Stripe escolhido como primeiro adapter para teste/produção, sem alegação de
  liderança de mercado nem cobrança comercial habilitada. ADR/SDD em design/billing.md.
- API de status, intenção de checkout idempotente, webhook assinado com inbox de
  referências, consulta canônica e jobs Temporal. Timers duráveis para expiração,
  lease/fencing, retry limitado e falha rastreável. URLs de pagamento fora do
  histórico Temporal; mensagens sensíveis do SDK não entram em falhas do workflow.
- Migration 0005 com role billing isolada e FORCE RLS. Runtime não confirma
  pagamento; billing não escreve identidade/membership/patrocínio ou auditoria antiga.
- Patrocínio de seis meses com motivo, replay sem extensão e revogação auditada;
  estado pago/teste/patrocinado separado. Auditoria/outbox atômicas, MRR indisponível.
- Cliente /app/billing, admin /admin/billing, busca limitada e contagens reais.
  Checkout indisponível sem keys/Price/valor; callback de sucesso não ativa acesso.
- CI inclui login restrito billing. Compose/debug incluem processo billing,
  inativo para provedores no modo disabled. R$99 continua exemplo de sandbox.
- Downgrade/upgrade da 0005 validado no banco _test; upgrade main preservou
  contagens de contas, organizações, negócios/perfis e memberships. Sem deploy/push.
- Pendentes: conta e credenciais do titular, sandbox real, plano/franquias/termos,
  conciliação periódica/reprocesso, portal/cancelamento, staging/AWS e carga.
- Validação final local: make ci com 206 testes, 100% linhas/branches, lint/tipos;
  frontend 84 testes/100% em quatro critérios, tipos/build/formatação. Cinco
  jornadas Playwright com API/SMTP reais passaram, incluindo uso/revogação de
  patrocínio. Adapter Stripe validado por contratos, não por cobrança em sandbox.
- Imagens API/billing construídas; role billing pronta no Docker e processo
  disabled verificado. Migração local preservou dados existentes. F01.5 permanece
  aberta até validação do provedor e staging; sem commit/push/deploy/cobrança real.
- Rollback completo até base e upgrade head passaram no banco _test, com logins
  restritos reaplicados. Preparo de browser recusou billing apontando para main
  antes de semear/resetar fixtures. Servidores temporários de QA encerrados;
  processos do usuário e o serviço billing local/disabled foram preservados.

## 2026-10-20 — Contexto do negócio e cidade estruturada

- Web amplia atividades com opção livre e permite qualquer cor HEX, além de sugestões.
- API oferece catálogo público IBGE versionado (27 UFs/5.571 municípios), cacheado
  em memória, sem chamadas externas ou acesso a dados de tenant no cadastro.
- Validação conjunta de município/UF/código; migration 0004 aditiva e reversível.
  Perfis legados e hashes de replay mantidos. Código IBGE não equivale a coordenadas.
- Testes de catálogo, incompatibilidade de UF/cidade/código, persistência atômica,
  replay e cores/atividades livres. `make ci`: 131 testes, 100% linhas/branches.
- Downgrade/upgrade da 0004 validado no banco _test. Upgrade local preservou
  contagens de contas, organizações e perfis. API em F5 requer reinício.
- Frontend: 62 testes com cobertura 100% em quatro critérios, formato e build
  aprovados. Quatro jornadas Playwright com API/SMTP reais passaram, incluindo
  novo onboarding desktop/mobile. Build Docker confirmou snapshot de 5.571 cidades
  presente na imagem. Relatórios/sessões de QA locais, sem dados da base principal.
- F01.5/F01.6 e staging continuam pendentes; sem commit, push ou deploy.

## 2026-10-20 — Cadastro local: ORIGIN_REJECTED

- Reproduzido 403 com Origin http://127.0.0.1:5173, endereço anunciado pelo Vite,
  enquanto a API estava configurada com http://localhost:5173.
- Guard de auth aceita ambos os nomes de loopback em development/testing,
  preservando porta/protocolo. Staging/production continuam com origem exata;
  nenhum wildcard/CORS permissivo. Links canônicos e cookies host-only preservados.
- Regressão cobre cadastro/verificação/login/refresh pelo alias, rejeição de
  origem ausente/null, outros hosts, portas e protocolos e isolamento por ambiente.
- Validação: `make ci` aprovado, 117 testes e 100% de linhas/branches; lint e tipos
  aprovados. Reprodução HTTP também confirmou que o proxy Vite preserva Origin.
- Não exige migration. Debug F5 sem reload precisa reiniciar para carregar a correção.

## 2026-10-20 — F01.1–F01.4 implementadas localmente

- Atualizados SDD geral e fases com contratação automática, provisionamento,
  onboarding WhatsApp, admin interno e área do cliente. F01.5 antecipa cobrança mínima.
- Criados SDDs geral/admin/cliente no novo repositório local-spark-web.
- Entregues OIDC/RS256/JWKS com cache/timeout/rotação, identidade por issuer+subject,
  sessão e contexto; HS256 legado limitado a desenvolvimento/testes sem OIDC.
- Migration 0002 adiciona identidade, staff, perfil, consentimentos e registro de
  onboarding; RLS e permissões limitam bootstrap ao primeiro owner e negam hijack.
- Onboarding usa lock transacional por ator, deduplicação, replay e conflito de payload;
  negócio, perfil, consentimentos, auditoria e outbox compartilham transação.
- Admin readonly auditado com métricas reais, busca limitada e paginação; cliente
  não recebe privilégio global. Contas/memberships/staff revogados têm acesso negado.
- Keycloak/Mailpit locais, realm público PKCE e audience da API; seed do operador
  local sem impressão de tokens. Debug passa a iniciar também identidade e e-mail.
- Web independente com SDDs geral/admin/cliente, login, onboarding, áreas distintas e
  estados reais. Documentação de execução atualizada; referência React preservada.
- Evidência: `make ci` passou com **85 testes, 573 statements e 62 branches, 100%**;
  lint/tipos, rollback/reaplicação no banco `_test` e build Docker aprovados.
- Frontend: 31 testes com 100% de cobertura, build e quatro jornadas reais Playwright
  em desktop/mobile. F01 inteira permanece aberta; sem CI remoto/deploy nesta entrega.
- Checkout, verificação WhatsApp, convites e staging permanecem pendentes.

## 2026-10-20 — Cobertura 100% e configuração da suíte completa

- Gate de cobertura elevado de 81% para 100%, incluindo branches e todos os
  módulos de produção existentes, sem novas exclusões.
- Adicionados testes dos contratos HTTP de criação/replay, idempotência e paginação
  no serviço, readiness sem migration, lease perdido durante dispatch e resposta
  inválida da activity no workflow.
- Pytest carrega configuração exclusiva `.env.test.example` e `.env.test` opcional;
  variáveis de ambiente exportadas prevalecem. Integrações PostgreSQL/Temporal
  não são mais puladas por falta de variáveis. Banco continua limitado a `_test`.
- `.env.test.example` versionável; `.env.test` continua ignorado. CI e documentação
  atualizados para o novo gate. Nenhuma regra de produção alterada.
- Evidência: 62 testes passaram; 390 statements e 40 branches cobertos, total 100%.
- `make ci` completo passou sem exportar variáveis `TEST_*` manualmente: lint,
  formatação, tipos e suíte completa. Actionlint validou os workflows atualizados.

## 2026-10-20 — Versionamento e arquivos locais

- Substituído template genérico do `.gitignore` por regras específicas de Python,
  segredos locais, PostgreSQL/Temporal, backups, cobertura e metadados do editor/SO.
- Mantidos versionáveis `.env.example`, `uv.lock`, `.python-version`, CI, testes,
  migrations SQL, documentação e os quatro arquivos compartilhados `.vscode`.
- Nenhum arquivo removido do disco ou do índice; commit/push não executados.
- Validação: `git check-ignore` confirmou 27 caminhos ignorados e 29 caminhos
  versionáveis; nenhum arquivo já rastreado exige remoção do índice. Diff sem erros.

## 2026-10-20 — Correção de Docker nas tarefas VS Code/macOS

- Pré-tarefas do debug usam o executável absoluto do Docker Desktop no bloco `osx`
  e PATH explícito para Compose e credential helpers. Corrige falha de lançamento
  quando o editor não herda `/usr/local/bin` no PATH.
- Validação: ambas as pré-tarefas executadas com PATH herdado restrito a
  `/usr/bin:/bin`; API Docker restaurada e readiness 200 após a verificação.

## 2026-10-20 — Debug VS Code

- Adicionados launch, tasks, seleção de interpreter e extensões recomendadas em
  `.vscode` para depurar a API FastAPI localmente com `.venv` e `.env`.
- Prelaunch sequencial para a API Docker e inicia dependências, liberando porta
  8000 para o debugger. Workers continuam em Docker; debug sem reload.
- Documentados nome do banco, schema e conexão local no DBeaver.
- Validação: quatro JSONs válidos; pré-tarefas executadas; API iniciada com debugpy
  da extensão e argumentos configurados, ready/Swagger/OpenAPI 200. API Docker
  restaurada após smoke. Não foi executada uma sessão interativa no editor.

## 2026-10-20 — Nome e ambiente Meu Braço Direito

- Adotado `local-spark-platform` como repositório principal, preservando seu remoto
  e as alterações locais existentes. Restaurados os arquivos de CI, Docker e
  configuração que não estavam presentes na cópia do repositório.
- Padronizados nome de pacote, Swagger, logs, configuração `MEU_BRACO_DIREITO_`, issuer,
  audience e task queue. Bancos usam `meu_braco_direito_platform` e
  `meu_braco_direito_platform_test`; roles usam `meu_braco_direito_*`.
- Atualizadas senhas locais de administração, runtime e relay, além da chave JWT
  de desenvolvimento. `.env` local criado e ignorado pelo Git; tokens precisam
  ser reemitidos. Nenhuma credencial externa/produção foi alterada.
- Dados PostgreSQL copiados com o serviço parado antes de renomear bancos/roles
  e alterar senhas. Volume anterior mantido. Identidades de demonstração preservadas.
- Histórico Temporal local transferido para volume nomeado persistente. Containers
  anteriores permanecem parados; desenvolvimento passa a usar o novo projeto Compose.
- SDD geral, fase F00, contexto do projeto e instruções locais atualizados.
- Validação: `make ci` passou (54 testes, cobertura 96,05%, lint e tipos);
  migrations revertidas/reaplicadas no banco `_test`; actionlint e build passaram.
  Swagger/health/OpenAPI 200; criação 201, replay 200 e um efeito no workflow.
  Registro anterior e histórico Temporal concluído preservados; JWT antigo rejeitado.

## 2026-10-20 — F00

- Criado repositório local `local-spark-platform`, nome provisório, seguindo convenções
  organizacionais do `spotlight-api`, sem modificar esse projeto ou copiar segredos.
- Implementados API versionada, configuração, JWT verificado, tenants/memberships,
  negócios, RLS, idempotência, auditoria e outbox atômicas.
- Relay com SKIP LOCKED, lease/fencing, timeout RPC e workflow ID estável; activity
  revalida intenção persistida e deduplica o efeito. Temporal real usado nos testes.
- Testes unitários/integração/concorrência, lint, tipos e gate de coverage 81%.
- Containers locais e GitHub Actions de CI/deploy ECS preparados e validados.
- Documentação geral, resumo vivo, nove SDDs de fase e AGENTS.md para continuidade.
- Evidência: 54 testes passando, 96,74% coverage; migration rollback/upgrade,
  actionlint, build Docker e smoke HTTP/outbox/Temporal confirmados.
- Próximo: F01. Pendências comerciais não bloqueiam a fundação, mas devem ser
  resolvidas antes de cobrar, gerar identidades ou publicar para clientes reais.

## 2026-10-20 — Auth própria substitui Keycloak

- Decisão do usuário registrada em `docs/design/native-auth.md` e refletida nos
  SDDs geral/F01/F08, PROJECT, operação e READMEs. OIDC do GitHub/AWS permanece.
- FastAPI implementa cadastro, login, sessão JWT curta/revogável, refresh aleatório
  com hash, cookie HttpOnly, CSRF/Origin, rotação atômica e revogação por reutilização.
- Argon2id com concorrência limitada fora do event loop; verificações de sessão,
  conta ativa e MFA administrativo em cada pedido/renovação. Falhas sanitizadas.
- Staff exige TOTP, segredo criptografado, proteção de replay e recuperação de uso
  único. Reset de senha revoga sessões e preserva MFA; mudança de papel exige prova.
- Verificação/reset com ações de uso único e TTL, outbox criptografada e worker SMTP
  separado com lease/fencing, retry limitado e recuperação de leases expirados.
- Migration 0003 mantém usuários/empresas/vínculos e prepara credenciais sem senha
  para e-mails antigos não ambíguos. Login DB de auth isolado, sem acesso a negócio
  ou concessão de staff; readiness verifica também o banco de autenticação.
- Tokens/credenciais excluídos de parâmetros SQL de diagnóstico e respostas 422.
- Keycloak removido do Compose/debug, container encerrado/removido sem apagar seu
  volume legado. Mailpit permanece local, com SMTP 11025 no host e 1025 no Docker.
- Seed local preserva IDs/senhas/MFA; seed que imprimia JWT sem sessão foi aposentado.
- Frontend usa telas e AuthProvider próprios; bibliotecas OIDC removidas. Cookies
  restauram a sessão após recarga; cache/logout entre abas e tratamento de links
  sucessivos na mesma aba validados por testes.
- Evidência: `make ci` aprovado com 103 testes, **100% linhas/branches** em todos os
  módulos app, sem novas exclusões. Frontend com 59 testes e 100% em quatro critérios.
- Migration downgrade/base/upgrade validado no banco exclusivo _test. O preparo de
  browser recusa main/remoto e não toca dados da aplicação. Build Docker e browser
  registrados após a validação completa. AWS/staging e demais fatias continuam pendentes.
- Validação final: quatro jornadas Playwright reais passaram (staff com MFA/logout,
  cliente/onboarding/recarga/403, registro/verificação/reset/replay e navegação pública).
  Builds web/API/SMTP aprovados. Smoke na imagem Docker confirmou readiness dos
  dois logins DB, login nativo, vínculo antigo preservado, revogação imediata por
  logout e entrega SMTP real no Mailpit. Nenhum provedor de identidade externo usado.

## 2026-11-04 — geocodificação do cadastro e vínculo da identidade

- API GET/POST de geocodificação e confirmação, outbox/Temporal e guard financeiro
  reutilizando origem, piloto, tarifa e limites existentes; nenhum fornecedor pago.
- Coordenadas próprias persistidas, identificação precisa automática, opções
  ambíguas confirmadas pelo titular e retry sem novo HTTP após resposta incerta.
- Admissão exige endereço próprio; nome/versões ficam vinculados por HMAC e são
  revalidados antes da publicação. Pesquisa manual usa a origem salva e inclui
  seu custo no agregado0102; origem de dispositivo segue distinta do cadastro.
- Validação:21 testes aprovados com PostgreSQL `_test`, runtime restrito,
  Temporal local e HTTP simulado; módulos novos com100% de linhas e branches
  (182 statements/26 branches). Downgrade0103→0102 e upgrade vazio aprovados;
  Ruff e mypy10 módulos aprovados. Ensaio externo e descoberta completa continuam
  fora desta fatia. Contrato em `docs/design/business-geocoding.md`.

## 2026-11-04 — integração de referências até 0105

- Publicação privada de resultados e API de leitura/seleção; revisão de ausentes
  restrita ao primeiro resultado do ciclo novo. Publicação: 21 testes, 100% dos
  módulos novos. Dois cenários adicionais de cache/rollback aguardam nova execução.
- Orçamento por pesquisa compartilhado entre titulares: cinco casos SQL aprovados.
- Override manual de Instagram com versão/operação/audit/outbox: 12 testes, 100%.
- Contrato Compass corrigido, run persistido, recuperação por GET e custo terminal
  idempotente: 164 unitários (100% adapter/MAC) e 14 integrações SQL aprovados.
  Nenhuma chamada paga. Metadados oficiais e limites em
  [contratos](evals/reference-provider-contracts-2026-11-04.md).
- Primeira execução integral da retomada: lint/mypy aprovados, 3.993 testes
  aprovados, duas falhas e 99,38% de cobertura. Falhas baseline de identidade do
  login de teste/Temporal e lacunas de cobertura em correção; não registrar como
  `make ci` aprovado. Migrações integradas no código, ainda sem aplicar ao banco local.
- Restam executor real, análise/atualização de perfis, contexto criativo completo,
  validação final e ensaio fictício dentro do teto autorizado.

## 2026-11-04 — transporte de feed e nova regra de vazio

- Feed Instagram possui rede explícita, preço/build/Actor conferidos e custo
  terminal separado; imagens limitadas aos CDNs conhecidos, sem redirects/proxy
  ou retries e sem persistência de conteúdo. Entrada oficial sem skipPinnedPosts,
  MACv2; helper de metadados/custo compartilhado com contatos.
- 357 unitários, 100% linhas/branches em cinco módulos, Ruff/mypy aprovados.
  Nenhum POST pago. A cadeia integrada0105 passou em19 testes SQL adicionais.
- Entrevista definiu Google vazio: ampliar5 → 20 → 50; todos vazios permitem tentar
  novamente sem iniciar seis meses. Regra sendo conectada no executor.

### Configuração do piloto de referências, 04/11

O script `scripts/configure_reference_pilot.py` prepara a política local e o
piloto acumulado de US$ 5, sem zerar consumo ou habilitar fornecedores. Plano
por padrão; aplicação exige banco local/admin separado e preserva configurações
divergentes. 14 unitários e três testes SQL aprovados; execução real ainda pendente. Ver
[operação](design/reference-pilot-operations.md).

## 04/11/2026 — Retomada do baseline de validação

- Corrigida a prova de role para o login runtime do banco isolado, exigindo
  ausência de superuser/bypassRLS. E2E Temporal mantém timeout de 45s.
- Retirados caminhos inacessíveis após C17/C18 em pedidos/render local e
  execução editorial; preservados bloqueios, replay e histórico.
- Acrescentados guards de trace, skill, symlink, vínculo de tentativa, SHA,
  comandos ambíguos e aprovação histórica. 14 integrações dirigidas e 3.555
  testes relacionados aprovados; cobertura parcial de 98,31%, com verificações
  adicionais posteriores. CI integral final ainda pendente.
- [Funções afetadas e limites da evidência](evals/ci-resume-2026-11-04.md).

### Banco local e leitura de referências, 04/11

Banco de desenvolvimento atualizado de 0099 para 0105 após backup privado
`.local/backups/pre-reference-20261104-111303-372421.dump`, com índice do arquivo
validado pelo pg_restore da mesma versão. A leitura de referências do negócio
informado passou usando runtime restrito e autorização de titular ativo. Isso
valida o serviço/banco; a sessão autenticada do navegador ainda não foi repetida.
O banco da aplicação não foi usado como banco de testes.

### Análise estruturada de publicações, 04/11

O adapter Jev aceita legenda e/ou imagem em memória e devolve apenas códigos
de um vocabulário próprio. A agregação gera até nove padrões gerais de tom, temas,
formatos e elementos visuais, sem conteúdo das publicações. 65 testes passaram
com 100% de linhas e branches nos dois módulos novos; Ruff e mypy aprovados.
Persistência, agenda de seis meses e uso no gerador permanecem em integração.
O teto local acumulado de US$ 5 foi configurado; flags persistentes continuam
desligadas e não houve chamadas pagas nesta retomada.

## 2026-11-04 — Revisão da própria loja e expansão de resposta vazia

- Persistência atômica da conclusão própria do matcher com notas e semelhança; confirmação compartilhada auditada e retomada da mesma execução.
- Loja própria excluída do ranking e publicação; Google names/endereço/tipos permanecem transitórios.
- Resposta vazia amplia pelos raios 5/20/50 sem mudar preferências; cache/custos/ciclo revalidados e limite financeiro compartilhado.
- Rodada completamente vazia preserva seleções e permite nova tentativa quando ainda não confirmada; resultado e replay sobrevivem à liberação do ciclo.
- Banco dedicado e restrito validou upgrade/downgrade, revisão compartilhada, exclusão, fallback, orçamento e replay. Feed/agenda e consumo editorial seguem na próxima fatia.

Validação concluída da fatia: oito integrações e 45 unitários aprovados; 100% de cobertura em 149 linhas/30 ramos dos cinco módulos, mypy e Ruff. Roundtrip vazio 0107 → 0106 → 0107 aprovado. Cache compartilhado mantém dados históricos sem expor tokens.

### Execução integrada da descoberta, 04/11

0106+0107 conectam admissão, Temporal, Google, Jev, Apify e publicação sob o
ledger existente. A API recebe operação e carrega contexto/raio do servidor;
retomada comprovada do Apify não repete Google/Jev. A tela usa o estado canônico
da família de raios. Flags persistentes continuam desligadas. A validação dirigida
passou em 57 testes, incluindo 17 integrações, com cobertura integral dos módulos
novos de execução; adapters e wiring passaram nos recortes próprios. CI integral
e ensaio pago permanecem pendentes. Veja docs/design/reference-discovery-execution.md.


### Referências escolhidas na geração — fatia 0110

Novas propostas capturam a seleção canônica e os aprendizados da versão exata
do perfil em `reference_generation_snapshot`, separado do histórico manual.
Briefing editorial e peça visual usam a mesma cópia imutável. Ausência de análise
e cobertura parcial permanecem explícitas; notas internas e semelhança orientam
a seleção e não autorizam afirmações comerciais. Posts, legendas e imagens de
terceiros não são armazenados nem enviados como referências visuais.

Retirada ou troca de perfil bloqueia novo efeito que utilizaria a associação
antiga; uma alteração durante o efeito impede aceitar o resultado editorial.
A revalidação não substitui a cópia histórica. Prévias concluídas e traces
continuam acessíveis pelas regras existentes. Propostas legadas com coluna
nula conservam o fingerprint e o significado de suas indicações manuais.
Não há truncamento silencioso a32 referências; o limite de tamanho do pedido
editorial continua sendo conferido antes da reserva.

Contrato e validação em [integração de referências na geração](design/reference-generation-context.md).
177 testes unitários e 13 casos PostgreSQL passaram nos recortes desta fatia,
incluindo leitura 0108 e geração visual com HTTP simulado. A agenda completa e
o CI integral continuam pendentes; essas provas não demonstram qualidade comercial.

### 2026-11-04 — persistência e agenda de aprendizados (0108)

- Associações canônicas de perfis manuais/sugeridos e sincronização atômica nos
  escritores; janela imediata no aceite/troca e aniversários de seis meses.
- Run de coleta persistido, retomada com o mesmo identificador, bloqueio por
  orçamento/configuração sem encerrar a janela e cancelamento após remoção/troca.
- Padrões próprios comprovados, nome oportunista Apify e estado explícito de
  análise; leitura compartilhada pelos titulares e revalidação para geração.
- Validação: 36 integrações dirigidas, 11 unitários (store 100%, 84 linhas/6 ramos),
  Ruff/mypy e roundtrip vazio 0109→0107→0109. As fatias de execução, snapshot/UI e
  o ensaio real são validados separadamente; CI final ainda deve ser concluído.

### Aprendizados das referências na API e na jornada, 04/11

O GET autenticado `reference-learnings` entrega somente os estados, datas e
padrões persistidos para as referências escolhidas e sua associação vigente.
Titulares ativos compartilham essa leitura; viewer, outro tenant e sessão ausente
são rejeitados. A consulta não inicia efeitos nem altera a agenda. Quando o feed
já obtido forneceu um nome válido, a tela o apresenta junto ao @; na ausência,
continua usando o perfil. Não há nova chamada para obter nome.

O painel distingue espera, execução, indisponibilidade, análise concluída/parcial
e atualização programada. Seleção, correção do @ e referências próprias
invalidam a leitura. Não afirma sucesso enquanto os padrões não estão salvos.
16 testes unitários passaram com 100% de linhas/branches dos três módulos de
leitura; dois testes HTTP/PostgreSQL passaram com runtime restrito e provaram
isolamento e ausência de novas reservas, resultados, eventos ou auditorias no
GET. Mypy e Ruff passaram. A web passou em 100 testes focados/100% das quatro
métricas e em Chromium 390/1440px com fixtures locais. CI integral combinado e
ensaio externo controlado continuam como gates da entrega completa.
