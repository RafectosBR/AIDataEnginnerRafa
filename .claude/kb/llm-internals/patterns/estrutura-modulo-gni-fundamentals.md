# Estrutura do Módulo GNI Fundamentals

> **Purpose**: Como o módulo "Fundamentos de GenAI" (GNI Fundamentals, Layer 1) é organizado --
> útil como roteiro de proveniência para saber que aula futura resolve qual gap deste domínio.
> **MCP Validated**: N/A -- estrutura do curso, não de uma tecnologia externa.

## When to Use

- Ao decidir em que ordem consumir as aulas do módulo (pode ser sequencial ou pontual)
- Ao processar uma nova aula deste módulo, para saber onde ela se encaixa e quais gaps resolve
- Ao planejar o próprio aprendizado/onboarding de alguém nesse domínio

## Implementation

O módulo é pensado em **3 grandes chunks simultâneos**, não uma linha única:

```markdown
1. MODULAR -- cada aula é autocontida, com tópico específico.
   Dá pra pular de L3 pra L5 pra L7 e ainda entender cada uma isoladamente.

2. NARRATIVA SEQUENCIAL -- as aulas também se acumulam, construindo o processo mental:
   L1 história -> L2 tokens -> L3 embeddings -> L4 atenção -> L5 geração -> L6 mercado -> ...

3. MÃO NA MASSA -- PR1/PR4 (prática), ferramentas e cheat sheets ligados aos workshops.
```

## O Roteiro do Módulo (conforme anunciado na aula A0)

| # | Tema | Estágio da Engrenagem correspondente |
|---|------|----------------------------------------|
| L1 🟡 | Turing ao Transformer (história dos LLMs) -- só uma menção ao paper "Attention is All You Need" via A11; história completa ainda em aberto | contexto -- precede o estágio 1 |
| L2 ✅ | Token como moeda (vocabulário de tokens) -- ver [tokenizacao-e-economia-de-tokens.md](../concepts/tokenizacao-e-economia-de-tokens.md) | Estágio 2 -- Tokenização |
| L3 ✅ | Custo na prática -- ver [janela-de-contexto-e-rag-tokens.md](../concepts/janela-de-contexto-e-rag-tokens.md) e [tokenomics-calculo-de-custo.md](tokenomics-calculo-de-custo.md) | Estágio 2 -- Tokenização (economia) |
| L4-L5 ✅ | Universo de embeddings -- matemática/RAG via [embeddings-fundamentos.md](../concepts/embeddings-fundamentos.md) e [embeddings-similaridade-e-rag.md](../concepts/embeddings-similaridade-e-rag.md); visualização via [debug-embeddings-tensorflow-projector.md](debug-embeddings-tensorflow-projector.md) | Estágio 3 -- Embeddings |
| L6 ✅ | Algoritmo de atenção ("a mais longa do módulo") -- ver [self-attention-e-multi-head.md](../concepts/self-attention-e-multi-head.md) | Estágio 4 -- Atenção |
| L7 ✅ | Temperatura, custos, amostragem, retrieval -- retrieval/RAG em [janela-de-contexto-e-rag-tokens.md](../concepts/janela-de-contexto-e-rag-tokens.md) e [gestao-de-contexto-5-regras.md](gestao-de-contexto-5-regras.md); temperatura/amostragem em [nao-determinismo-e-amostragem.md](../concepts/nao-determinismo-e-amostragem.md) | Estágios 5-6 -- Context Window / Saída |
| L8 ✅ | Cheat sheets e configurações -- ver [parametros-de-geracao-cheat-sheet.md](parametros-de-geracao-cheat-sheet.md) | Estágio 6 -- Saída |
| L9 ✅ | Reasoning, alucinação, cenário 2026 -- ver [reasoning-models-e-chain-of-thought.md](../concepts/reasoning-models-e-chain-of-thought.md) e [alucinacao-grounding-e-faithfulness.md](../concepts/alucinacao-grounding-e-faithfulness.md); "forçar/ranquear alucinação" resolvido pela A10 -- ver [prompt-adversarial-e-ranking-de-modelos.md](../concepts/prompt-adversarial-e-ranking-de-modelos.md) | transversal (estágios 4-6) |
| L10 🟡 | Tooling, looping autônomo, agentes -- definição conceitual via A11 ("O Mapa Completo"), ver [limitacoes-fundamentais-e-memoria.md](../concepts/limitacoes-fundamentais-e-memoria.md); mecânica de Tools/loop fica para o módulo de Agentes do curso (fora do Layer 1) | Estágio 8 -- Agentes Autônomos |

Cada linha desta tabela é um item em `../index.md` > Gaps -- ao processar a aula correspondente,
resolver o gap e marcar aqui.

## A11: Aula de Encerramento do Módulo -- e a Estrada Pós-Layer-1

A aula **A11** ("O Mapa Completo: De Texto a Agentes") é a aula de encerramento do módulo GNI
Fundamentals -- consolida o pipeline completo (texto→token→embedding→atenção→geração, todo já
coberto neste domínio) e expõe o roteiro de módulos **futuros do curso**, fora do escopo do
Layer 1:

```markdown
Módulo 2  -- Context Engineering  (aprofunda o estágio 5, já com base em janela-de-contexto-e-rag-tokens.md)
Módulo 4  -- RAG                  (aprofunda embeddings-similaridade-e-rag.md com Vector DB em produção)
Módulo 6  -- Agentes              (resolve o L10 por completo -- Tools, loop, estado na prática)
Módulo 9  -- Specs                (escrever especificação em vez de código -- fora do escopo deste domínio)
Módulo 11 -- Evals                (fecha o gap de "como implementar guardrails/evals/rules" aberto desde a A9)
```

Quando esses módulos forem processados, é provável que nasçam domínios de KB **próprios**
(ex: `rag/`, `agentes/`, `evals/`) em vez de continuarem estendendo `llm-internals/` -- este
domínio documenta a mecânica interna do LLM (`dominio_principal`), não a arquitetura de
aplicação construída em cima dela (isso já é o critério que distingue `llm-internals/` de
`genai/`, ver `../index.md` > Relação com outros domínios).

**Nota de proveniência**: o item L4-L5 (visualização) foi resolvido pela aula **A5** ("Navegando
a Mente do Modelo em 3D"). Esse arquivo havia sido recebido inicialmente sob o nome incorreto
`A6  O Coração do Transformer Atenção e Memória.json` -- corrigido pelo usuário para o nome real
(conteúdo idêntico). O arquivo correto `A6  O Coração do Transformer Atenção e Memória.json` foi
enviado depois, com conteúdo genuinamente sobre self-attention/multi-head attention, e resolveu
o item **L6** por completo.

## Por que Importa

Ajuda a decidir se você quer profundidade pontual (ex: só a aula do algoritmo de atenção, se o
problema do dia é debugar um prompt) ou construir o modelo mental completo em sequência antes de
qualquer prática.

## See Also

- [Engrenagem Invisível: os 8 Estágios](../concepts/engrenagem-invisivel-8-estagios.md)
- [Cálculo de Custo de Tokenomics na Prática](tokenomics-calculo-de-custo.md) -- o playbook que
  resolve o item L3 deste roteiro
- [Gestão de Contexto: as 5 Regras Práticas](gestao-de-contexto-5-regras.md) -- o playbook que
  resolve parte do item L7 deste roteiro
- [Parâmetros de Geração: Cheat Sheet](parametros-de-geracao-cheat-sheet.md) -- o playbook que
  resolve os itens L7 (temperatura/amostragem) e L8 deste roteiro
- [Maturidade de Projetos com LLM](maturidade-de-projetos-llm.md) -- o playbook que resolve
  parte do item L9 deste roteiro (mapa de modelos e níveis de projeto)
- [Prompt Adversarial, Viés de Premissa e Ranking de Modelos](../concepts/prompt-adversarial-e-ranking-de-modelos.md) --
  fecha o item L9 (forçar/ranquear alucinação deliberadamente)
- [Limitações Fundamentais e os 4 Tipos de Memória](../concepts/limitacoes-fundamentais-e-memoria.md) --
  resolve parcialmente o item L10 (definição; mecânica fica para o módulo de Agentes)
- KB `mindset`: [Estrutura da Formação](../../mindset/patterns/estrutura-formacao.md) -- a mesma
  lógica de estrutura, um nível acima (as 4 Camadas da formação inteira)
