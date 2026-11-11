# LLM Internals -- Quick Reference: Números e Parâmetros

> Tabelas numéricas de custo, dimensionalidade, janelas de contexto e parâmetros de geração.
> Para o core (8 estágios, decision matrix, pitfalls), ver [quick-reference.md](quick-reference.md).
> **MCP Validated:** N/A -- conteúdo do curso, não de uma tecnologia externa.

## Custo de Tokens por Idioma (baseline = inglês)

| Idioma | Multiplicador |
|--------|----------------|
| Inglês | 1x |
| Espanhol | 1,2x |
| Português | 1,5x a 2x |
| Hindi | 3x a 5x |
| Tailandês | 5x a 10x |

## Fórmula de Custo em Escala

```
volume_diario x tokens_por_item x (preco_por_milhao / 1_000_000) = custo_diario
custo_diario x 30 = custo_mensal
custo_mensal x 5,5 = custo_anual (aproximação; repetir p/ output e somar)
```

**Densidade de formato**: JSON/SQL = ~0,3 token/char (denso, mas o determinismo compensa).

## Dimensionalidade de Embedding (trade-off)

| Dimensões | Precisão | Custo | Quando usar |
|---|---|---|---|
| 256 | ~65% | 20% | Edge, latência crítica |
| 1536 | ~85% | 50% | Sweet spot -- default |
| 3072 | máxima | 6x | Hiper qualidade, considerar re-ranking |

## Threshold de Similaridade de Cosseno

| Score | Interpretação |
|---|---|
| 0,00 -- 0,30 | Sem relação -- descartar |
| 0,30 -- 0,60 | Fraco -- risco de alucinação se usado |
| 0,60 -- 0,85 | Potencialmente relacionado |
| 0,85+ | Quase idêntico -- threshold típico de corte |

**Janelas de contexto**: 4K tokens ≈ 3 páginas (baseline antigo) ... 128K-200K ≈ 96-150 páginas
(GPT-4/Claude 3.5) ... 2M tokens ≈ 1500 páginas / enciclopédia / codebase inteiro (Gemini 2.0).

## Gestão de Contexto: as 5 Regras

| # | Regra |
|---|---|
| 1 | Token Budget -- conte input + output, não só um |
| 2 | Posição -- fatos críticos no início/fim, nunca no meio (Lost in the Middle) |
| 3 | RAG vs Long Context -- produção = RAG; Context Stuffing = prototipagem |
| 4 | Streaming -- decidir output em pedaços vs completo |
| 5 | Caching -- cachear partes fixas do contexto repetidas entre chamadas |

## Temperatura e Top-P por Caso de Uso

⚠️ A7 e A8 divergem nos valores -- ambos registrados. Regra da própria A8: **calibrar por
modelo**. Detalhe e critério de desempate em
[parametros-de-geracao-cheat-sheet.md](patterns/parametros-de-geracao-cheat-sheet.md).

| Caso de uso | Temp (A7) | Temp (A8) | Top-P (A7) | Top-P (A8) |
|---|---|---|---|---|
| Extração de SQL / código | 0,5 | 0 -- 0,7 | 0,9 | 1 |
| Classificação / rotulagem | 0,0 -- 0,5 | > 0,7 | 0,9 | 1 |
| Uso geral / chat | 0,7 | 0,7 | 0,9 | -- |
| Copy criativa | 1,3 -- 1,4 | 0,7 -- 1 | 0,9 -- 1,0 | 0,9 |
| Output estruturado (pipeline) | -- | 0 + JSON Mode | -- | -- |

**Sempre configurar Max Tokens** em soluções customizadas (controla custo, evita saída infinita).
**Top-K**: só quando precisar de número fixo de candidatos.

## Gotchas de Configuração

| Gotcha | Consequência |
|---|---|
| `reasoning_effort: high` + JSON Mode | Observado na A8: muito mais thinking time e o modelo **não entregou o JSON** -- testar antes de produção |
| Reaproveitar configs entre vendors | Claude é ~30% mais conservador que ChatGPT na mesma temperatura -- recalibrar modelo por modelo |
| "Top-P = 1 é determinístico" | Impreciso: Top-P 1 = sem truncamento (todos os tokens elegíveis). A previsibilidade vem da temperatura baixa |

**Penalties**: Frequency Penalty = "pare de repetir a mesma palavra"; Presence Penalty = "mude
de assunto".

**Modo de saída**: Streaming (chat em tempo real) · Batch/`stream=false` (ETL, pipelines
assíncronos) · JSON Mode (pipelines de dados e agentes encadeados -- sempre parseável) ·
Freeform (chat normal).

**Maturidade de projeto LLM (5 níveis)**: 1 Básico (prompt sem memória) → 2 Prompt Engineering
(few-shots, system prompts) → 3 RAG (grounding, retrieval) → 4 Agentes (tools, autonomia) → 5
Sistemas Autônomos (multiagentes, fronteira 2026).

**Tipo de modelo**: API fechada (qualidade líder, lock-in, sem fine-tuning) vs. Open Weight
(controle total, custo de infra, fine-tunável) vs. Multimodal nativo (texto+imagem+vídeo, mais
complexo). Nenhum é universal -- escolher pelo caso de uso (privacidade, escala, modalidade).

## Related Documentation

Navegação completa: [`index.md`](index.md). Core (estágios, decision matrix, pitfalls):
[`quick-reference.md`](quick-reference.md).
