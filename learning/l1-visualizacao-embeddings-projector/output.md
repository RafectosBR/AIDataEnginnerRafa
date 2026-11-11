# l1-visualizacao-embeddings-projector — Output

> Registro de proveniência para `learning/l1-visualizacao-embeddings-projector/`. Ver fluxo
> completo em [`../../LEARNING_CHARTER.md`](../../LEARNING_CHARTER.md).

## Correção de nome de arquivo (2026-10-07)

Esta aula foi recebida inicialmente sob o nome de arquivo
`A6  O Coração do Transformer Atenção e Memória.json`. Como o conteúdo transcrito não tinha
nenhuma relação com atenção/transformer -- era inteiramente sobre visualização 3D de embeddings
--, foi classificado por `dominio_principal` do JSON (protocolo do `LEARNING_CHARTER.md`), e
registrado como uma possível discrepância nome/conteúdo a confirmar. **O usuário confirmou que o
nome do arquivo estava simplesmente incorreto no disco** -- o arquivo-fonte correto é:

- **Arquivo fonte:** `D:\Formacao AI DataEnginner\LAYER 1 FOUNDATIONS\Fundamentos de GenAI\A5  Navegando a Mente do Modelo em 3D.json`
  (conteúdo byte-idêntico ao recebido sob o nome errado -- confirmado via diff)

Todos os registros deste domínio foram corrigidos para referenciar **aula A5**, não "A6". Esta
seção fica registrada para rastreabilidade de como a inconsistência foi detectada e corrigida.

## Aula processada

- **Título inferido:** "Navegando a Mente do Modelo em 3D: Visualização de Embeddings e a Base
  do RAG"
- **Layer:** Layer 1 (Foundations) -- módulo "Fundamentos de GenAI" (GNI Fundamentals), aula A5.
  Quinta aula do módulo processada (A0, A2, A3, A4 já registradas; A1 ainda não foi enviada).
- **`dominio_principal` (do JSON):** "Machine Learning / Processamento de Linguagem Natural /
  Sistemas de Recuperação de Informação (RAG)"
- **Nível:** intermediário
- **Slides:** não fornecidos/verificados.

## Classificação (conforme `LEARNING_CHARTER.md`)

**Extensão do domínio de KB existente** -- `.claude/kb/llm-internals/`. Cross-referência feita
antes de escrever: o conteúdo é uma confirmação **empírica/visual** do que
`embeddings-fundamentos.md` e `embeddings-similaridade-e-rag.md` (aula A4) já documentavam
matematicamente -- não é tema novo, é a mesma geometria vista por outra lente (ferramenta
interativa em vez de fórmula). Por isso, a extensão foi conservadora: um parágrafo novo no
concept existente + 1 pattern novo dedicado à ferramenta/workflow de debug (que é genuinamente
acionável e distinto de "o que é a matemática").

## O que foi Gerado

**Estendido:**
```
.claude/kb/llm-internals/concepts/embeddings-fundamentos.md
  # Nova seção "A Geometria é Fruto do Treinamento -- Não é Universal" (exemplos Python/database
  # do TensorFlow Projector). Confidence mantida 0.90 -- é confirmação, não conhecimento novo.
```

**Novo:**
```
.claude/kb/llm-internals/patterns/debug-embeddings-tensorflow-projector.md
  # Playbook: explorar project.tensorflow.org (Neighbors, pesos, famílias semânticas), validar
  # se a geometria de um modelo de embedding faz sentido para o PRÓPRIO domínio antes de produção,
  # e usar a visualização para depurar RAG etapa por etapa em vez de culpar o LLM generativo.
```

**Também atualizados** (propagação, incluindo a correção de nome): `index.md` (status, gap
L4-L5 marcado ✅ completo via A4+A5, L6 reforçado como 100% aberto), `quick-reference.md` (2
novos pitfalls/decision rows), `concepts/engrenagem-invisivel-8-estagios.md` e
`patterns/estrutura-modulo-gni-fundamentals.md` (roteiro L4-L5 ✅ completo, referência corrigida
para "A5"), `.claude/kb/_index.yaml` (pattern novo registrado, source corrigido para o arquivo
real, changelog atualizado com a nota de correção), `mapa-mental/data/llm-internals.json` (7 nós
novos na branch de embeddings existente, tags `aula: "Aula A5"`; removido o nó de alerta
temporário sobre o mismatch, já resolvido; nó de gap da atenção simplificado).

## Suposições / [REVISAR]

- Nenhuma suposição de interpretação de termo ambíguo relevante nesta aula (diferente das aulas
  A3/A4, que tinham "CLKBase"/"GPT-4WOW"/"reggae"→"RAG"). O termo "Cozine" aparece uma vez como
  sinônimo óbvio de "Cosseno" (erro de transcrição de áudio simples) -- não documentado como gap
  por ser trivial e não ambíguo.
- L6 (algoritmo de atenção) continua 100% sem cobertura -- nenhuma aula processada até agora
  tratou disso. Se/quando a aula real de atenção chegar, processar normalmente.
- Nenhum arquivo do ShopAgent foi tocado.
