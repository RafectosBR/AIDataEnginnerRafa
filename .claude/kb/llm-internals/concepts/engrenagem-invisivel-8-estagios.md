# A Engrenagem Invisível: os 8 Estágios de um LLM

> **Purpose**: O modelo mental central do módulo GNI Fundamentals -- o pipeline completo que
> sustenta qualquer LLM, do texto humano de entrada a agentes autônomos. Substitui a visão de
> "caixa preta" por uma visão de sistema de engenharia analisável.
> **Confidence**: 0.85 -- aula A0 (overview) nomeia e ordena os 8 estágios; o detalhe técnico de
> cada um é prometido para aulas futuras do módulo (L1-L10), ainda não processadas.
> **MCP Validated**: N/A -- conteúdo de curso (mental model), não documentação de uma tecnologia
> externa validável via Context7/RefTools/Exa nesta passada.

## Overview

Todo LLM -- ChatGPT, Grok, Claude Opus, Claude Haiku, DeepSeek -- segue o mesmo pipeline de 8
estágios, independentemente do fornecedor. Aprender o padrão uma vez permite navegar entre
qualquer modelo sem reaprender do zero.

> "Essa engrenagem, quando você entende cada pedaço dela, vai te dar a informação total de
> realmente ver o LLM como um sistema de engenharia em vez de um oráculo."

## O Padrão

```markdown
## Os 8 Estágios (do Texto Humano a Agentes Autônomos)

1. Texto Humano de Entrada    -- input bruto
2. Tokenização                -- texto quebrado em tokens (IDs numéricos de sub-palavras).
                                  LLMs não "falam" palavras, falam tokens.
3. Embeddings                  -- cada token vira um vetor (tridimensional, na simplificação da
                                  aula) que carrega significado e peso semântico
4. Algoritmo de Atenção        -- o CORAÇÃO do processo. Olha cada token e pondera sua relação
                                  com todos os outros
5. Context Window              -- a "memória" do LLM (128k, 1M, 2M tokens). Tamanho sozinho não
                                  resolve nada sem retrieval e saída de qualidade
6. Geração / Configuração de Saída -- temperatura, amostragem, retrieval no momento de gerar
7. Produtização                -- o LLM cru vira produto (ChatGPT, Claude, Gemini)
8. Agentes Autônomos           -- loop recursivo: quebra tarefas, interage, decide o que fazer
```

## A Virada de Mindset: Engenharia, Não Oráculo

| | Caixa Preta / Oráculo | Sistema de Engenharia |
|---|---|---|
| Ao ver um output ruim | "deu errado", "alucinou", "o prompt deve estar errado" | pergunta em qual dos 8 estágios o problema nasceu |
| Custo | surpresa quando dispara | previsível a partir do entendimento de cada estágio |
| Troca de modelo | recomeça do zero | o padrão de 8 estágios é o mesmo em qualquer LLM |

> "Mesmo profissionais sêniores abordam assim: 'imputo alguma coisa, não sai algo satisfatório,
> beleza, o problema talvez é no meu prompt.'" -- é o sintoma de tratar o LLM como caixa preta.

O ganho prático mais citado: quando um **RAG retorna lixo**, a causa quase sempre está em um dos
8 estágios (tokenização mal feita, embedding de baixa qualidade, atenção diluída, context window
mal aproveitado, configuração de saída errada) -- não é "o RAG que é ruim" de forma vaga.

## Por que Importa

Entender cada estágio dá três capacidades concretas: **saber onde o bug nasce**, **otimizar o
estágio certo** (em vez de mexer em tudo por tentativa e erro) e **prever custos** antes de rodar
em produção. É a diferença entre o AI Native Engineer e quem usa LLM no nível amador.

## Gaps Explícitos (aulas futuras do módulo, ainda não processadas)

Esta aula é a visão panorâmica -- cada estágio recebe aula própria mais adiante no módulo GNI
Fundamentals:

| Estágio / Tema | Aula prometida |
|---|---|
| Turing ao Transformer (história) | 🟡 L1 -- só uma menção ao paper "Attention is All You Need" via A11; a história completa (Turing, pré-Transformer) continua em aberto |
| Tokenização / tokens como moeda | ✅ L2 -- ver [tokenizacao-e-economia-de-tokens.md](tokenizacao-e-economia-de-tokens.md) |
| Custo na prática | ✅ L3 -- ver [janela-de-contexto-e-rag-tokens.md](janela-de-contexto-e-rag-tokens.md) |
| Embeddings + visualização de vetores (TensorFlow) | ✅ L4-L5 -- matemática/mecanismo em [embeddings-fundamentos.md](embeddings-fundamentos.md) e [embeddings-similaridade-e-rag.md](embeddings-similaridade-e-rag.md); visualização TensorFlow em [debug-embeddings-tensorflow-projector.md](../patterns/debug-embeddings-tensorflow-projector.md) |
| Algoritmo de Atenção (a mais longa do módulo, "nunca mais você vai promptar do mesmo jeito") | ✅ L6 -- ver [self-attention-e-multi-head.md](self-attention-e-multi-head.md) |
| Temperatura, amostragem, retrieval na saída | ✅ L7 -- retrieval/RAG em [janela-de-contexto-e-rag-tokens.md](janela-de-contexto-e-rag-tokens.md); temperatura/amostragem em [nao-determinismo-e-amostragem.md](nao-determinismo-e-amostragem.md) |
| Cheat sheets de configuração | ✅ L8 -- ver [parametros-de-geracao-cheat-sheet.md](../patterns/parametros-de-geracao-cheat-sheet.md) |
| Reasoning, alucinação, cenário 2026 | ✅ L9 -- Reasoning Models/CoT/grounding/faithfulness em [reasoning-models-e-chain-of-thought.md](reasoning-models-e-chain-of-thought.md) e [alucinacao-grounding-e-faithfulness.md](alucinacao-grounding-e-faithfulness.md); "forçar/ranquear alucinação" resolvido pela A10 em [prompt-adversarial-e-ranking-de-modelos.md](prompt-adversarial-e-ranking-de-modelos.md) |
| Tooling e loop autônomo de agentes | 🟡 L10 -- definição conceitual (LLM puro vs. sistema agêntico, as 3 limitações, os 4 tipos de memória) via A11, ver [limitacoes-fundamentais-e-memoria.md](limitacoes-fundamentais-e-memoria.md); mecânica de Tools/loop fica para o módulo de Agentes do curso (fora do Layer 1) |

Não inventar profundidade nesses temas até as aulas correspondentes serem processadas -- ver
`../index.md` para os gaps completos.

## Common Mistakes

### Wrong

Rotular qualquer saída ruim como "alucinação" ou "o modelo é ruim" sem investigar em qual dos 8
estágios o problema realmente está.

### Correct

Percorrer os estágios como um checklist de debug: a entrada foi tokenizada como esperado? o
embedding capturou o significado certo? a atenção ponderou os tokens certos? o context window
tinha o retrieval adequado? a configuração de saída (temperatura) era apropriada?

## Related

- [Tokenização e Economia de Tokens](tokenizacao-e-economia-de-tokens.md) -- aprofunda o estágio 2
- [Embeddings: Fundamentos](embeddings-fundamentos.md) -- aprofunda o estágio 3
- [Embeddings, Similaridade e RAG](embeddings-similaridade-e-rag.md) -- aprofunda o estágio 3
  aplicado a RAG
- [Depurar Embeddings com o TensorFlow Embedding Projector](../patterns/debug-embeddings-tensorflow-projector.md) --
  visualização prática do estágio 3
- [Self-Attention e Multi-Head Attention](self-attention-e-multi-head.md) -- aprofunda o
  estágio 4
- [Janela de Contexto, RAG e Custo de Tokens](janela-de-contexto-e-rag-tokens.md) -- aprofunda o
  estágio 5
- [Gestão de Contexto: as 5 Regras Práticas](../patterns/gestao-de-contexto-5-regras.md) --
  aplicação prática dos estágios 4 e 5
- [Não-Determinismo e Amostragem](nao-determinismo-e-amostragem.md) -- aprofunda o estágio 6
- [Parâmetros de Geração: Cheat Sheet](../patterns/parametros-de-geracao-cheat-sheet.md) --
  aplicação prática do estágio 6
- [Reasoning Models e Chain of Thought](reasoning-models-e-chain-of-thought.md) -- transversal
  aos estágios 4-6 (atenção, context window, geração)
- [Alucinação, Grounding e Faithfulness](alucinacao-grounding-e-faithfulness.md) -- por que
  "RAG retorna lixo" quase sempre aponta para um desses dois problemas
- [Maturidade de Projetos com LLM](../patterns/maturidade-de-projetos-llm.md) -- onde um projeto
  está na escada de 5 níveis, e qual tipo de modelo (fechado/open weight/multimodal) escolher
- [Prompt Adversarial, Viés de Premissa e Ranking de Modelos](prompt-adversarial-e-ranking-de-modelos.md) --
  como forçar e medir alucinação deliberadamente, por geração de modelo
- [Limitações Fundamentais e os 4 Tipos de Memória](limitacoes-fundamentais-e-memoria.md) --
  define o estágio 8 (Sistema Agêntico vs. LLM puro) no nível conceitual
- KB `mindset`: [AI Native Engineer](../../mindset/concepts/ai-native-engineer.md) -- a mesma
  identidade profissional, aqui vista pelo ângulo dos mecanismos internos do LLM
- KB `genai`: [RAG Architecture](../../genai/concepts/rag-architecture.md) -- a arquitetura de
  RAG que este modelo mental ajuda a debugar
