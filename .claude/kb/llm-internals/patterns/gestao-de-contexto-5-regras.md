# Gestão de Contexto: as 5 Regras Práticas

> **Purpose**: Checklist operacional para decidir como gerenciar a janela de contexto de um LLM
> em produção -- o que cobrar, onde posicionar informação, quando usar RAG, e como reduzir
> custo/latência.
> **MCP Validated**: N/A -- aula de curso, não documentação de uma tecnologia externa.

## When to Use

- Ao desenhar qualquer aplicação de produção com LLM que lida com prompts longos, histórico de
  conversa, ou documentos
- Ao revisar por que uma aplicação está cara, lenta, ou ignorando informação que claramente
  estava no contexto enviado
- Antes de decidir entre "colar tudo no prompt" e investir em RAG

## Implementation

As 5 regras, na ordem em que a aula as apresenta:

```markdown
1. TOKEN BUDGET -- sempre pense no custo de input E output por chamada, não só um dos dois.
   Ver tokenomics-calculo-de-custo.md para a fórmula de projeção de custo em escala.

2. POSIÇÃO -- coloque informação crítica no início ou no final do prompt. Nunca enterre um
   fato-chave no meio de um documento/argumento longo (ver Lost in the Middle em
   janela-de-contexto-e-rag-tokens.md -- a região central perde até 40% de acurácia, em
   QUALQUER LLM).

3. LONG CONTEXT vs RAG -- para prototipagem e casos simples, colar documentos no contexto
   (Context Stuffing) é aceitável: zero infraestrutura. **Para produção, prefira RAG** --
   escala, atualização incremental e custo/latência menores (ver RAG vs Context Stuffing em
   embeddings-similaridade-e-rag.md).

4. STREAMING -- decida se a aplicação recebe o output em pedaços (tokens conforme são gerados)
   ou espera a resposta completa. Streaming melhora a percepção de velocidade em aplicações
   interativas; não há regra única, depende do caso de uso.

5. CACHING -- se partes do contexto se repetem entre chamadas (system prompt longo, documentos
   fixos), use caching de contexto (disponível via SDK na OpenAI, Anthropic e Gemini) para
   reduzir custo e latência nas chamadas subsequentes.
```

## Diagnóstico Rápido

| Sintoma | Regra que provavelmente foi violada |
|---|---|
| Fatura do provedor surpreendentemente alta | 1 (Token Budget) -- medir input + output, não só um |
| Modelo ignora informação que estava no prompt | 2 (Posição) -- provavelmente está no meio de um contexto longo |
| Sistema não escala, fica lento/caro com volume | 3 (Long Context vs RAG) -- Context Stuffing não escala linearmente |
| Aplicação parece "travada" esperando resposta | 4 (Streaming) -- considerar stream em vez de esperar o output completo |
| Custo alto com system prompt longo repetido | 5 (Caching) -- parte fixa do contexto pode ser cacheada |

## Por que Importa

> "Uma vez que você entenda [self-attention e contexto], construir, planejar e processar com o
> LLM fica mais suave e sutil, porque você entende os fundamentos" -- em vez de tratar o
> comportamento do modelo como imprevisível.

Essas 5 regras traduzem o entendimento de
[self-attention](../concepts/self-attention-e-multi-head.md) e
[context window](../concepts/janela-de-contexto-e-rag-tokens.md) em decisões concretas de
engenharia -- sem precisar "fazer mastering de prompt", só entender a ordem e o que é importante.

## Common Mistakes

### Wrong

Achar que colar documentos no chat (Context Stuffing) é RAG; assumir que contexto muito longo
garante recuperação precisa; medir custo só pelo input; ignorar que informação no meio de um
prompt longo tem risco real de ser perdida.

### Correct

Tratar Context Stuffing como ferramenta de prototipagem (zero infra, não escala) e RAG como a
escolha de produção; posicionar fatos críticos nas extremidades do prompt; somar input + output
no orçamento; usar caching quando parte do contexto é fixa e se repete.

## See Also

- [Self-Attention e Multi-Head Attention](../concepts/self-attention-e-multi-head.md) -- o
  mecanismo que estas regras ajudam a explorar bem
- [Janela de Contexto, RAG e Custo de Tokens](../concepts/janela-de-contexto-e-rag-tokens.md) --
  Lost in the Middle, Needle in a Haystack e o custo do pipeline RAG em detalhe
- [Embeddings, Similaridade e RAG](../concepts/embeddings-similaridade-e-rag.md) -- RAG vs
  Context Stuffing, o fluxo completo via embeddings
- [Cálculo de Custo de Tokenomics na Prática](tokenomics-calculo-de-custo.md) -- a fórmula de
  custo que sustenta a regra 1 (Token Budget)
