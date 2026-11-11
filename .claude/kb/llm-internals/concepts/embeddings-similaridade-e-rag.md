# Embeddings, Similaridade e RAG

> **Purpose**: Como a matemática de [Embeddings](embeddings-fundamentos.md) sustenta um RAG de
> verdade -- o fluxo completo via similaridade de cosseno, a diferença entre RAG e Context
> Stuffing, e o trade-off de dimensionalidade que é a primeira decisão técnica de qualquer
> projeto de RAG.
> **Confidence**: 0.90 -- aula A4 "O Universo Invisível: Embeddings".
> **MCP Validated**: N/A -- ver nota em `../index.md`.

## RAG Não é Context Stuffing

> "Se você jogar um bocado de documento pro LLM e pedir pra ele pesquisar, isso não é RAG."

| | Context Stuffing / In-Context Learning | RAG (Retrieval Augmented Generation) |
|---|---|---|
| Mecanismo | Despeja documentos inteiros no prompt | Indexa embeddings, recupera só o relevante por similaridade |
| Escala | Não escala -- limitado pela janela de contexto | Escala -- banco vetorial cresce independente da janela |
| Quando serve | Poucos documentos, cabem no contexto | Bases grandes, dinâmicas, enterprise |

Confundir os dois é o erro mais comum ao descrever um sistema como "RAG": sem banco de dados
vetorial, sem embeddings gerados e sem busca por similaridade, não é RAG -- é só contexto
empilhado no prompt (ver custo disso em
[Janela de Contexto, RAG e Custo de Tokens](janela-de-contexto-e-rag-tokens.md)).

## O Fluxo Completo (via Embeddings)

```markdown
1. CHUNKING -- texto é quebrado em chunks
2. EMBEDDING -- cada chunk é convertido em vetor denso (ex: 1536 floats) pelo modelo escolhido
3. ARMAZENAMENTO -- vetores vão para um banco de dados vetorial (ex: Qdrant)
4. QUERY -- a pergunta do usuário é embedada pelo MESMO modelo/dimensionalidade usados na indexação
5. SIMILARIDADE DE COSSENO -- o vetor da query é comparado a todos os vetores indexados
6. THRESHOLD -- chunks com score acima do limiar (ex: 0.85) são retornados ao LLM
```

**Regra de ouro**: a dimensionalidade e o modelo de embedding usados para indexar têm que ser os
mesmos usados para consultar. Trocar de modelo sem reindexar tudo perde significado -- os vetores
deixam de viver no mesmo espaço semântico.

## Similaridade de Cosseno e Thresholds

Mede o cosseno do ângulo entre dois vetores -- não a distância absoluta. Retorna um score entre
0 e 1 que ordena os chunks por relevância semântica à query.

| Score | Interpretação | Risco |
|---|---|---|
| 0,00 -- 0,30 | Sem relação | Descartar |
| 0,30 -- 0,60 | Fracamente relacionado | Pode causar alucinação se incluído no prompt |
| 0,60 -- 0,85 | Potencialmente relacionado | Avaliar caso a caso |
| 0,85+ | Quase idêntico | Threshold típico de corte em RAG |

## Dimensionalidade: a Primeira Decisão Técnica de um RAG

| Dimensões | Precisão | Custo relativo | Velocidade | Quando usar |
|---|---|---|---|---|
| 256 | ~65% | 20% | Muito rápida | Edge, latência crítica |
| 1536 | ~85% | 50% | Razoável | **Sweet spot** -- default (ex: OpenAI `text-embedding-3-small`) |
| 3072 | máxima | 6x o custo do 256/small | Mais lenta | Hiper qualidade; considerar re-ranking |

> "Quer escolher 3072 porque é melhor? Triplica seu custo de embedding e de busca. 1536 é o
> sweet spot empírico e perfeito."

Recomendação do instrutor: começar em 1536, medir se há problema real de recuperação, e só então
considerar 3072 -- sabendo que custa 6x mais, não escolher por padrão.

## Common Mistakes

### Wrong

Chamar de "RAG" um fluxo que só injeta documentos no prompt sem indexação; misturar
dimensionalidade/modelo de embedding entre indexação e query; escolher 3072 "porque é melhor"
sem medir se 1536 já resolve; usar threshold baixo (0,30-0,60) e aceitar chunks fracamente
relacionados no contexto.

### Correct

Indexar com chunking + embedding + banco vetorial; consultar com o mesmo modelo/dimensionalidade
da indexação; calibrar threshold por domínio (começar perto de 0,85); começar com 1536 dimensões
e só escalar para 3072 com medição que justifique o custo 6x maior.

## Related

- [Embeddings: Fundamentos](embeddings-fundamentos.md) -- a matemática por trás da similaridade
  usada aqui
- [Janela de Contexto, RAG e Custo de Tokens](janela-de-contexto-e-rag-tokens.md) -- o ângulo de
  custo de tokens do mesmo pipeline RAG (chunking/recall/re-ranking)
- KB `genai`: [RAG Architecture](../../genai/concepts/rag-architecture.md) -- implementação de
  produção (chunking strategies, hybrid search, reranking)
- KB `qdrant`: [Collections and Points](../../qdrant/concepts/collections-and-points.md) --
  distance metrics (Cosine, Euclidean, Dot Product) e configuração de vetor na prática
