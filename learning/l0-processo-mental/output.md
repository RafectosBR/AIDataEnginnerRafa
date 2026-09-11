# l0-processo-mental — Output

> Registro de proveniência para `learning/l0-processo-mental/`. Ver fluxo completo em
> [`../../LEARNING_CHARTER.md`](../../LEARNING_CHARTER.md).

## Aula de Origem

- **Arquivo fonte:** `D:\Formacao AI DataEnginner\LAYER 0  MINDSET AI-NATIVE ENGINEER\A5 O Processo Mental Pensar Antes de Construir.json`
- **Título inferido:** "O Processo Mental AI Native: Pensar Antes de Construir e a Jornada do Vibe ao Spec-Driven"
- **Layer:** Layer 0 (Mindset AI-Native Engineer) — sexta aula processada, sequência de `A0`
  (`../l0-manifesto/`), `A1` (`../l0-mudanca-paradigma/`), `A2` (`../l0-code-orchestrator/`),
  `A3` (`../l0-4-estagios/`) e `A4` (`../l0-nova-identidade/`). Corresponde ao **Ato 2 / AL-5**
  do manifesto ("A Nova Identidade", segunda aula do ato).
- **`dominio_principal` (do JSON):** "Engenharia de IA, Desenvolvimento de Software com IA,
  AI Native, Context Engineering"
- **Nível:** intermediário
- **Slides preservados (não arquivados — mesma prática das aulas anteriores):**
  - `A5 ... 1.png` — "Nível 1 de 3 · Vibe Coding Reativo" — prompt vago `"fix the bug in my code"`, resultado "depende da sorte"
  - `A5 ... 2.png` — "Nível 2 de 3 · Structured Vibe Intencional" — prompt com contexto/constraints, "previsível, mas manual"
  - `A5 ... 3.png` — "Nível 3 de 3 · Spec-Driven Dev Arquitetural" — SDD spec com `## Problem / ## Requirements / ## Constraints`, "production-ready"

## Classificação (conforme `LEARNING_CHARTER.md`)

Mesmo domínio das aulas anteriores — **estende `.claude/kb/mindset/`**.

Seguindo o padrão consolidado em A2/A3/A4 (**estender > duplicar**; arquivo novo só para conteúdo
genuinamente distinto). A5 traz três blocos concretos ainda não documentados → 3 arquivos novos;
o resto foi mesclado.

### Achado principal

A5 é a fonte conceitual do **portão de confiança** e do fluxo mental que sustentam a metodologia
de agentes deste repo — o exemplo "score > 90% deixa passar" e a "frota de agentes
hiperespecializados com base de conhecimento" descrevem a arquitetura KB + `.claude/agents/`.

## O que foi Gerado

**Arquivos novos (3):**
- `concepts/vibe-coding-ao-spec-driven.md` (confidence 0.90) — os 3 níveis de intencionalidade
  na abordagem de **uma tarefa**: Vibe Coding reativo → Structured Vibe intencional → Spec-Driven
  arquitetural. Inclui a Lei do Input=Output, o argumento do "mood", o mesmo bug
  (`UserService.getById` NPE) resolvido nos 3 níveis, e a analogia cirurgião/arquiteto no ângulo
  "planejamento". Explicitamente distinto dos 4 Estágios de `niveis-de-ia.md` (pessoa/empresa).
- `concepts/context-engineering.md` (confidence **0.70**) — introdução ao "multiplicador acima do
  prompt". Confidence baixa de propósito: a própria aula adia o "como fazer" para o Layer 1, onde
  deve nascer um domínio próprio (`.claude/kb/context-engineering/`). Arquivo curto, com gap
  explícito e ponte para lá.
- `patterns/quality-gates-e-score-confianca.md` — a escada de 5 degraus da revisão: humano →
  1 agente → dual review → quality gates → score de confiança decide. Resolve parcialmente 2
  perguntas em aberto da A4.

**Estendidos (sem duplicar):**
- `patterns/framework-4-pilares.md` — seção "O Processo Mental (Pensar → Especificar → Delegar →
  Revisar)": torna o grounding um passo explícito (era "Passo 0" na A2) e aponta a etapa Revisar
  para o pattern novo. **Arquivo agora em 196 linhas — perto do limite 200.**
- `concepts/especificacao-de-alta-qualidade.md` — seção "A Lei do Input = Output (aula A5)".
- `concepts/niveis-de-ia.md` — nota de desambiguação (4 estágios da pessoa ≠ 3 níveis da tarefa).
- `concepts/pilares-primitivos.md` — seção "Pensar precede Especificar (aula A5)".
- `index.md` — 3 arquivos novos registrados (navegação, Key Concepts, Learning Path, Agent
  Usage); perguntas A4 sobre quality gate/evals marcadas **[Parcialmente resolvido pela A5]**;
  bloco de perguntas em aberto da A5 adicionado.
- `quick-reference.md` — tabela "Os 3 Níveis de Intencionalidade", frases-chave, 2 linhas em
  Common Pitfalls, 2 linhas em Related Documentation.

**Mapa mental** (`mapa-mental/data/mindset.json`) — 4 ramos novos sob a raiz (ids 113, 117, 123,
126): "O Processo Mental", "Os 3 Níveis de Intencionalidade", "Context Engineering", "Quality
Gates e Score de Confiança" (filhos 114–129). Nó 32 (Ato 2) atualizado: AL-5 processada. Nós 110–112
(perguntas A4 sobre quality gate/evals/pipeline de decisão) mudaram de vermelho para âmbar
`#f59e0b` (parciais). 2 perguntas novas em aberto (ids 130–131). Validado por estrutura: JSON
válido, **129 nós**, sem id duplicado, sem parentId órfão, raiz única — sem screenshots, conforme
[protocolo](../../MEMORY.md).

**Manifesto** (`.claude/kb/_index.yaml`) — `last_updated: "2026-09-03"`, nova entrada em
`sources`, 2 concepts + 1 pattern registrados (confidences 0.90 / 0.70 / n-a), changelog
detalhando a aula A5.

## Suposições / [REVISAR]

- **A5 = Ato 2 / AL-5.** O JSON não numera a aula; a associação vem da sequência (A4 = AL-4,
  Ato 2 vai de AL-4 a AL-5) e do rótulo do Ato 2 no `mapa-mental` nó 32. Se uma aula futura
  contradisser, revisar.
- **`context-engineering.md` ficou no domínio `mindset`, não como domínio próprio.** Decisão:
  a aula só introduz o conceito e adia o detalhe para o Layer 1. Quando a aula de Layer 1 sobre
  Context Engineering for processada, provavelmente nasce `.claude/kb/context-engineering/` e
  este arquivo vira ponteiro (ou migra). Confidence 0.70 sinaliza o estado parcial.
- **`framework-4-pilares.md` em 196/200 linhas.** Não foi cortado para caber; se a próxima aula
  precisar estender de novo, dividir o arquivo (ex: extrair "Versão Estendida (aula A2)" e
  "O Processo Mental (aula A5)" para um pattern separado).
- **`quick-reference.md` em ~131 linhas** (limite nominal 100). Desvio já registrado no
  output.md da A4 e agravado aqui — o domínio absorveu 6 aulas numa única referência. Minhas
  adições foram enxugadas ao mínimo; revisar/dividir a referência numa aula futura.
- **`mcp_validated` continua `null`** — manifesto/filosofia do curso, sem doc técnica externa.
- **Slides não arquivados** — mesma prática das aulas A0–A4 (só `transcript.json` + `output.md`
  no `learning/`). Conteúdo dos 3 slides capturado em `concepts/vibe-coding-ao-spec-driven.md`.
- Nenhum arquivo do ShopAgent foi tocado.
