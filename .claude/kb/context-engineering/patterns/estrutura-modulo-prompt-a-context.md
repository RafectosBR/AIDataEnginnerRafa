# Estrutura do Módulo "De Prompt Engineering a Context Engineering"

> **Purpose**: Roteiro de proveniência do módulo -- o que a aula A0 já cobriu e o que ela
> explicitamente adia para aulas futuras, para não inventar profundidade antes da hora.
> **MCP Validated**: N/A -- estrutura do curso, não de uma tecnologia externa.

## When to Use

- Ao processar uma nova aula deste módulo, para saber onde ela se encaixa e quais gaps resolve
- Ao decidir se uma pergunta sobre Context Engineering já tem resposta neste domínio ou se é
  gap explícito de uma aula futura

## Origem: Módulo 2 do Curso

Este módulo é o **"Módulo 2 -- Context Engineering"** citado no roteiro pós-fundamentos
revelado pela aula A11 do módulo anterior (GNI Fundamentals) -- ver KB `llm-internals`:
[Estrutura do Módulo GNI Fundamentals](../../llm-internals/patterns/estrutura-modulo-gni-fundamentals.md) >
"A11: Aula de Encerramento". Confirma a previsão feita em KB `mindset`:
[Context Engineering (introdução)](../../mindset/concepts/context-engineering.md): nasceu
domínio próprio, como antecipado.

## O Que as Aulas A0-A1 Já Cobriram (A3: ver seção própria abaixo)

| Tema | Status |
|---|---|
| Por que Prompt Engineering virou skill (não profissão) | ✅ [ilusao-da-instrucao-perfeita.md](../concepts/ilusao-da-instrucao-perfeita.md) |
| Os 5 componentes vitais (instruções/retrieval/memória/ferramentas/schema) | ✅ [cinco-componentes-da-engenharia-de-contexto.md](../concepts/cinco-componentes-da-engenharia-de-contexto.md) |
| Context Rot (quantificado, ~39%) + decisão de tamanho de contexto | ✅ [context-rot.md](../concepts/context-rot.md) |
| Lost in the Middle / Needle in a Haystack | ✅ já coberto em `llm-internals` (aula A6 de outro módulo) -- só cross-referenciado aqui |
| Estruturas e tags de instrução (XML canônico) | ✅ [estrutura-xml-e-anti-patterns-de-instrucao.md](../concepts/estrutura-xml-e-anti-patterns-de-instrucao.md) (aula A1) |
| Anti-patterns: all caps, CoT manual em reasoning models | ✅ [estrutura-xml-e-anti-patterns-de-instrucao.md](../concepts/estrutura-xml-e-anti-patterns-de-instrucao.md) (aula A1) |
| Output forçado / schema como contrato | ✅ [output-forcado-como-contrato.md](../concepts/output-forcado-como-contrato.md) (aula A1) |

## A1: "O Que Sobrou do Prompt" -- Fecha o Gap da Próxima Aula

A A0 havia adiado "estruturas e tags de instrução" para a "próxima aula" -- a A1 entrega
exatamente isso: as 3 tags canônicas (contexto/instrução/output), suporte por provedor
(Anthropic canônico, Gemini/Vertex AI documentado, OpenAI/Moonshot tolerado), e dois
anti-patterns que pareciam ajudar e hoje prejudicam (all caps, "think step by step" em
reasoning models). Também aprofunda o componente 5 (Schema de Saída) com a regra "force JSON,
não peça JSON" para pipelines encadeados/subagentes. A A1 **reforça** a importância de
Progressive Disclosure (diz que XML "funciona muito bem" com ela) mas **não detalha a mecânica**
-- o gap permanece aberto.

## A2: "O Playground da Instrução Estruturada" -- A A1 na Prática

Processada **depois** da A3 (fora de ordem). Demonstra ao vivo a estrutura da A1 e mede o ganho:

| Tema | Arquivo |
|---|---|
| Controles do playground: modelo, max tokens, Thinking (Budget/Adaptive), Effort (High > Max), System vs User, ler Thinking como log, meta prompting | ✅ [playground-e-controles-de-raciocinio.md](../concepts/playground-e-controles-de-raciocinio.md) |
| Extração com Contexto/Instrução/Output, regra `null`, ruído conversacional, A/B 328 → ~101 tokens | ✅ [extracao-estruturada-com-teste-ab.md](extracao-estruturada-com-teste-ab.md) |

Não abre gaps novos do módulo -- as perguntas em aberto dela (Evaluate, Budget Tokens, fonte
dos 10-15% de High vs Max) são de ferramenta, não de arquitetura.

## A3: "A Metáfora Definitiva: O LLM como OS" -- Fecha 2 Gaps

Resolve **LLMS OS** e **Progressive Disclosure (mecânica)**:

| Tema | Arquivo |
|---|---|
| LLM como OS (CPU/RAM/disco/IO/rede), prompt engineer → OS engineer, oráculo e chatbot stateless rejeitados | ✅ [llm-como-sistema-operacional.md](../concepts/llm-como-sistema-operacional.md) |
| Progressive Disclosure -- regra + mecânica de 5 passos | ✅ [progressive-disclosure-de-contexto.md](../concepts/progressive-disclosure-de-contexto.md) |
| Run vs RAG, triângulo de decisão, arquitetura híbrida, gravar ≠ armazenar ≠ recuperar | ✅ [run-vs-rag-arquitetura-hibrida.md](../concepts/run-vs-rag-arquitetura-hibrida.md) |
| Os 6 blocos (input, estruturação, compressão, sequenciamento, ferramentas, memória) | ✅ [seis-blocos-de-context-engineering.md](seis-blocos-de-context-engineering.md) |

Anuncia para a **próxima aula**: `Agents.md` -- como os agentes gerenciam a RAM na prática.

## A4: "AGENTS.md e o Fim do Caos" -- Fecha 2 Gaps

Resolve **Agents.md** (anunciado pela A3) e **padronizações entre ferramentas** (aberto desde a A0):

| Tema | Arquivo |
|---|---|
| Fragmentação (.cursorrules, CLAUDE.md, copilot-instructions...), padrão Linux Foundation, fonte única, symlink/sync/@import para Claude Code | ✅ [agents-md-fonte-unica-de-contexto.md](../concepts/agents-md-fonte-unica-de-contexto.md) |
| 5 blocos, 100-200 linhas, lint/format fora, sub-agente mantenedor | ✅ [anatomia-agents-md.md](anatomia-agents-md.md) |

## A5: "Hackeando o Cérebro do Agente" -- Demo Prática, Estende a A4

Aula curta e prática (Cursor + Claude). Não gerou arquivo novo -- estendeu
[agents-md-fonte-unica-de-contexto.md](../concepts/agents-md-fonte-unica-de-contexto.md) com
**camadas por escopo** (rules da ferramenta / pessoal / time / universal), a **ordem da sessão**
(contexto fixo → Progressive Disclosure) e o Cursor Directory.

## Gaps Explícitos (aulas futuras deste módulo)

Estes temas continuam adiados para **aulas futuras deste módulo** -- não inventar:

| Tema | Mencionado como |
|---|---|
| Técnicas de compressão/sumarização de turno; calibração de Top K | nomeadas na A3, sem cookbook |
| Telemetria desde o dia 1 -- *como* instrumentar | "condição crítica" (A3); mecanismo de ferramenta já em KB `langfuse` |
| Sub-agente mantenedor e sync CLAUDE.md ↔ Agents.md -- configuração técnica | recomendados na A4, sem passo a passo |
| Precedência entre camadas (pessoal × time × universal) e mecanismo do "link" | mostrados na A5 sem detalhe |
| Prompt Injection (direta e indireta) | "técnicas e como resolver, será abordado no módulo" |
| Tipos de memória em detalhe | "será abordado em outros módulos" -- nota: os 4 tipos já têm definição em `llm-internals` ([limitacoes-fundamentais-e-memoria.md](../../llm-internals/concepts/limitacoes-fundamentais-e-memoria.md)); o que falta aqui é a implementação/engenharia, não a definição |

Quando essas aulas forem processadas, resolver o gap no arquivo relevante e atualizar esta
tabela -- mesmo protocolo usado em `llm-internals`.

## Related

- KB `llm-internals`: [Estrutura do Módulo GNI Fundamentals](../../llm-internals/patterns/estrutura-modulo-gni-fundamentals.md) --
  o módulo anterior, que revelou a existência deste
- KB `mindset`: [Context Engineering (introdução)](../../mindset/concepts/context-engineering.md) --
  onde o conceito foi introduzido antes deste domínio existir
