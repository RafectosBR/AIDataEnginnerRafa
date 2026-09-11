# l0-linguagem-dos-padroes — Output

> Registro de proveniência para `learning/l0-linguagem-dos-padroes/`. Ver fluxo completo em
> [`../../LEARNING_CHARTER.md`](../../LEARNING_CHARTER.md).

## Aula de Origem

- **Arquivo fonte:** `D:\Formacao AI DataEnginner\LAYER 0  MINDSET AI-NATIVE ENGINEER\A7  A Linguagem dos Padrões Vocabulário Arquitetural.json`
- **Título inferido:** "A Linguagem dos Padrões: Vocabulário Arquitetural para IA Native e Sistemas Agênticos"
- **Layer:** Layer 0 (Mindset) — oitava aula processada. **Ato 3 / AL-7** — o 2º dos modelos
  mentais (o 1º foi A6, Pensamento Sistêmico).
- **`dominio_principal` (do JSON):** "Arquitetura de Software, Engenharia de Prompt, Sistemas
  Agênticos e IA Native"
- **Nível:** intermediário
- **Slides:** nenhum `.png` na pasta (só `.json`, `.mp4`, `.txt`).

## Classificação (conforme `LEARNING_CHARTER.md`)

Mesmo domínio — **estende `.claude/kb/mindset/`**. Molde concept + pattern (como A6).

**Aula de taxonomia / vocabulário** — maior densidade de conteúdo que A5/A6 (introduz ~8 padrões
de agente nomeados + a distinção workflow/agêntico + precedente GoF/sistemas distribuídos).

## O que foi Gerado

**Arquivos novos (2):**
- `concepts/linguagem-dos-padroes.md` (confidence 0.88) — o modelo mental: vocabulário preciso
  faz o "narrowing" no mecanismo de atenção; genérico vs. específico; "cada conversa começa do
  zero" sem padrões; precedente GoF (1994) e sistemas distribuídos (~2010); os 3 pilares
  **Diagnosticar / Comunicar / Decidir**; adaptar a linguagem ao interlocutor; "patterns e como
  perguntar > sintaxe de linguagem".
- `patterns/ai-agent-patterns.md` — **catálogo/glossário**: taxonomia workflow vs. agêntico;
  4 padrões de workflow (prompt chaining, routing, paralelização/split-merge, orchestrator) +
  4 blocos agênticos (reflection, tools/MCP, planning, multiagentes); Pareto 80/20;
  "o agente é bom? depende do que você embrulha ele"; padrões se combinam.
  **Nota de escopo no header:** quando os workshops do Layer 1 detalharem cada padrão, este
  arquivo provavelmente vira o domínio `.claude/kb/agent-patterns/`. Por ora é glossário de
  mindset para "diagnosticar/comunicar/decidir".

**Estendidos (sem duplicar):**
- `concepts/software-3-0.md` — "No Software 3.0, vocabulário > sintaxe de linguagem".
- `concepts/mindset-meta-skills.md` — lista dos modelos mentais do Ato 3 (AL-6 e AL-7 feitos;
  AL-8 = "os 4 pilares/interfaces para interagir com agentes", anunciado ao final da A7).
- `concepts/especificacao-de-alta-qualidade.md` — vocabulário preciso é parte do "detalhe >
  genérico".
- `index.md` — 2 arquivos registrados; gap da A1 sobre "padrões de design agênticos" →
  **[Parcialmente resolvido pela A7]**; gap da A0 sobre "4 paradigmas" → nota de relação;
  bloco de perguntas em aberto da A7 (com destaque para o gap da **AL-8**).
- `quick-reference.md` — seção "AI Agent Patterns", os 3 pilares, 3 frases-chave.

**Não editei** `patterns/framework-4-pilares.md` (196/200) nem
`patterns/analise-sistemica-3-perguntas.md` — as ligações ("diagnosticar/comunicar/decidir" na
etapa Pensar; orchestrator/routing como contratos entre interfaces) são cross-references nos
arquivos novos.

**Mapa mental** (`mapa-mental/data/mindset.json`) — 2 ramos novos sob a raiz (ids 145 e 152,
filhos 146–158): "A Linguagem dos Padrões" e "AI Agent Patterns -- Catálogo". Nó 33 (Ato 3):
AL-6 **e** AL-7 processadas. Nó 54 (gap "4 paradigmas multiagente") de vermelho → âmbar. 2
perguntas novas em aberto (ids 159–160). Validado: **158 nós**, 1 raiz, 0 duplicados, 0 órfãos —
sem screenshots.

**Manifesto** (`.claude/kb/_index.yaml`) — nova entrada em `sources`, 1 concept (0.88) + 1
pattern registrados, changelog detalhando a A7. `last_updated` já era `2026-09-09` (mesma data
da A6).

## Suposições / [REVISAR]

- **A7 = Ato 3 / AL-7.** Sequência (A6 = AL-6) + o próprio conteúdo (2º "modelo mental" /
  "framework de análise e decisão" do Ato 3). O JSON não numera.
- **"NCP" = MCP.** A transcrição diz "NCP"; o JSON já anota "(provavelmente MCP - Model Context
  Protocol)". Registrei como **MCP** nos arquivos, com nota.
- **AI Agent Patterns dentro do `mindset`, não domínio próprio** — decisão consciente, mesmo
  critério do `context-engineering.md` (A5). Header do catálogo sinaliza a possível graduação
  para `.claude/kb/agent-patterns/` quando o Layer 1 chegar.
- **`quick-reference.md` DIVIDIDO POR ATO** (decisão do usuário nesta sessão). Ficou:
  - `quick-reference.md` (105 linhas) -- fundamentos do manifesto: identidade, paradigma, 4
    pilares, 80/15/5, Day One, decision matrix, pitfalls e frases evergreen. É o núcleo estável,
    não cresce por aula.
  - `quick-reference-modelos-mentais.md` (64 linhas, novo) -- ferramentas de raciocínio A5-A7:
    3 níveis Vibe→Spec, escada da revisão, análise sistêmica 3 perguntas, agent patterns,
    diagnosticar/comunicar/decidir + pitfalls e frases dos modelos mentais. **AL-8 e AL-9 vão
    para cá.**
  - `_index.yaml` `entry_points` e `index.md` "Quick Reference" atualizados.
  - `quick-reference.md` ficou em 105 (5 acima do limite nominal 100) -- aceitável para o núcleo
    que agora não cresce; o crescimento por aula foi isolado no arquivo novo.
- **`framework-4-pilares.md`** — split ainda pendente (não estourou porque não editei).
- **`mcp_validated` continua `null`** — manifesto/filosofia do curso.
- Nenhum arquivo do ShopAgent foi tocado.
