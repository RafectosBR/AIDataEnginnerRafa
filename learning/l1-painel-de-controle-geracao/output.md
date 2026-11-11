# l1-painel-de-controle-geracao — Output

> Registro de proveniência para `learning/l1-painel-de-controle-geracao/`. Ver fluxo completo em
> [`../../LEARNING_CHARTER.md`](../../LEARNING_CHARTER.md).

## Aula processada

- **Arquivo fonte:** `D:\Formacao AI DataEnginner\LAYER 1 FOUNDATIONS\Fundamentos de GenAI\A7  O Painel de Controle Dominando a Geração.json`
- **Título inferido:** "O Painel de Controle dos LLMs: Dominando Temperatura, Top-K, Top-P e
  Output para Resultados Previsíveis"
- **Layer:** Layer 1 (Foundations) -- módulo "Fundamentos de GenAI" (GNI Fundamentals), aula A7.
- **`dominio_principal` (do JSON):** "Engenharia de LLM / Prompt Engineering / Arquitetura de
  Sistemas com IA"
- **Nível:** intermediário
- **Slides:** não fornecidos/verificados.

## 🆕 Mudança no formato do arquivo-fonte: `classificacao_rag`

Este é o **primeiro JSON de aula com o campo `classificacao_rag`** em cada bloco (conceito,
analogia, exemplo, princípio, citação, Q&A, fluxo, e no `resumo_denso`), contendo:
`criticidade` (CRITICA/NAO_CRITICA), `tipo` (FATO_CHAVE/NAO_FATO_CHAVE), `posicao_recomendada`
(INICIO/MEIO/FIM), `peso_reranking` (0.2 a 1.0) e `justificativa_classificacao`.

Ajuste feito pelo usuário no prompt "Estruturador de Transcrições", pensando no **uso futuro de
RAG sobre os próprios transcripts** -- as classificações mapeiam diretamente nos conceitos da
aula A6 (Lost in the Middle → `posicao_recomendada`; re-ranking → `peso_reranking`), ou seja,
o usuário aplicou o conteúdo do próprio curso ao seu pipeline de ingestão.

**Como tratei esses metadados nesta sessão**: NÃO foram usados na extração de KB. Eles servem ao
pipeline de RAG do usuário (como fatiar/ordenar/reranquear os transcripts quando forem indexados),
e são ortogonais à classificação de domínio do `LEARNING_CHARTER.md` (que usa
`dominio_principal` + `metadados` para decidir KB vs skill vs spec). Registrados em `sources` do
`_index.yaml` para rastreabilidade -- se o usuário quiser que eu use esses pesos em algum
processamento futuro (ex: priorizar o que entra no KB por `peso_reranking`), é uma decisão
explícita a tomar, não assumi.

## Classificação (conforme `LEARNING_CHARTER.md`)

**Extensão do domínio de KB existente** -- `.claude/kb/llm-internals/`. Esta é a primeira aula a
cobrir o **estágio 6 (Geração / Configuração de Saída)** da Engrenagem Invisível em profundidade
-- até agora só havia uma linha de menção na A0. Cross-referência feita: o não-determinismo já
aparecia de passagem em `tokenizacao-e-economia-de-tokens.md` (seção sobre o problema
"Strawberry", vindo da A2), mas lá o ângulo é a tokenização BPE esconder caracteres; aqui o
ângulo é a **mecânica da geração** (sorteio, GPU, batching) -- complementar, não duplicado.

## O que foi Gerado

**Novo:**
```
.claude/kb/llm-internals/concepts/nao-determinismo-e-amostragem.md    # confidence 0.90
  # Os 3 fatores de não-determinismo (amostragem, paralelismo em GPU com soma de floats não
  # associativa, dynamic batching), temperatura (tabela 0->2,0), Top-K vs Top-P, e
  # "determinismo é aspiração, não garantia" + implicação para testes/evals.

.claude/kb/llm-internals/patterns/parametros-de-geracao-cheat-sheet.md
  # Temperatura/Top-P por caso de uso, Max Tokens, Frequency vs Presence Penalty (mnemônicos),
  # e os 4 modos de saída (streaming/batch/JSON mode/freeform) com critério de escolha.

.claude/kb/llm-internals/quick-reference-parametros.md
  # Split do quick-reference (ver abaixo).
```

**Reestruturação -- `quick-reference.md` dividido em dois**: o domínio chegou a 7 aulas e o
arquivo passava de 120 linhas (limite de 100 no `_index.yaml`). Seguindo o precedente do domínio
`mindset` (que dividiu em `quick-reference` + `quick-reference-modelos-mentais` em 2026-09-09):
`quick-reference.md` ficou com o core (8 estágios atualizados, decision matrix, pitfalls) em 51
linhas; `quick-reference-parametros.md` absorveu todas as tabelas numéricas (custo por idioma,
fórmula de custo, dimensionalidade, threshold de cosseno, janelas de contexto, 5 regras de
contexto, temperatura/Top-P, penalties, modos de saída) em 89 linhas. `entry_points` do
`_index.yaml` e a seção Quick Reference do `index.md` atualizados.

**Também atualizados**: `index.md` (status -- L2-L8 todos resolvidos; quick nav; 6 novos key
concepts; learning path; agent usage; seção de gaps simplificada),
`concepts/engrenagem-invisivel-8-estagios.md` e `patterns/estrutura-modulo-gni-fundamentals.md`
(roteiro L7 ✅ e L8 ✅), `.claude/kb/_index.yaml` (concept + pattern + entry_point registrados,
source com nota sobre `classificacao_rag`, changelog), `mapa-mental/data/llm-internals.json`
(11 nós novos no ramo da A7; nó de gap de temperatura/amostragem removido -- resolvido).

## Suposições / [REVISAR]

- O roteiro do módulo (anunciado na A0) previa L8 como "cheat sheets e configurações". A A7 já
  entrega esse conteúdo de forma prática e completa, então marquei **L7 e L8 ✅**. Se a aula A8
  trouxer um cheat sheet ainda mais detalhado, o pattern
  `parametros-de-geracao-cheat-sheet.md` deve ser ESTENDIDO, não duplicado.
- Alguns termos da transcrição têm ruído de áudio evidente ("rechapela" por "reescala/remodela",
  "flacar" por "falhar", "chatadas" por "achatadas", "hedges" por "heads"). Interpretei pelo
  contexto e usei a forma correta no KB, sem citar os erros de transcrição como se fossem termos
  técnicos.
- Nenhum arquivo do ShopAgent foi tocado.
