# l1-mapa-completo-texto-a-agentes — Output

> Registro de proveniência para `learning/l1-mapa-completo-texto-a-agentes/`. Ver fluxo completo
> em [`../../LEARNING_CHARTER.md`](../../LEARNING_CHARTER.md).

## Esta é a aula de encerramento do módulo

A11 consolida tudo que o módulo "Fundamentos de GenAI" (GNI Fundamentals) ensinou e aponta o
roteiro de módulos **futuros do curso** (fora do Layer 1). Com ela, o módulo que gerou todo o
domínio `llm-internals/` está essencialmente encerrado.

## Aula processada

- **Arquivo fonte:** `D:\Formacao AI DataEnginner\LAYER 1 FOUNDATIONS\Fundamentos de GenAI\A11  O Mapa Completo De Texto a Agentes.json`
- **Título inferido:** "Mapa Completo: De Texto a Agentes — Fundamentos de LLMs e a Transição
  para AI Native Engineer"
- **Layer:** Layer 1 (Foundations) -- módulo "Fundamentos de GenAI", aula A11 (encerramento).
- **`dominio_principal` (do JSON):** "Engenharia de IA / LLMs / Arquitetura de Sistemas
  Agênticos"
- **Nível:** intermediário
- **Quinto JSON com `classificacao_rag`** (mesmo critério das aulas A7-A10) -- não usado na
  extração de KB.

## Classificação (conforme `LEARNING_CHARTER.md`)

**Extensão do domínio de KB existente** -- `.claude/kb/llm-internals/`. A maior parte do
conteúdo é **consolidação** do que já está no KB (pipeline completo, parâmetros de geração,
reasoning) -- não gerou arquivo novo para isso. O conteúdo genuinamente novo (3 limitações, 4
tipos de memória, LLM puro vs. sistema agêntico) foi isolado em 1 concept novo.

**Cross-referência feita antes de escrever**: percebi que a "arquitetura multi-store"
(Ledger/Grafos/Vector DB) documentada na A10 e os "4 tipos de memória" (On-Demand/Working/
Episodic/Semantic) desta A11 são **a mesma ideia vista por ângulos diferentes** -- infraestrutura
vs. produto. Documentei essa equivalência explicitamente em vez de tratá-las como dois
frameworks concorrentes.

## O que foi Gerado

**Novo:**
```
.claude/kb/llm-internals/concepts/limitacoes-fundamentais-e-memoria.md   # confidence 0.90
  # 3 limitações do LLM puro (Knowledge Cutoff, Cegueira, Amnésia) + solução de cada uma;
  # 4 tipos de memória (On-Demand=RAG, Working=context window, Episodic=histórico persistente,
  # Semantic=Knowledge Graph) cross-referenciados aos concepts já existentes onde já havia
  # overlap; definição de Sistema Agêntico vs. LLM puro como diferença de CATEGORIA (preview
  # conceitual do estágio 8 -- Agentes Autônomos -- que nunca tinha tido um concept dedicado).
```

**Também atualizados**: `concepts/engrenagem-invisivel-8-estagios.md` (L1 e L10 marcados 🟡
parcial, não ✅ -- ver decisão abaixo), `patterns/estrutura-modulo-gni-fundamentals.md` (nova
seção "A11: Aula de Encerramento do Módulo -- e a Estrada Pós-Layer-1", documentando os módulos
futuros do curso: Context Engineering M2, RAG M4, Agentes M6, Specs M9, Evals M11),
`concepts/alucinacao-grounding-e-faithfulness.md` (ponteiro cruzado para a equivalência
multi-store ↔ 4 tipos de memória), `index.md` (status "quase completo", 3 key concepts novos, 1
agent usage row, gaps reescritos com a ressalva de parcialidade), `quick-reference.md` (tabela
de 3 limitações/4 memórias, 2 decision rows + 1 pitfall novos), `.claude/kb/_index.yaml`
(concept registrado, source, changelog detalhado), `mapa-mental/data/llm-internals.json` (9 nós
novos no ramo da A11, roteiro do nó 22 atualizado, gaps 51 e 57 reescritos para refletir
resolução parcial em vez de totalmente abertos).

## ⚠️ Decisão importante: L10 e L1 marcados 🟡 PARCIAL, não ✅

A tentação seria marcar L10 ("tooling, looping autônomo, agentes") como resolvido, já que a A11
finalmente fala de agentes depois de 10 aulas sem tocar no assunto. **Não fiz isso.** A aula
define o **conceito** (LLM puro vs. sistema agêntico, o que é cada peça) mas a própria
`resumo_denso` do JSON-fonte situa a mecânica prática (Tools, loop, estado, observabilidade) no
**Módulo 6 (Agentes)** do curso -- um módulo futuro, fora do Layer 1. Resolver a definição não é
o mesmo que resolver a implementação. Mesma lógica para L1: a A11 menciona o paper "Attention is
All You Need" numa frase, não a história completa (Turing, pré-Transformer) que o roteiro
original da A0 prometia.

## Suposições / [REVISAR]

- Nenhuma suposição de interpretação de termo ambíguo nesta aula -- a transcrição é clara.
- **Pressuposto que módulos futuros do curso (M2/M4/M6/M9/M11) vão gerar domínios de KB
  próprios** quando processados, em vez de continuarem estendendo `llm-internals/` -- baseei
  isso no mesmo critério que já distingue `llm-internals/` (mecânica interna) de `genai/`
  (arquitetura de aplicação), registrado no próprio `index.md` deste domínio. É uma previsão
  razoável, não uma certeza -- a decisão real será tomada quando essas aulas chegarem.
- Nenhum arquivo do ShopAgent foi tocado.
