# Janela de Contexto, RAG e Custo de Tokens

> **Purpose**: Aprofunda o estágio 5 (Context Window) da [Engrenagem
> Invisível](engrenagem-invisivel-8-estagios.md) pela ótica de custo -- o que satura a janela,
> por que "maior" nem sempre é melhor, e como RAG (chunking, recall, re-ranking) é impactado
> pelo mesmo custo de tokens que a geração.
> **Confidence**: 0.90 -- aula A2 "A Moeda Secreta dos LLMs" (custo) + aula A6 "O Coração do
> Transformer" (Lost in the Middle, Needle in a Haystack, regras de gestão de contexto)
> combinadas. Configuração fina de temperatura/amostragem fica para as aulas L7-L8 (ainda não
> processadas por completo).
> **MCP Validated**: N/A -- ver nota em `../index.md`.

## Janela de Contexto (Context Window)

É o número máximo de tokens que um LLM processa de uma vez (input + output + system prompt +
regras + histórico, tudo somado). É a **memória de trabalho** do LLM -- não memória de longo
prazo -- e um recurso **limitado e caro**: quanto mais tokens, maior o custo e maior o risco de
degradação.

> "Contexto é o princípio mais importante que você vai entender em LLMs -- sem contexto correto,
> você não vai ter a resposta correta." O context window é como um **bubble wrap** ao redor do
> modelo: a camada externa que o orienta sobre o que fazer.

| Modelo / Faixa | Janela | Equivalente |
|---|---|---|
| Baseline antigo | 4 mil tokens | ~3 páginas |
| GPT-4.0 (2024) | 128 mil tokens | ~96 páginas |
| Claude 3.5 | 200 mil tokens | ~150 páginas |
| Gemini 2.0 | 2 milhões de tokens | ~1500 páginas (enciclopédia, codebase ou 5h de vídeo) |
| OpenAI o1 (reasoning) | 2 mil tokens de reasoning | 100 mil tokens/s de output |
| Llama (open source) | 128 mil tokens | baseline open source |

## Lost in the Middle (Perdido no Meio)

Fenômeno observado em **todos** os LLMs (não é limitação de um modelo específico): informação
posicionada no **meio** de um contexto longo tem até **40% menos chance** de ser recuperada
corretamente. A curva de recuperação tem formato de **U**: alta no início, baixa no meio, alta
no final.

> "A gente pode ter um probleminha chamado Lost in the Middle, que é a curva U. Isso não é sobre
> um tipo de LLM -- é sobre qualquer LLM."

**Regra prática**: posicionar informação crítica no início ou no final do prompt -- nunca
enterrar um fato-chave no meio de um documento ou argumento longo.

## Needle in a Haystack (Agulha no Palheiro)

Métrica/benchmark que avalia a capacidade do modelo de encontrar uma informação específica (a
"agulha") dentro de um contexto muito longo (o "palheiro"). É a formalização do mesmo problema
citado logo abaixo em "Context Rotten" -- contexto longo **não garante** recuperação precisa; a
performance melhora a cada geração de modelo, mas continua sendo um ponto de falha clássico a
testar antes de confiar num pipeline de RAG/contexto longo em produção.

## Context Rotten (Apodrecimento do Contexto)

> "Se você encaixota muito arquivo dentro da janela de contexto, [...] você satura a janela de
> contexto ou você apodrece, que é o que a gente chama de context rotten."

Ocorre quando a janela é saturada com tokens irrelevantes ou excessivos: a capacidade do modelo
de achar a informação relevante (ver Needle in a Haystack acima) degrada -- fica mais caro e
menos eficiente. É um alerta contra a intuição "mais contexto é sempre melhor": mesmo com
janelas de 2M tokens, curadoria do que entra continua sendo necessária.

**Mesmo fenômeno, nome diferente em outro módulo**: KB `context-engineering`:
[Context Rot](../../context-engineering/concepts/context-rot.md) -- do módulo "De Prompt
Engineering a Context Engineering" -- quantifica isso em ~39% de queda de qualidade numa sessão
de 100 tokens, e distingue explicitamente de Lost in the Middle (que é sobre posição, não
volume acumulado).

## Long Dock (Documentos Longos na Janela)

Capacidade de inserir documentos muito grandes inteiros na janela de contexto, sem quebrar em
muitos chunks. Modelos com janelas grandes (Claude 3.5, Gemini 2.0) tornaram isso um "sweet
spot" para RAG -- mais robustez, menos chunking agressivo. Mas long dock não anula o risco de
context rotten: janela grande ainda exige curadoria do que entra.

## RAG e o Custo de Tokens em Cada Etapa

RAG (Retrieval Augmented Generation) recupera informação armazenada externamente (stores,
bancos vetoriais) e insere na janela de contexto para gerar uma resposta aumentada. O erro comum
é pensar que só a **geração** (output) custa tokens -- na verdade, cada etapa do pipeline tem
custo próprio:

```markdown
1. CHUNKING -- quebrar documentos em pedaços para armazenamento. A forma de quebrar está
   atrelada ao idioma: português, com acentos e morfologia rica, gera chunks mais caros em
   tokens que o mesmo conteúdo em inglês (ver tokenizacao-e-economia-de-tokens.md).

2. RECALL -- recuperar os chunks candidatos do store. Custo em tokens proporcional ao número
   e tamanho dos chunks recuperados.

3. RE-RANKING -- reordenar os chunks por relevância antes de inserir na janela. Mesmo custo
   proporcional; quanto menos tokens por chunk, maior o throughput (tokens/segundo).

4. GERAÇÃO -- inserir os chunks na janela de contexto e gerar a resposta. Custo de input
   (contexto) + output (resposta).
```

> "O RAG, no final das contas, é o processo de como se torna eficiente para você escrever e
> recuperar essa informação que está armazenada dentro de um local."

Se o português custa ~1,5x-2x mais tokens que o inglês, recall e re-ranking em português ficam
igualmente mais caros -- o multiplicador de idioma se propaga pelo pipeline inteiro, não só na
resposta final.

## Decisão: Chunking Agressivo vs. Long Dock

| Critério | Chunking agressivo (pedaços menores) | Long dock (documento inteiro) |
|---|---|---|
| Quando preferir | Documentos grandes, janela pequena, orçamento apertado por token | Janela grande disponível, precisão de contexto crítica |
| Risco principal | Perda de contexto entre chunks | Context rotten se a janela saturar |
| Trade-off | Custo por recuperação menor, mais chamadas | Menos chamadas, mas cada uma mais cara |

A aula não dá recomendação única -- a escolha depende do tamanho do documento, da janela do
modelo, do custo por token e da necessidade de precisão no recall.

## Common Mistakes

### Wrong

Medir o custo de um sistema RAG só pela geração final, ignorando que chunking, recall e
re-ranking também consomem tokens -- e escalam com o mesmo multiplicador de idioma.

### Correct

Medir o custo do pipeline RAG ponta a ponta (chunking -> recall -> re-ranking -> geração) e
fazer curadoria do que entra na janela, independentemente do tamanho dela.

## Related

- [Tokenização e Economia de Tokens](tokenizacao-e-economia-de-tokens.md) -- a origem do
  multiplicador de custo por idioma que se propaga neste pipeline
- [Engrenagem Invisível: os 8 Estágios](engrenagem-invisivel-8-estagios.md) -- Context Window é
  o estágio 5
- KB `genai`: [RAG Architecture](../../genai/concepts/rag-architecture.md) -- padrões de
  arquitetura de aplicação para o pipeline descrito aqui
- KB `qdrant` / `supabase`: patterns de RAG vector store (The Memory) usados no ShopAgent
- [Self-Attention e Multi-Head Attention](self-attention-e-multi-head.md) -- o estágio 4, que
  processa a sequência antes dela chegar na janela de contexto
- [Embeddings, Similaridade e RAG](embeddings-similaridade-e-rag.md) -- RAG vs Context Stuffing
  em detalhe
- [Gestão de Contexto: as 5 Regras Práticas](../patterns/gestao-de-contexto-5-regras.md) --
  checklist acionável que aplica Lost in the Middle, custo e as demais ideias deste concept
