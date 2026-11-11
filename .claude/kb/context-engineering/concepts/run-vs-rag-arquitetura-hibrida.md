# Run vs RAG e Arquitetura Híbrida

> **Purpose**: O trade-off central RAM vs disco -- o que fica na context window e o que fica
> persistido para recuperação -- e por que a resposta de 2026 é híbrida.
> **Confidence**: 0.90 -- aula A3 "A Metáfora Definitiva: O LLM como OS".
> **MCP Validated**: N/A -- ver nota em `../index.md`.

## A Regra de Bolso

> "Run é a sua janela de contexto e o RAG é o seu disco."

(*Run* = a context window "viva" da execução; leia como "RAM".)

| Dimensão | Run (context window / RAM) | RAG (disco) |
|---|---|---|
| Latência | Milissegundos | ~1 a 3 s por chamada |
| Custo | Maior -- cobrado por token de input/output a cada chamada | Armazenamento muito mais barato |
| Capacidade | 128k a ~2M tokens | Praticamente ilimitada |
| Persistência | Volátil -- some na próxima chamada | Eterna |

## O Triângulo de Decisão

Três polos -- **tudo na RAM**, **persistência total (tudo via RAG)**, **equilíbrio** -- e
nenhum é certo em absoluto:

> "Não existe certo e errado. Existe o caso justo que você quer atender e os prós e contras de
> cada um deles."

| Prioridade do caso | Tendência |
|---|---|
| Velocidade / UX interativa | Mais contexto vivo, com técnicas anti-ruído |
| Persistência / volume histórico | Mais RAG, busca sob demanda |
| Batch / offline (2-3 s aceitáveis) | Pode pender bastante para RAG |
| Volume pequeno que precisa estar todo disponível junto | Carregar mais na janela -- controlando ruído |
| **Maioria dos casos** | **Híbrido** |

## Arquitetura Híbrida (a que "vence em 2026")

> "A arquitetura que vence em 2026 é híbrida. Context window para o turno, mais RAG pra
> histórico."

```text
1. Manter contexto vivo e relevante durante a sessão (turno atual)
2. Precisou de histórico/informação profunda → buscar via RAG (Top K → re-ranking)
3. Comprimir/sumarizar o que veio e o próprio turno
4. Armazenar os resumos para recuperação futura (memória de longo prazo)
```

A política de **quando** cada pedaço sobe do disco para a RAM é o
[Progressive Disclosure](progressive-disclosure-de-contexto.md).

## O Disco Não É Só Vector DB

Para recuperar texto, vector database é a escolha preferencial -- mas o disco é um *state
store / persistence store* que pode combinar vector, ledger, "brain" e outros stores com
características diferentes. Escolher o store por tipo de dado, retrieval e latência.

No ShopAgent isso já existe: **The Ledger** (Postgres, dado exato) + **The Memory** (Qdrant,
significado) são dois stores do mesmo "disco" -- ver `CLAUDE.md` da raiz.

## Memória: Gravar ≠ Armazenar ≠ Recuperar

Três problemas diferentes. Confundi-los é armadilha comum: o sistema grava, mas não recupera
bem; ou recupera ruído; ou perde continuidade entre sessões.

| Etapa | Decisão |
|---|---|
| Gravar | O quê: interação, resumo, estado ou dado |
| Armazenar | Onde: vector / ledger / outro store |
| Recuperar | Como: Top K, re-ranking, tamanho de chunk |
| Escopo | Curto prazo (só a sessão) ou longo prazo (entre sessões) |

## Common Mistakes

### Wrong

"Tenho 2M de tokens, então busco, faço top K, re-ranking e dou *stuff* de tudo em memória."
Estar na janela não garante recuperação eficiente -- recency bias e Lost in the Middle seguem
valendo, e o custo escala linearmente com os tokens.

### Correct

Decidir o polo pelo caso (latência aceitável, volume, persistência, UX) e, na dúvida, híbrido:
janela para o turno, disco para o resto, small chunks para recall.

## Related

- [LLM como Sistema Operacional](llm-como-sistema-operacional.md) -- de onde vem RAM vs disco
- [Progressive Disclosure de Contexto](progressive-disclosure-de-contexto.md) -- o *quando*
- [Context Rot](context-rot.md) -- o custo de errar para o lado da RAM
- KB `llm-internals`: [Janela de Contexto, RAG e Custo de Tokens](../../llm-internals/concepts/janela-de-contexto-e-rag-tokens.md) --
  mecânica de chunking/recall/re-ranking, Lost in the Middle, chunking agressivo vs long dock
- KB `llm-internals`: [Limitações Fundamentais e os 4 Tipos de Memória](../../llm-internals/concepts/limitacoes-fundamentais-e-memoria.md)
- KB `genai`: [RAG Architecture](../../genai/concepts/rag-architecture.md) -- implementação
