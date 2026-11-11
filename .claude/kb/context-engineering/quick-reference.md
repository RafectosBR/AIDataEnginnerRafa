# Context Engineering Quick Reference

> Fast lookup tables. For full explanations, see linked files.
> **MCP Validated:** N/A -- conteúdo do curso, não de uma tecnologia externa.

## Os 5 Componentes

| # | Componente | Pergunta |
|---|---|---|
| 1 | Instruções | O modelo entende o que fazer? |
| 2 | Retrieval | A informação certa chega na hora certa? |
| 3 | Memória | O que persiste -- entre sessões ou só nesta? |
| 4 | Ferramentas | O modelo age externamente, com que permissão? |
| 5 | Schema de Saída | A saída é estruturada e validável? |

## Context Rot vs. Lost in the Middle

| | Context Rot | Lost in the Middle |
|---|---|---|
| Mede | Degradação acumulada com o volume da sessão | Degradação por posição numa janela |
| Número de referência | ~39% de queda em 100 tokens | ~40% menos recall no meio |
| Mitigação | Progressive Disclosure, retrieval seletivo | Posicionar fatos críticos no início/fim |

## Decision Matrix

| Use Case | Choose |
|----------|--------|
| Qualidade cai e a reescrita do prompt não resolve | Checar os 5 componentes -- provavelmente falta retrieval, memória ou schema, não a frase |
| Degradação cresce conforme a sessão acumula conteúdo | Context Rot -- aplicar Progressive Disclosure / reduzir stuffing |
| Informação some especificamente quando está no meio do prompt | Lost in the Middle -- reposicionar, não só reduzir volume |
| Alguém ainda trata "escrever um bom prompt" como a solução completa | Reposicionar: instrução é 1 dos 5 componentes, não o sistema todo |
| Decidir entre contexto gigante (1M-2M) ou pequeno (256 tokens) | Avaliar a qualidade do needle in a haystack primeiro -- se for ruim, contexto pequeno e bem gerido ganha |
| Modelo é um reasoning model com thinking mode nativo | Remover "think step by step" do prompt -- CoT externo adiciona ruído |
| Output alimenta outro sistema/subagente (upstream/downstream) | Forçar schema (contrato de tipos) -- nunca "pedir" JSON livre |

## Playground (A2)

| Controle | Padrão recomendado |
|---|---|
| Effort | High (Max ≈ +10-15% por bem mais tokens) |
| Thinking | Adaptive em modelos recentes |
| System / User | Tom e contexto / pedido real |
| Campo ausente na extração | `null`, nunca inventar |

## LLM como OS (A3)

| Peça | No sistema do LLM |
|---|---|
| CPU | O modelo |
| RAM | Context window -- volátil, cara, 128k-2M |
| Disco | Vector DB, ledger, outros stores -- persistente, barato |
| IO / Rede | Tools/MCP / outbound calls |

## Run (RAM) vs RAG (Disco)

| | Run | RAG |
|---|---|---|
| Latência | ms | ~1-3 s |
| Custo | Alto (por token) | Baixo (storage) |
| Persistência | Volátil | Eterna |

Default 2026: **híbrido** -- janela para o turno, RAG para histórico. 6 blocos: input ·
estruturação · compressão · sequenciamento · ferramentas · memória (cola: Progressive Disclosure).

## Agents.md (A4)

| Bloco | Exemplo |
|---|---|
| Build & Run | install / dev / test / build |
| Estrutura | app/ server/ db/ infra/ |
| Convenções | arquitetura, portas, decisões |
| Security Boundaries | nunca ler .env, infra/secrets read-only |
| Git & Testing | branch, commit, hooks |

100-200 linhas · Markdown puro · lint/format → hooks, não contexto · sub-agente mantém.

## XML Tags Canônicas

| Tag | Conteúdo | Suporte |
|---|---|---|
| `<contexto>` | Background, dados, exemplos, restrições | Anthropic: canônico · Gemini: documentado (Vertex AI) · OpenAI/Moonshot: tolerado |
| `<instrucao>` | O pedido em si | — |
| `<output>` | Forma exata da entrega | — |

## Common Pitfalls

| Don't | Do |
|-------|-----|
| Buscar a "frase mágica" quando a qualidade cai | Verificar os 5 componentes -- a causa raiz raramente é a frase |
| Tratar Context Rot e Lost in the Middle como o mesmo problema | Medir qual dos dois está ocorrendo -- mitigações são diferentes |
| Implementar só Retrieval e achar que "fez Context Engineering" | Passar pelos 5 componentes -- cada app decide o que precisa, mas a decisão deve ser explícita |
| Usar all caps / linguagem ameaçadora para dar ênfase | Usar linguagem declarativa com motivação -- caps dispara refusal, não obediência |
| Injetar "pense passo a passo" em reasoning models de 2026 | Confiar no thinking mode nativo -- CoT manual aqui é ruído, não ajuda |
| Pedir JSON de forma livre em pipeline encadeado | Forçar schema com tipos obrigatórios -- ver [Output Forçado como Contrato](concepts/output-forcado-como-contrato.md) |
| Stuffing total porque a janela tem 2M tokens | Progressive Disclosure + small chunks -- estar na janela não garante recall |
| Deixar telemetria para depois | Instrumentar desde o dia 1 |

## Related Documentation

Navegação completa: [`index.md`](index.md).
