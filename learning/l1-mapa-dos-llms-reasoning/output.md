# l1-mapa-dos-llms-reasoning — Output

> Registro de proveniência para `learning/l1-mapa-dos-llms-reasoning/`. Ver fluxo completo em
> [`../../LEARNING_CHARTER.md`](../../LEARNING_CHARTER.md).

## Aula processada

- **Arquivo fonte:** `D:\Formacao AI DataEnginner\LAYER 1 FOUNDATIONS\Fundamentos de GenAI\A9  Pensam, Erram e Competem O Mapa dos LLMs.json`
- **Título inferido:** "Mapa dos LLMs: Reasoning, Alucinação, Grounding, Faithfulness e
  Competição entre Modelos"
- **Layer:** Layer 1 (Foundations) -- módulo "Fundamentos de GenAI", aula A9. É a aula **L9** do
  roteiro ("Reasoning, alucinação, cenário 2026").
- **`dominio_principal` (do JSON):** "Engenharia de IA / LLMs / Arquitetura de Sistemas com LLM"
- **Nível:** intermediário
- **Terceiro JSON com `classificacao_rag`** (ver notas de proveniência de A7/A8) -- não usado
  na extração de KB, mesmo critério das aulas anteriores.

## Classificação (conforme `LEARNING_CHARTER.md`)

**Extensão do domínio de KB existente** -- `.claude/kb/llm-internals/`. Cross-referência feita
antes de escrever:
- `mindset/concepts/ai-native-engineer.md` já cobre esse conceito por completo -- a menção da A9
  ("AI Native Engineer entende os dials, não fica no Next Next Finish") foi só linkada, não
  re-explicada. O próprio `classificacao_rag` do JSON já marcava esse bloco como NAO_CRITICA.
- `concepts/embeddings-similaridade-e-rag.md` (A4) já cobre o mecanismo de RAG/cosine
  similarity -- "Grounding" aqui aponta para lá em vez de reexplicar.
- `concepts/nao-determinismo-e-amostragem.md` (A7) já cobre temperatura/Top-K/Top-P -- a "cauda
  da distribuição" citada na A9 é cross-referenciada, não duplicada.

## O que foi Gerado

**Novo:**
```
.claude/kb/llm-internals/concepts/reasoning-models-e-chain-of-thought.md   # confidence 0.90
  # Reasoning Model (landscape 2024-2025: O1/O3/O4-mini, Claude Extended Thinking, Gemini
  # Thinking), Chain of Thought (de técnica de prompt pré-2025 a capacidade embedada),
  # trade-off latência/custo vs. qualidade (exemplo dos trens: 60% vs 94%, 14x mais lento),
  # tabela de quando habilitar/não habilitar.

.claude/kb/llm-internals/concepts/alucinacao-grounding-e-faithfulness.md   # confidence 0.90
  # Por que o LLM alucina (preditor de token, cauda da distribuição), Grounding (1ª camada,
  # RAG), Faithfulness (2ª camada -- o insight mais importante: grounding correto NÃO garante
  # fidelidade), e por que reasoning não substitui nenhuma das duas camadas.

.claude/kb/llm-internals/patterns/maturidade-de-projetos-llm.md
  # Escada de 5 níveis (Básico -> Prompt Engineering -> RAG -> Agentes -> Sistemas Autônomos) +
  # tabela de decisão API fechada vs. Open Weight vs. Multimodal nativo.
```

**Também atualizados**: `index.md` (status A2-A9, 4 key concepts, 3 agent usage rows, gaps
reescritos), `quick-reference.md` (linhas de estágio 6/8, 4 decision rows, 2 pitfalls),
`quick-reference-parametros.md` (seção de maturidade + tipos de modelo, mantida em exatamente
100 linhas), `concepts/engrenagem-invisivel-8-estagios.md` e
`patterns/estrutura-modulo-gni-fundamentals.md` (roteiro L9 marcado 🟡, não ✅),
`.claude/kb/_index.yaml` (2 concepts + 1 pattern registrados, source, changelog detalhado),
`mapa-mental/data/llm-internals.json` (11 nós novos no ramo da A9, incluindo um nó ⭐ destacando
Faithfulness como o insight central; gap "cenário de 2026" removido -- considerado coberto; gap
"forçar/ranquear alucinação" mantido, com nota de que a própria aula adia isso).

## ⚠️ Gap intencionalmente NÃO resolvido

A aula-fonte lista em `perguntas_que_ficam_abertas`: *"Como quebrar um LLM e trabalhar com
alucinação, ranking? (mencionado como próxima aula)"*. Isso corresponde exatamente ao gap da A0
"Como forçar/ranquear alucinação deliberadamente?" -- **mantive esse gap aberto** em todos os 4
lugares que o rastreiam, em vez de inventar conteúdo para fechá-lo. Quando a próxima aula chegar
com esse conteúdo, resolver lá.

## Suposições / [REVISAR]

- **Gap "cenário de 2026" marcado como resolvido** (removido da lista de perguntas abertas): a
  aula cobre isso via o landscape de modelos (reasoning models, multimodal nativo) e a escada de
  5 níveis (sistemas autônomos = "fronteira de 2026"). Considerei suficiente para fechar esse
  gap específico -- é uma interpretação, não uma certeza absoluta, já que a aula não usa
  literalmente a frase "cenário de 2026" como um bloco dedicado.
- Ruído de transcrição interpretado pelo contexto: "Chat EPT" / "Open Items" (quase certamente
  "ChatGPT"), "Cloud" (quase certamente "Claude"), "depotente" de aulas anteriores não se repete
  aqui. Não usei essas grafias como termos técnicos no KB.
- Nenhum arquivo do ShopAgent foi tocado.
