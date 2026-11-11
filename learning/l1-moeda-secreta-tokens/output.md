# l1-moeda-secreta-tokens — Output

> Registro de proveniência para `learning/l1-moeda-secreta-tokens/`. Ver fluxo completo em
> [`../../LEARNING_CHARTER.md`](../../LEARNING_CHARTER.md).

## Aula processada

- **Arquivo fonte:** `D:\Formacao AI DataEnginner\LAYER 1 FOUNDATIONS\Fundamentos de GenAI\A2  A Moeda Secreta dos LLMs Tokens.json`
- **Título inferido:** "A Moeda Secreta dos LLMs: Tokens, Tokenização e o Custo Real das
  Linguagens"
- **Layer:** Layer 1 (Foundations) -- módulo "Fundamentos de GenAI" (GNI Fundamentals), aula A2.
  Segunda aula do módulo processada (a primeira foi A0, `learning/l1-engrenagem-invisivel/`).
- **`dominio_principal` (do JSON):** "Engenharia de LLMs / Economia de Tokens / Fundamentos de
  Processamento de Linguagem Natural"
- **Nível:** intermediário
- **Slides:** não fornecidos/verificados (arquivo `.json` lido diretamente).

## Classificação (conforme `LEARNING_CHARTER.md`)

**Extensão do domínio de KB existente** -- `.claude/kb/llm-internals/` -- em vez de domínio novo.

**Por que extensão, não domínio novo:** esta aula é o aprofundamento técnico do estágio 2
(Tokenização) já nomeado na aula A0 desse mesmo módulo. `concepts/tokenizacao-e-economia-de-tokens.md`
já existia (confidence 0.85, nascido da A0) com a nota explícita "o detalhe técnico do algoritmo
de tokenização fica para a aula L2 do módulo (ainda não processada)" -- esta é essa aula.
Seguindo o protocolo de cross-referência do charter, o conteúdo foi **mesclado no arquivo
existente**, não duplicado num arquivo paralelo.

A aula também aprofunda o estágio 5 (Context Window), mas esse ângulo (RAG, chunking, recall,
re-ranking, context rotten, long dock) era só uma menção de uma linha na A0 -- conteúdo
genuinamente novo o suficiente para justificar um **concept novo**, não uma extensão forçada de
um arquivo que ainda não existia sobre o tema.

## O que foi Gerado

**Estendido:**
```
.claude/kb/llm-internals/concepts/tokenizacao-e-economia-de-tokens.md
  # confidence 0.85 -> 0.95. Reescrito para incorporar: definição precisa de token, algoritmo
  # BPE (3 passos), exemplo Tokenization=1/Tokenização=3, não-determinismo + problema
  # "Strawberry" (com ponteiro cruzado pra prompt-engineering/chain-of-thought.md em vez de
  # duplicar a técnica), tabela de custo por idioma (EN/ES/PT/Hindi/Tailandês), exemplo
  # numérico São Paulo vs New York, FinOps de tokens.
```

**Novo:**
```
.claude/kb/llm-internals/concepts/janela-de-contexto-e-rag-tokens.md   # confidence 0.85
  # Context window (tabela de janelas por modelo), Context Rotten, Long Dock, custo de tokens
  # em cada etapa do pipeline RAG (chunking/recall/re-ranking/geração), trade-off chunking
  # agressivo vs long dock.
```

**Também atualizados** (propagação da extensão, sem arquivos novos):
- `index.md` -- status, quick nav, key concepts, learning path, agent usage, nota de gaps L2/L3
  resolvidos.
- `quick-reference.md` -- tabela de custo por idioma, decision matrix, pitfalls.
- `concepts/engrenagem-invisivel-8-estagios.md` e `patterns/estrutura-modulo-gni-fundamentals.md`
  -- roteiro L1-L10 com os itens L2 (token/BPE) e L3 (custo na prática) marcados ✅, apontando
  para os 2 concepts acima.
- `.claude/kb/_index.yaml` -- concept `janela-de-contexto-e-rag-tokens` registrado, confidence de
  `tokenizacao-e-economia-de-tokens` atualizada para 0.95, `sources` ganhou esta aula, changelog
  detalhado, `last_updated` atualizado.
- `mapa-mental/data/llm-internals.json` -- branch "Tokenização e Economia de Tokens" (nó 16)
  estendido com 8 nós novos (60-67, aula A2); branch nova "Janela de Contexto, RAG e Custo de
  Tokens" (nó 68) com 5 nós filhos (69-73); nó raiz (1) e nó de roteiro (22) atualizados para
  refletir o novo status. Validado por estrutura: 1 raiz, IDs únicos (60-73 não colidem com
  20-59 existentes), todo `parentId` resolve a um nó existente, nenhum órfão -- sem screenshots,
  conforme protocolo de token economy do mapa mental.

## Suposições / [REVISAR]

- **Gaps não resolvidos por esta aula**: os 9 gaps abertos desde a A0 (atenção, embeddings,
  reasoning/alucinação, tooling/agentes, fine-tuning, história L1 Turing-Transformer, PR1/PR4)
  continuam abertos como estavam -- esta aula resolve especificamente L2 e L3 do roteiro, mais
  nada. Não inventei profundidade em nenhum desses temas.
- **L7 parcialmente tocado, não marcado como resolvido**: a aula menciona context window e RAG,
  que tecnicamente cruza com o escopo de L7 ("Estágios 5-6 -- Context Window / Saída"), mas não
  cobre temperatura/amostragem (o núcleo de L7). Deixei L7 como está no roteiro -- marcar como
  resolvido seria inflar a cobertura real desta aula.
- **`status: in_progress` mantido** no `_index.yaml` -- ainda faltam L1 e L4-L10 do módulo.
- Nenhum arquivo do ShopAgent foi tocado.
