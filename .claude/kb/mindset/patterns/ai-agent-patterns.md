# AI Agent Patterns (Catálogo / Glossário)

> **Purpose**: Vocabulário dos sistemas agênticos -- a taxonomia workflow vs. agêntico e os
> padrões dentro de cada família. Catálogo de mindset (aula A7); a prática profunda de cada um
> vem nos workshops do Layer 1.
> **MCP Validated**: N/A -- taxonomia do manifesto do curso (alinhada ao "Building Effective Agents").
> **Nota de escopo**: quando os workshops do Layer 1 detalharem cada padrão, este catálogo
> provavelmente vira o domínio `.claude/kb/agent-patterns/` -- por ora vive no mindset como
> glossário para "diagnosticar, comunicar e decidir" (ver
> [A Linguagem dos Padrões](../concepts/linguagem-dos-padroes.md)).

## As Duas Famílias

| | **Workflow** | **Agêntico (Agentic)** |
|---|---|---|
| Topologia | linear | grafo |
| Controle | humano | do próprio sistema (autonomia) |
| Caminho | previsível, determinístico, fixo | adaptativo, dinâmico, com feedback loops |
| Core | etapas encadeadas | LLM + planejamento + reflexão + ferramentas |
| Exemplo | pipeline de dados (input → processa → valida → output) | agente que analisa, entende e decide sozinho |

**Regra de Pareto da aula:** ~80% dos casos de hoje podem ser **workflow** (previsível, humano no
loop -- "muita coisa não precisa ser agêntica"). Mas os ~20% agênticos trazem ~80% do resultado.

> "O agente é bom ou não? Depende do que você **embrulha** ele." -- com ferramentas certas, boa
> reflexão, bom prompt, bom contexto e **guardrails**, ele tem autonomia com segurança.

Sistemas reais **combinam** 2, 3, 4+ padrões. A pergunta não é "qual padrão", é "quais fechos eu
quero entregar, quais componentes, e como se conectam".

## Padrões de Workflow

| Padrão | O que é | Quando usar |
|--------|---------|-------------|
| **Prompt Chaining** | cada etapa alimenta a próxima (análogo a ETL: extract → transform → load) | decompor um processo em passos sequenciais de refinamento progressivo |
| **Routing** | classifica a entrada e roteia para o tratamento correto **antes** de processar | tipos de entrada heterogêneos (ex: classificar um ticket antes de bug fix / spec / doc) |
| **Paralelização (split-merge)** | divide o trabalho entre workers/subagentes em paralelo, depois faz o merge | subtarefas independentes que podem rodar ao mesmo tempo |
| **Orchestrator Workflows** | um orquestrador comanda tarefas especializadas (um escreve SQL, um valida schema, um valida teste) e integra | coordenar componentes especializados de forma centralizada |

## Blocos dos Sistemas Agênticos

| Bloco | O que é | Nota |
|-------|---------|------|
| **Reflection** | loop de gerar → revisar → corrigir → testar, até passar. "Thinking / thinking harder / deep thinking" | **todo** sistema agêntico tem reflexão -- é como ele valida contra o ambiente e itera |
| **Tools (Ferramentas)** | o que o agente pode acionar: API REST, query SQL, busca -- via MCP | "munir o agente com as ferramentas corretas. Sempre." |
| **Planning (Planejamento)** | decompõe o objetivo numa to-do list; subtarefas paralelas ou sequenciais | ex: migrar um legado → mapear dependências → planejar → executar |
| **Multiagentes** | vários agentes em tarefas específicas ou numa lista compartilhada | escala autonomia; "tira o humano do loop cada vez mais" |

## Fluxo de um Sistema Agêntico (topologia em grafo)

```text
LLM recebe o prompt
  → Planning: entende o objetivo, cria a to-do list (subtarefas ∥ ou sequenciais)
  → Reflection: olha o ambiente, valida, itera, se auto-corrige
  → Tools: executa (API REST / SQL / busca via MCP)
  → feedback loop: repete até atingir o objetivo
```

## Como Isto Entra no Processo Mental

- **Diagnosticar** = reconhecer "isto é um routing", "isto pede reflection".
- **Comunicar** = pedir ao agente usando o nome do padrão (narrowing -- ver
  [A Linguagem dos Padrões](../concepts/linguagem-dos-padroes.md)).
- **Decidir** = workflow ou agêntico? Quais padrões combinar? (a etapa Decidir dos 3 pilares).

Conecta com a etapa **Pensar** de [Framework dos 4 Pilares](framework-4-pilares.md) e com as
**Interfaces** de [Análise Sistêmica](analise-sistemica-3-perguntas.md) (orchestrator e routing
são, no fundo, contratos entre componentes).

## See Also

- [A Linguagem dos Padrões](../concepts/linguagem-dos-padroes.md) -- por que nomear o padrão importa
- [Análise Sistêmica: 3 Perguntas](analise-sistemica-3-perguntas.md) -- interfaces como contratos
- [Governança e Pilares de Produção](../concepts/governanca-e-pilares-producao.md) -- guardrails que dão autonomia segura ao agente
- [Quality Gates e Score de Confiança](quality-gates-e-score-confianca.md) -- verificar "cada pedaço" do que o agente entrega
