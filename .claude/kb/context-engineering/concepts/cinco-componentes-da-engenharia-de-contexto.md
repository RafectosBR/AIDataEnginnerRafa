# Os 5 Componentes da Engenharia de Contexto

> **Purpose**: A definição operacional de Context Engineering -- não "escrever um prompt melhor",
> mas montar o "bubble wrap" de cinco componentes em volta do LLM cru. Este é o framework que
> organiza todo o resto do módulo.
> **Confidence**: 0.90 -- aula A0 "A Ilusão da Instrução Perfeita". Componentes 1 (Instruções) e 5
> (Schema de Saída) já aprofundados pela aula A1; 2, 3 e 4 continuam no nível de cross-reference
> (gap explícito, ver `../index.md`).
> **MCP Validated**: N/A -- ver nota em `../index.md`.

## A Definição: "Bubble Wrap" em Torno do LLM Cru

> "A LLM crua não tem rounding, não é embalada com várias outras coisas... literalmente para que
> você faça um bubble wrap. E esse é o contexto."

Engenharia de Contexto é a disciplina que **encapsula** o LLM: em vez de buscar a frase mágica
(ver [A Ilusão da Instrução Perfeita](ilusao-da-instrucao-perfeita.md)), o profissional desenha
cinco camadas protetoras e estruturantes em volta do modelo.

## Os 5 Componentes

| # | Componente | Pergunta que resolve | Onde já existe conteúdo neste projeto |
|---|---|---|---|
| 1 | **Instruções** | O modelo entende exatamente o que fazer? | [Estrutura XML e Anti-Patterns de Instrução](estrutura-xml-e-anti-patterns-de-instrucao.md) (aula A1) + KB `prompt-engineering` (system prompts, few-shot, CoT) |
| 2 | **Retrieval** | A informação certa chega na hora certa? | KB `llm-internals`: [Embeddings, Similaridade e RAG](../../llm-internals/concepts/embeddings-similaridade-e-rag.md) |
| 3 | **Memória** | O que o modelo lembra -- entre sessões ou só nesta? | KB `llm-internals`: [Limitações Fundamentais e os 4 Tipos de Memória](../../llm-internals/concepts/limitacoes-fundamentais-e-memoria.md) |
| 4 | **Ferramentas** | O modelo pode agir no mundo externo, com que permissão? | KB `genai`: [Tool Calling](../../genai/concepts/tool-calling.md) |
| 5 | **Schema de Saída** | A saída é estruturada e validável? | [Output Forçado como Contrato](output-forcado-como-contrato.md) (aula A1) + KB `prompt-engineering`: [Output Formatting](../../prompt-engineering/concepts/output-formatting.md) |

**O que este domínio adiciona que não existia antes**: a moldura que diz que esses 5 pedaços
são **um sistema único** (o "bubble wrap"), não técnicas soltas. Os mecanismos de cada peça já
estavam documentados em outros domínios -- aqui eles ganham nome de conjunto e critério de
quando usar cada um.

## LLMS OS: o Modelo Mental do Conjunto

Gap resolvido na aula A3 -- ver [LLM como Sistema Operacional](llm-como-sistema-operacional.md):
o modelo é a CPU, a context window é a RAM, dados/vector DB são o disco, ferramentas/MCP são o
IO, outbound calls são a rede. O *processo* de montar o contexto a cada turno está em
[Os 6 Blocos](../patterns/seis-blocos-de-context-engineering.md), que também explica como os
5 componentes se mapeiam nos 6 blocos.

## Common Mistakes

### Wrong

Implementar só retrieval (RAG) e achar que "fez engenharia de contexto" -- ou implementar só
instruções bem escritas e tools, sem schema de saída validável, deixando a integração downstream
frágil.

### Correct

Tratar os 5 componentes como um checklist de sistema: para qualquer aplicação não-trivial,
perguntar explicitamente qual é a estratégia de cada um dos 5, mesmo que a resposta para algum
seja "não precisa nesta versão".

## Related

- [A Ilusão da Instrução Perfeita](ilusao-da-instrucao-perfeita.md) -- o que esse framework
  substitui
- [Context Rot](context-rot.md) -- o que acontece quando o componente Retrieval/Memória falha e
  tudo vai parar dentro do prompt
- KB `llm-internals`: [Limitações Fundamentais e os 4 Tipos de Memória](../../llm-internals/concepts/limitacoes-fundamentais-e-memoria.md) --
  mesma lógica de "LLM puro vs. sistema construído em volta", vista do ângulo de limitações em
  vez do ângulo de componentes de engenharia
