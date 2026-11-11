# Os 6 Blocos de Context Engineering

> **Purpose**: O processo de montar o que entra na RAM do LLM -- input, estruturação,
> compressão, sequenciamento, ferramentas, memória -- unido por Progressive Disclosure.
> **Confidence**: 0.90 -- aula A3 "A Metáfora Definitiva: O LLM como OS".
> **MCP Validated**: N/A -- ver nota em `../index.md`.

## When to Use

- Ao desenhar (ou revisar) o contexto de um agente/aplicação de LLM -- como checklist de processo
- Ao diagnosticar resposta ruim: em qual dos 6 blocos o contexto quebrou?

## 5 Componentes vs 6 Blocos

Não são frameworks concorrentes. Os [5 componentes](../concepts/cinco-componentes-da-engenharia-de-contexto.md)
(A0) respondem **o que existe** em volta do LLM; os 6 blocos (A3) respondem **como o contexto é
montado e circula** a cada turno. Ferramentas e memória aparecem nos dois; retrieval vira
compressão + sequenciamento; instruções viram input + estruturação; schema de saída entra em
estruturação.

## O Processo

| # | Bloco | Ação | Resultado esperado |
|---|---|---|---|
| 1 | **Input** | Escolher exemplos, instruções e referências que entram | Só o relevante para o turno -- "90% do seu trabalho tá aqui" |
| 2 | **Estruturação** | XML, JSON Schema / output estruturado, Markdown com passos | Menos tokens, menos *thinking*, resposta mais rápida que texto solto |
| 3 | **Compressão** | Do disco para a RAM em small chunks + resumos, nunca o documento inteiro | Menos ruído, custo menor, recall melhor |
| 4 | **Sequenciamento** | Ordenar: crítico no início ou no fim; nada essencial no meio | Anti Lost in the Middle; o último item tem mais peso (recency bias) |
| 5 | **Ferramentas** | IO via MCP -- o LLM não acessa o disco direto, chama uma tool | Dado atualizado e ação no mundo externo |
| 6 | **Memória** | Decidir gravar / armazenar / recuperar; curto vs longo prazo | Continuidade entre sessões sem stuffing |

**Cola de tudo:** [Progressive Disclosure](../concepts/progressive-disclosure-de-contexto.md) --
"não pré-carregue tudo na RAM; traga só o necessário no momento necessário."

> "Ordem importa, tanto quanto conteúdo."

## Exemplo: "verifica as vendas da última semana"

```text
1. Input        → LLM interpreta "última semana", "minhas vendas", contexto do usuário
5. Ferramentas  → aciona tool via MCP (ex: execute_sql no Ledger)
3. Compressão   → tool devolve agregado, não as linhas brutas
4. Sequência    → resultado entra no fim do contexto, perto da pergunta
   → LLM responde
6. Memória      → fim do turno: resumo gravado para recuperação futura
```

No ShopAgent é exatamente o fluxo do AnalystAgent (`supabase_execute_sql` → The Ledger) --
bom candidato para validar o checklist na prática (passo 4 do `LEARNING_CHARTER.md`).

## Condições do Sistema (fora dos 6 blocos, mas obrigatórias)

| Condição | Por quê |
|---|---|
| **Dados modelados para agentes** | "Dados e dados e dados" -- sem dado estruturado para consumo por agente, front/back/transporte não entregam valor |
| **Telemetria desde o dia 1** | Sem sinais de chamada, tool, recall, latência e custo não se detecta ruído nem Lost in the Middle -- *como* instrumentar: KB `langfuse` |

## Anti-Patterns

| Don't | Do |
|-------|-----|
| Texto solto e corrido como input | Estruturar (bloco 2) |
| Trazer documento inteiro "porque cabe" | Small chunks + resumo (bloco 3) |
| Fato crítico enterrado no meio | Início ou fim (bloco 4) |
| Tratar memória como um problema só | Separar gravar / armazenar / recuperar (bloco 6) |
| Deixar observabilidade para depois | Telemetria no dia 1 |

## Related

- [LLM como Sistema Operacional](../concepts/llm-como-sistema-operacional.md)
- [Run vs RAG e Arquitetura Híbrida](../concepts/run-vs-rag-arquitetura-hibrida.md)
- [Estrutura XML e Anti-Patterns de Instrução](../concepts/estrutura-xml-e-anti-patterns-de-instrucao.md) -- bloco 2 em detalhe
- KB `langfuse`: [Traces & Spans](../../langfuse/concepts/traces-spans.md) -- telemetria
