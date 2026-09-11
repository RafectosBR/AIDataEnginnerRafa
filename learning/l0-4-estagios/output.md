# l0-4-estagios — Output

> Registro de proveniência para `learning/l0-4-estagios/`. Ver fluxo completo em
> [`../../LEARNING_CHARTER.md`](../../LEARNING_CHARTER.md).

## Aula de Origem

- **Arquivo fonte:** `D:\Formacao AI DataEnginner\LAYER 0  MINDSET AI-NATIVE ENGINEER\A3  Os 4 Estágios Onde Você Está na Jornada AI.json`
- **Título inferido:** "Os 4 Estágios da Jornada AI: Do Explorador ao AI Native Engineer"
- **Layer:** Layer 0 (Mindset AI-Native Engineer) -- quarta aula processada, sequência de `A0`,
  `A1` (`../l0-mudanca-paradigma/`) e `A2` (`../l0-code-orchestrator/`).
- **`dominio_principal` (do JSON):** "Adoção de Inteligência Artificial, Mentalidade e Maturidade
  em IA"
- **Nível:** iniciante para intermediário

## Classificação (conforme `LEARNING_CHARTER.md`)

Mesmo domínio das aulas anteriores -- estende `.claude/kb/mindset/`.

**Achado principal: esta aula resolve um gap aberto desde a A0.** O framework "Estágios de
Maturidade em IA" (Exploração→Otimização→Automação→Transcender) apresentado aqui é o mesmo "4
Estágios de Níveis de IA" que `concepts/niveis-de-ia.md` documentava parcialmente (só o Nível 1
"AI Curious" e o Nível 4 "constrói qualquer solução" estavam claros; níveis 2-3 estavam
`[REVISAR]` desde A0, com `confidence: 0.75`). A aula A3 é literalmente titulada "Os 4 Estágios"
e apresenta o framework como validado por dados de mercado externos (PwC Brasil) -- confirma que
é a mesma progressão, agora com todos os 4 estágios detalhados.

## O que foi Gerado

**Reescrito por completo** (gap resolvido, não é extensão parcial):
- `concepts/niveis-de-ia.md` -- os 4 estágios completos, "Control Freak" (Estágio 2), "True
  Peer" (Estágio 3), confidence 0.75 → 0.90.

**Estendido** (conteúdo que reforça temas já documentados, sem duplicar):
- `concepts/ai-native-engineer.md` -- seção "'Usar IA' vs. 'Ser AI Native'" com o dado PwC (71%
  dos brasileiros usam IA) e a citação "AI makes you faster... zero influence on your decisions."
- `concepts/mindset-meta-skills.md` -- nota de que o instrutor também chama essa camada de
  "Layer Zero".
- `concepts/pilares-primitivos.md` -- nota de que "Control Freak" (aula A3) é o mesmo erro que
  "microgerenciar" já documentado em Common Mistakes.

**Novo pattern** (processo concreto, genuinamente distinto do `framework-4-pilares.md` já
existente):
- `patterns/automacao-overnight.md` -- os 7 passos do exemplo do instrutor (reunião → transcrição
  → MCP → sub-agente prioriza P0-P3 → agente overnight → PRs prontos), exemplo prático do
  Estágio 4/Transcender.

**Mapa mental atualizado** ([`mapa-mental/data/mindset.json`](../../mapa-mental/data/mindset.json))
-- nó antes vermelho (REVISAR) "Níveis 2-3: não caracterizados" foi resolvido e perdeu a cor de
alerta; ramo "Níveis de IA" ganhou os 4 estágios completos + Control Freak/True Peer + a citação
de mercado; ramo "Patterns/Processos" ganhou o novo pattern de automação overnight.

**Manifesto atualizado:** [`.claude/kb/_index.yaml`](../../.claude/kb/_index.yaml) -- nova
entrada em `sources`, novo pattern registrado, confidence de `niveis-de-ia` atualizada,
`last_updated: "2026-08-29"`, changelog detalhando a resolução do gap.

## Suposições / [REVISAR]

- Assumi que "Estágios de Maturidade em IA" (A3) e "Níveis de IA (4 estágios)" (A0) são o MESMO
  framework, não dois frameworks paralelos -- baseado no título idêntico ("Os 4 Estágios"), na
  contagem idêntica (4), e no alinhamento conceitual do Estágio 1/Exploração com o antigo "AI
  Curious" e do Estágio 4/Transcender com o antigo "constrói qualquer solução" = AI Native
  Engineer. Não há confirmação explícita do instrutor de que são o mesmo framework "renomeado" --
  se uma aula futura contradisser essa leitura, revisar `concepts/niveis-de-ia.md`.
- `mcp_validated` continua `null` -- mesmo motivo das aulas anteriores.
- **5 perguntas em aberto do JSON** (construção de frota de agentes, detalhes técnicos do MCP por
  tags, configuração de priorização P0-P3, papel do "orquestrador mental" no Estágio 3 vs.
  Estágio 4, ferramentas específicas para agentes overnight) foram anexadas à seção "Gaps / Open
  Questions" de `.claude/kb/mindset/index.md`, sem inventar respostas.
- Nenhum arquivo do ShopAgent foi tocado.
