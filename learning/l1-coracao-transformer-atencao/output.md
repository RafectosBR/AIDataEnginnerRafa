# l1-coracao-transformer-atencao — Output

> Registro de proveniência para `learning/l1-coracao-transformer-atencao/`. Ver fluxo completo
> em [`../../LEARNING_CHARTER.md`](../../LEARNING_CHARTER.md).

## Aula processada

- **Arquivo fonte:** `D:\Formacao AI DataEnginner\LAYER 1 FOUNDATIONS\Fundamentos de GenAI\A6  O Coração do Transformer Atenção e Memória.json`
- **Título inferido:** "O Coração do Transformer: Atenção, Memória e Contexto em LLMs"
- **Layer:** Layer 1 (Foundations) -- módulo "Fundamentos de GenAI" (GNI Fundamentals), aula A6.
  Sexta aula do módulo processada por conteúdo (A0, A2, A3, A4, A5 já registradas; A1 ainda não
  foi enviada).
- **`dominio_principal` (do JSON):** "Machine Learning / Processamento de Linguagem Natural /
  LLMs"
- **Nível:** intermediário
- **Slides:** não fornecidos/verificados.

## Nota sobre a tentativa anterior

Uma mensagem anterior já havia trazido um arquivo nomeado `A6  O Coração do Transformer Atenção
e Memória.json`, mas cujo conteúdo era, na verdade, sobre visualização 3D de embeddings (a aula
A5 real). O usuário corrigiu isso, e o conteúdo da A5 foi registrado em
`learning/l1-visualizacao-embeddings-projector/`. **Este arquivo aqui é o A6 correto** -- o
conteúdo (self-attention, Query/Key/Value, multi-head attention, GPT-3 com 96 cabeças, Lost in
the Middle, Needle in a Haystack) corresponde integralmente ao título. Nenhuma discrepância
nome/conteúdo desta vez.

## Classificação (conforme `LEARNING_CHARTER.md`)

**Extensão do domínio de KB existente** -- `.claude/kb/llm-internals/`. Cross-referência feita
antes de escrever:
- `genai/concepts/rag-architecture.md` -- arquitetura de produção, não sobreposta.
- `concepts/embeddings-similaridade-e-rag.md` (aula A4) -- já tinha "RAG vs Context Stuffing"
  bem coberto; esta aula só reforça com ângulos novos (zero infra, recomendação explícita de
  produção), via cross-reference, sem duplicar a distinção.
- `concepts/janela-de-contexto-e-rag-tokens.md` (aula A2) -- já tinha "Context Rotten"
  mencionando a metáfora "agulha no palheiro" de passagem; esta aula formaliza isso como Needle
  in a Haystack (benchmark nomeado) -- ESTENDIDO, não duplicado.
- Estágio 4 (Atenção) da Engrenagem Invisível não tinha NENHUM concept dedicado ainda -- esta
  aula é a primeira a cobrir esse estágio em profundidade.

## O que foi Gerado

**Novo:**
```
.claude/kb/llm-internals/concepts/self-attention-e-multi-head.md     # confidence 0.90
  # Primeiro concept do estágio 4 (Atenção): self-attention, Query/Key/Value (analogia da
  # biblioteca + fórmula em 4 passos), Multi-Head Attention (GPT-3 = 96 cabeças/96 layers, cada
  # cabeça especializada), paralelismo (por que GPU, não CPU), heatmap de atenção, ferramenta
  # poloclub.github.io/Transformer Explainer.

.claude/kb/llm-internals/patterns/gestao-de-contexto-5-regras.md
  # Playbook das 5 regras práticas: Token Budget, Posição (Lost in the Middle), RAG vs Long
  # Context (produção=RAG), Streaming, Caching. Tabela de diagnóstico rápido (sintoma -> regra
  # violada).
```

**Estendido:**
```
.claude/kb/llm-internals/concepts/janela-de-contexto-e-rag-tokens.md   # confidence 0.85 -> 0.90
  # Nova seção "Lost in the Middle" (curva U, 40% menos recall no meio, universal em qualquer
  # LLM). "Needle in a Haystack" promovido de menção de passagem para definição própria.
  # Context Window reframed como "memória de trabalho" + analogia bubble wrap + baseline 4K
  # tokens na tabela de janelas.
```

**Também atualizados** (propagação): `index.md` (status, L6 ✅ completo, L7 🟡 parcial),
`quick-reference.md` (tabela de evolução de context window, as 5 regras, novos pitfalls/decision
rows), `concepts/engrenagem-invisivel-8-estagios.md` e
`patterns/estrutura-modulo-gni-fundamentals.md` (roteiro L6 ✅, L7 🟡), `.claude/kb/_index.yaml`
(concept + pattern novos registrados, source desta aula, changelog detalhado),
`mapa-mental/data/llm-internals.json` (11 nós novos em 2 branches: Self-Attention/Multi-Head e
Context Window Avançado; gap da atenção removido da lista de perguntas abertas).

## Suposições / [REVISAR]

- Nenhuma suposição de interpretação de termo ambíguo nesta aula -- a transcrição é limpa e
  consistente com o título.
- **Gaps que esta aula NÃO resolve**: temperatura e amostragem (o resto de L7) continuam em
  aberto -- a aula menciona "cheat sheets de configuração" como tema de L8, ainda não processado.
  Reasoning/alucinação (L9), tooling/agentes (L10) e a história L1 (Turing ao Transformer)
  também continuam abertos, sem alteração.
- Detalhe matemático completo da fórmula de atenção não foi extraído em profundidade -- o
  próprio instrutor da aula admite simplificar esse lado ("não sou matemático, não sou
  estatístico"), então o concept novo reflete esse mesmo nível de profundidade (não-matemático,
  mas preciso sobre o mecanismo).
- Nenhum arquivo do ShopAgent foi tocado.
