# l1-quebrando-llm-alucinacao-ranking — Output

> Registro de proveniência para `learning/l1-quebrando-llm-alucinacao-ranking/`. Ver fluxo
> completo em [`../../LEARNING_CHARTER.md`](../../LEARNING_CHARTER.md).

## Esta é a aula que a A9 havia adiado

A aula A9 ("Pensam, Erram e Competem") listou em `perguntas_que_ficam_abertas`: *"Como quebrar
um LLM e trabalhar com alucinação, ranking? (mencionado como próxima aula)"*. O título desta
aula -- **"Quebrando o LLM: Alucinação e Seu Ranking"** -- bate exatamente com isso. Fecha o
gap "forçar/ranquear alucinação deliberadamente" aberto desde o changelog da aula A0
(2026-09-12).

## Aula processada

- **Arquivo fonte:** `D:\Formacao AI DataEnginner\LAYER 1 FOUNDATIONS\Fundamentos de GenAI\A10  Quebrando o LLM Alucinação e Seu Ranking.json`
- **Título inferido:** "Quebrando a Alucinação de LLMs e o Ranking de Modelos: Demonstrações
  Práticas de Comportamento de LLMs em 2026"
- **Layer:** Layer 1 (Foundations) -- módulo "Fundamentos de GenAI", aula A10. É a aula que
  fecha o item **L9** do roteiro.
- **`dominio_principal` (do JSON):** "Engenharia de Prompt, Arquitetura de LLM, RAG e Avaliação
  de Modelos"
- **Nível:** intermediário
- **Quarto JSON com `classificacao_rag`** (mesmo critério das aulas A7-A9) -- não usado na
  extração de KB.

## Classificação (conforme `LEARNING_CHARTER.md`)

**Extensão do domínio de KB existente** -- `.claude/kb/llm-internals/`. Cross-referência feita
antes de escrever: o conteúdo se divide claramente entre (a) refinamento de conceitos já
existentes (grounding multi-store, modos de thinking) e (b) conteúdo genuinamente novo (prompt
adversarial como técnica de "quebrar" o LLM de propósito, e o ranking de robustez entre
gerações). Por isso: 2 arquivos EXISTENTES estendidos + 1 concept NOVO, em vez de 3 novos.

## O que foi Gerado

**Novo:**
```
.claude/kb/llm-internals/concepts/prompt-adversarial-e-ranking-de-modelos.md   # confidence 0.90
  # Prompt adversarial (premissa falsa pra induzir alucinação de propósito -- "Postgres é
  # inferior ao Mongo"), o ranking real revelado (Opus 3 reforça a mentira, GPT atual hesita,
  # Opus 4.7 corrige a premissa), e o princípio "o fator decisivo é quem escreve o prompt"
  # (fundamentos técnicos como guardrail humano). RESOLVE o gap "forçar/ranquear alucinação"
  # aberto desde a A0 -- com a ressalva documentada abaixo.
```

**Estendidos** (sem arquivos novos):
```
.claude/kb/llm-internals/concepts/alucinacao-grounding-e-faithfulness.md
  # Nova seção "Grounding Moderno é Multi-Store, Não Só RAG/Vector DB": Ledger (valores exatos)
  # + Grafos (relações) + Vector DB (busca semântica). Teste empírico da aula (mesma pergunta
  # factual em 3 chats -- valores idênticos, texto variando) como diagnóstico de "tem Ledger
  # por trás ou não".

.claude/kb/llm-internals/concepts/reasoning-models-e-chain-of-thought.md
  # Nova seção "Três Modos de Thinking": Thinking / Extended Thinking / Adaptive Thinking (este
  # último ajusta profundidade dinamicamente -- demonstrado com cálculo de partições de um
  # pipeline ETL, expondo o thought process completo).
```

**Também atualizados**: `index.md` (status A2-A10, 4 key concepts novos, 1 agent usage row, gaps
reescritos -- L9 agora ✅ completo), `quick-reference.md` (4 decision rows + 2 pitfalls, ainda
em 60 linhas), `concepts/engrenagem-invisivel-8-estagios.md` e
`patterns/estrutura-modulo-gni-fundamentals.md` (roteiro L9 ✅ por completo),
`.claude/kb/_index.yaml` (1 concept registrado, source com nota sobre a ressalva, changelog
detalhado), `mapa-mental/data/llm-internals.json` (7 nós novos no ramo da A10, 1 deles ⭐
destacando o prompt adversarial; gap "forçar/ranquear alucinação" removido -- resolvido; roteiro
do nó 22 atualizado para L9 ✅).

## ⚠️ Ressalva -- resolução parcial de um detalhe específico

O gap original da A0 citava um exemplo específico: *"O que é a 'alucinação de futebol' citada
como exemplo?"*. A A10 **não retoma esse exemplo literalmente** -- demonstra a técnica geral
(prompt adversarial, ranking de modelos) com exemplos de banco de dados (Postgres/Mongo) e
métricas financeiras (receita da Snowflake), não futebol. Marquei o gap da **técnica** como
resolvido, mas documentei essa ressalva em todos os lugares que rastreiam o roteiro -- não
inventei o que seria "alucinação de futebol" para forçar um fechamento 100% literal do gap
original.

## Suposições / [REVISAR]

- Nenhuma suposição de interpretação de termo ambíguo nesta aula -- a transcrição é clara e
  consistente com o título e os exemplos demonstrados.
- Gaps que esta aula NÃO resolve: L1 (história, Turing ao Transformer) e L10 (tooling/loop
  autônomo de agentes) continuam abertos, sem alteração.
- Nenhum arquivo do ShopAgent foi tocado.
