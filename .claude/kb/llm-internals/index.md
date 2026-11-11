# LLM Internals Knowledge Base

> **Purpose**: Mecânica interna de um LLM -- o pipeline de 8 estágios do texto humano a agentes
> autônomos (tokenização, embeddings, atenção, context window, geração, produtização). Fonte:
> módulo "Fundamentos de GenAI" (GNI Fundamentals), Layer 1 da Formação AI Data Engineer.
> **MCP Validated**: N/A -- conteúdo de curso (mental models sobre arquitetura de LLM já
> publicada/consolidada), não documentação de tecnologia externa validada nesta passada.
> **Scope**: `portable` -- conhecimento técnico geral sobre LLMs, reaplicável em qualquer
> projeto, não amarrado ao ShopAgent.
> **Status**: 🚧 Quase completo -- aulas A0 e A2-A11 processadas (módulo GNI Fundamentals
> encerrado pela própria A11, "O Mapa Completo"). L2-L9 resolvidos por completo. L1 (história) e
> L10 (tooling/agentes) resolvidos PARCIALMENTE pela A11 (menção ao paper fundador + definição
> conceitual de sistema agêntico) -- a mecânica de ambos fica para módulos futuros do curso,
> fora do Layer 1 (ver `patterns/estrutura-modulo-gni-fundamentals.md` > "A11: Aula de
> Encerramento").

## Relação com outros domínios de KB

| Domínio | Diferença |
|---------|-----------|
| `genai/` | Padrões de **arquitetura de aplicação** (RAG pipeline, multi-agent, chatbot) -- o "como construir em cima". MCP-validado contra doc externa. |
| `prompt-engineering/` | Técnicas de **prompt** (CoT, few-shot, formatação) -- o "como escrever o prompt". |
| `llm-internals/` (este) | **Mecânica interna** do LLM -- o "o que acontece por dentro" que explica por que as técnicas acima funcionam ou falham. |
| `mindset/` | A identidade AI Native Engineer e os modelos mentais -- este domínio é a aplicação técnica desse mindset aos internals do LLM. |

## Quick Navigation

### Concepts (< 150 lines each)

| File | Purpose |
|------|---------|
| [concepts/engrenagem-invisivel-8-estagios.md](concepts/engrenagem-invisivel-8-estagios.md) | O modelo mental central: os 8 estágios do pipeline, de texto humano a agentes autônomos |
| [concepts/tokenizacao-e-economia-de-tokens.md](concepts/tokenizacao-e-economia-de-tokens.md) | Token, algoritmo BPE, custo por API e tabela de custo por idioma |
| [concepts/janela-de-contexto-e-rag-tokens.md](concepts/janela-de-contexto-e-rag-tokens.md) | Context window, context rotten, long dock, e o custo de tokens em cada etapa do RAG |
| [concepts/embeddings-fundamentos.md](concepts/embeddings-fundamentos.md) | O que é um embedding, hash vs embedding, aritmética vetorial, vetor posicional, evolução histórica |
| [concepts/embeddings-similaridade-e-rag.md](concepts/embeddings-similaridade-e-rag.md) | RAG vs Context Stuffing, fluxo completo via similaridade de cosseno, trade-off de dimensionalidade |
| [concepts/self-attention-e-multi-head.md](concepts/self-attention-e-multi-head.md) | Self-attention, Query/Key/Value, multi-head attention, por que GPU e paralelismo importam |
| [concepts/nao-determinismo-e-amostragem.md](concepts/nao-determinismo-e-amostragem.md) | Os 3 fatores de não-determinismo, temperatura, Top-K/Top-P, "determinismo é aspiração" |
| [concepts/reasoning-models-e-chain-of-thought.md](concepts/reasoning-models-e-chain-of-thought.md) | Reasoning Models, Chain of Thought embedado, Extended Thinking, trade-off latência vs. qualidade |
| [concepts/alucinacao-grounding-e-faithfulness.md](concepts/alucinacao-grounding-e-faithfulness.md) | Por que LLMs alucinam, grounding (RAG) vs. faithfulness, arquitetura multi-store (Ledger/Grafos/Vector DB) |
| [concepts/prompt-adversarial-e-ranking-de-modelos.md](concepts/prompt-adversarial-e-ranking-de-modelos.md) | Forçar alucinação com premissa falsa, e como gerações de modelo diferem em robustez |
| [concepts/limitacoes-fundamentais-e-memoria.md](concepts/limitacoes-fundamentais-e-memoria.md) | As 3 limitações de um LLM puro (cutoff/cegueira/amnésia), os 4 tipos de memória, LLM puro vs. sistema agêntico |

### Patterns (< 200 lines each)

| File | Purpose |
|------|---------|
| [patterns/estrutura-modulo-gni-fundamentals.md](patterns/estrutura-modulo-gni-fundamentals.md) | Como o módulo é organizado (3 chunks) + roteiro L1-L10 para rastrear proveniência |
| [patterns/tokenomics-calculo-de-custo.md](patterns/tokenomics-calculo-de-custo.md) | Playbook: medir tokens com ferramenta, fórmula de custo em escala, checklist de otimização em camadas |
| [patterns/debug-embeddings-tensorflow-projector.md](patterns/debug-embeddings-tensorflow-projector.md) | Playbook: inspecionar geometria de embeddings visualmente para depurar um RAG |
| [patterns/gestao-de-contexto-5-regras.md](patterns/gestao-de-contexto-5-regras.md) | Playbook: token budget, posição (Lost in the Middle), RAG vs Long Context, streaming, caching |
| [patterns/parametros-de-geracao-cheat-sheet.md](patterns/parametros-de-geracao-cheat-sheet.md) | Cheat sheet: temperatura/Top-P por caso de uso (A7 vs A8), Max Tokens, penalties, reasoning effort, modo de saída, gotchas de vendor |
| [patterns/maturidade-de-projetos-llm.md](patterns/maturidade-de-projetos-llm.md) | Os 5 níveis de maturidade de um projeto LLM + API fechada vs. open weight vs. multimodal nativo |

---

## Quick Reference

- [quick-reference.md](quick-reference.md) - Core: 8 estágios, decision matrix, pitfalls
- [quick-reference-parametros.md](quick-reference-parametros.md) - Números: custo, dimensionalidade, janelas de contexto, parâmetros de geração

---

## Key Concepts

| Concept | Description |
|---------|-------------|
| **Engrenagem Invisível** | 8 estágios universais de qualquer LLM (ChatGPT, Grok, Opus, Haiku, DeepSeek) |
| **LLM como sistema de engenharia, não oráculo** | reframe central: debugável, otimizável, previsível -- não misterioso |
| **Tokens como moeda** | "o coração de qualquer empresa vai ser token, economia de token" |
| **PT vs EN: 3x o custo** | prompt em português gasta ~3x mais tokens que o equivalente em inglês |
| **BPE (Byte-Pair Encoding)** | algoritmo que monta o vocabulário do tokenizer: bytes → funde pares frequentes → congela tabela fixa |
| **Custo por idioma** | EN 1x, ES 1,2x, PT 1,5x-2x, Hindi 3x-5x, Tailandês 5x-10x (aula A2) |
| **Context Rotten** | janela de contexto saturada com tokens irrelevantes degrada a qualidade da resposta |
| **RAG custa tokens em cada etapa** | chunking, recall, re-ranking e geração -- não só a resposta final |
| **JSON/SQL são densos (~0,3 token/char)** | mas recomendados -- o determinismo compensa o custo extra (aula A3) |
| **Fórmula de custo em escala** | volume × tokens/item × preço/milhão × dias × multiplicador anual (aula A3) |
| **Tokenizer evolui por versão do modelo** | mesmo termo pode custar menos tokens em modelo mais novo, não só trocando idioma (aula A3) |
| **Embedding ≠ Hash** | embedding é aprendido e tem geometria; hash é determinístico e não tem significado (aula A4) |
| **`rei - homem + mulher = rainha`** | aritmética vetorial prova que embeddings capturam relações, não só palavras isoladas (Word2Vec/Mikolov) |
| **Vetor posicional** | é somado ao embedding de significado para codificar ordem -- sem ele, "A morde B" = "B morde A" |
| **RAG ≠ Context Stuffing** | RAG exige indexação + embeddings + banco vetorial + busca por similaridade; jogar documentos no prompt não é RAG |
| **Dimensionalidade de embedding: 1536 é o sweet spot** | 256=rápido/barato/~65% precisão; 1536=padrão/~85%; 3072=6x custo, hiper qualidade (aula A4) |
| **A geometria do embedding reflete o treino, não é universal** | "Python" vira vizinho de script/Perl/Java por viés de corpus, não por lógica -- trocar de modelo muda os vizinhos |
| **Self-Attention** | cada token pergunta a todos os outros quanto cada um importa para o seu significado -- resolve referência pronominal e relações de longo alcance |
| **Query, Key, Value** | a implementação prática da atenção -- Query compara com Key de todos, softmax vira % e pondera a média dos Value (aula A6) |
| **Multi-Head Attention** | várias "cabeças" de atenção em paralelo, cada uma especializada numa relação -- GPT-3 tem 96 cabeças e 96 layers |
| **Paralelismo = por que GPU, não CPU** | self-attention processa todos os tokens de uma vez; RNNs processavam serial e esqueciam o passado |
| **Lost in the Middle** | informação no MEIO de um contexto longo tem até 40% menos chance de ser recuperada -- em qualquer LLM. Posicionar fatos críticos no início/fim |
| **Needle in a Haystack** | benchmark que testa se o modelo acha uma informação específica num contexto longo -- contexto grande não garante recuperação |
| **5 regras de gestão de contexto** | Token Budget, Posição, RAG vs Long Context (produção = RAG), Streaming, Caching (aula A6) |
| **3 fatores de não-determinismo** | Amostragem (sorteio probabilístico), Paralelismo em GPU (soma de floats não associativa), Dynamic Batching (aula A7) |
| **"Isso não é bug, é feature"** | a variabilidade do LLM é por design -- temperatura/Top-P/Top-K são os dials que a controlam |
| **Temperatura por caso de uso** | extração/SQL = 0,5; uso geral = 0,7 (default); copy criativa = 1,3-1,4 (aula A7) |
| **Top-P 0,9 é o default da indústria** | adapta-se à forma da curva de probabilidade; Top-K ignora a forma |
| **Determinismo é aspiração, não garantia** | testes byte-a-byte e evals por string literal geram falsos positivos -- usar tolerância semântica |
| **JSON Mode para pipelines** | mais rápido, mais barato e sempre parseável -- streaming é para chat, batch é para ETL (aula A7) |
| **Configs não são portáveis entre vendors** | Claude ~30% mais conservador que ChatGPT na mesma temperatura -- calibrar modelo por modelo (aula A8) |
| **Gotcha: reasoning high + JSON Mode** | observado na A8 -- o modelo gasta muito mais thinking time e não entrega o JSON; testar antes de produção |
| **Reasoning Model** | troca latência por qualidade em lógica/código/matemática -- gera Chain of Thought embedado antes da resposta final (aula A9) |
| **Reasoning não elimina alucinação** | "Claude e ChatGPT pensam, e mesmo assim todos alucinam" -- a causa raiz é falta de grounding/faithfulness, não falta de reasoning |
| **Grounding vs. Faithfulness** | grounding = dar fatos reais (RAG); faithfulness = garantir que o modelo não distorça esses fatos -- grounding correto NÃO garante faithfulness |
| **5 níveis de maturidade de projeto LLM** | Básico → Prompt Engineering → RAG → Agentes → Sistemas Autônomos (fronteira 2026) |
| **Arquitetura multi-store** | Ledger (valores exatos) + Grafos (relações) + Vector DB (busca semântica) -- modelos antigos usavam ~90% só RAG/Vector DB (aula A10) |
| **Ranking de modelos via prompt adversarial** | inserir premissa falsa no prompt revela robustez real: modelo antigo reforça a mentira, modelo novo corrige a premissa antes de responder |
| **O fator decisivo é quem escreve o prompt** | "o fator principal da diferença é você" -- fundamentos técnicos funcionam como guardrail humano contra viés de premissa (aula A10) |
| **3 limitações de um LLM puro** | Knowledge Cutoff (RAG/Tools), Cegueira (Tools), Amnésia (Memória) -- "por debaixo dos panos" o ChatGPT já resolve as 3 (aula A11) |
| **4 tipos de memória** | On-Demand (RAG), Working (context window), Episodic (histórico persistente), Semantic (Knowledge Graph) -- humano tem as 4, LLM puro tem zero |
| **LLM puro ≠ Sistema Agêntico** | diferença de categoria, não de grau -- função estática (input→output) vs. organismo vivo (LLM+memória+tools+estado+loop+observabilidade) |

---

## Learning Path

| Level | Files |
|-------|-------|
| **Beginner** | concepts/engrenagem-invisivel-8-estagios.md |
| **Intermediate** | concepts/tokenizacao-e-economia-de-tokens.md, concepts/janela-de-contexto-e-rag-tokens.md, patterns/estrutura-modulo-gni-fundamentals.md, patterns/tokenomics-calculo-de-custo.md |
| **Advanced** | concepts/embeddings-fundamentos.md, concepts/embeddings-similaridade-e-rag.md, concepts/self-attention-e-multi-head.md, concepts/nao-determinismo-e-amostragem.md, concepts/reasoning-models-e-chain-of-thought.md, concepts/alucinacao-grounding-e-faithfulness.md, concepts/prompt-adversarial-e-ranking-de-modelos.md, concepts/limitacoes-fundamentais-e-memoria.md, patterns/debug-embeddings-tensorflow-projector.md, patterns/gestao-de-contexto-5-regras.md, patterns/parametros-de-geracao-cheat-sheet.md, patterns/maturidade-de-projetos-llm.md |

---

## Agent Usage

| Agent | Primary Files | Use Case |
|-------|---------------|----------|
| llm-specialist | concepts/engrenagem-invisivel-8-estagios.md | Diagnosticar em qual estágio do pipeline um problema (custo, qualidade, alucinação) nasce |
| ai-prompt-specialist | concepts/tokenizacao-e-economia-de-tokens.md | Decidir idioma de specs/prompts de sistema por custo de tokens |
| genai-architect | concepts/janela-de-contexto-e-rag-tokens.md | Decidir chunking agressivo vs. long dock e orçar o pipeline RAG ponta a ponta |
| genai-architect | patterns/estrutura-modulo-gni-fundamentals.md | Rastrear que aula futura aprofunda qual estágio ao planejar quando revisitar este domínio |
| ai-data-engineer | patterns/tokenomics-calculo-de-custo.md | Projetar orçamento de tokens em escala antes de colocar um pipeline de LLM em produção |
| genai-architect | concepts/embeddings-similaridade-e-rag.md | Escolher dimensionalidade de embedding e calibrar threshold de similaridade ao desenhar um RAG |
| llm-specialist | concepts/embeddings-fundamentos.md | Explicar por que um RAG "não entende sinônimos" ou por que a ordem das palavras mudou o resultado |
| genai-architect | patterns/debug-embeddings-tensorflow-projector.md | Validar empiricamente se o modelo de embedding escolhido entende o vocabulário do domínio antes de ir para produção |
| llm-specialist | concepts/self-attention-e-multi-head.md | Explicar por que o modelo resolveu (ou não) uma referência pronominal, ou por que GPU é necessária |
| ai-data-engineer | patterns/gestao-de-contexto-5-regras.md | Diagnosticar custo alto, latência, ou informação ignorada num pipeline de LLM em produção |
| llm-specialist | concepts/nao-determinismo-e-amostragem.md | Explicar por que a mesma chamada de API deu respostas diferentes, e projetar evals com tolerância semântica |
| ai-prompt-specialist | patterns/parametros-de-geracao-cheat-sheet.md | Escolher temperatura/Top-P/modo de saída certos para um caso de uso (extração vs. criativo vs. pipeline) |
| llm-specialist | concepts/reasoning-models-e-chain-of-thought.md | Decidir se um endpoint justifica o custo de latência do Extended Thinking |
| genai-architect | concepts/alucinacao-grounding-e-faithfulness.md | Diagnosticar alucinação distinguindo problema de grounding (RAG) de problema de faithfulness |
| the-planner | patterns/maturidade-de-projetos-llm.md | Situar um projeto na escada de 5 níveis e escolher entre API fechada, open weight ou multimodal |
| ai-prompt-specialist | concepts/prompt-adversarial-e-ranking-de-modelos.md | Testar robustez de um modelo-alvo contra viés de premissa antes de confiar nele em produção |
| genai-architect | concepts/limitacoes-fundamentais-e-memoria.md | Decidir qual camada de memória (On-Demand/Working/Episodic/Semantic) uma solução enterprise precisa construir |

---

## Gaps / Open Questions (do material original)

**Resolvido**: L2/L3 pelas aulas A2+A3 (token/BPE/custo -- `concepts/tokenizacao-e-economia-de-tokens.md`,
`concepts/janela-de-contexto-e-rag-tokens.md`, `patterns/tokenomics-calculo-de-custo.md`);
L4-L5 pelas aulas A4+A5 (embeddings/RAG + visualização -- `concepts/embeddings-fundamentos.md`,
`concepts/embeddings-similaridade-e-rag.md`, `patterns/debug-embeddings-tensorflow-projector.md`);
L6 pela aula A6 (self-attention/multi-head -- `concepts/self-attention-e-multi-head.md`); L7
pela aula A6 (retrieval/Lost in the Middle -- `concepts/janela-de-contexto-e-rag-tokens.md`,
`patterns/gestao-de-contexto-5-regras.md`) + aula A7 (temperatura/amostragem --
`concepts/nao-determinismo-e-amostragem.md`); L8 pela aula A7 (cheat sheet de parâmetros --
`patterns/parametros-de-geracao-cheat-sheet.md`).

**Resolvido**: L9 por completo pelas aulas A9+A10 -- Reasoning Models/Chain of
Thought/Extended Thinking/Adaptive Thinking, grounding vs. faithfulness (com a arquitetura
multi-store Ledger/Grafos/Vector DB por trás do grounding moderno), e "forçar/ranquear
alucinação deliberadamente" via prompt adversarial -- ver
`concepts/reasoning-models-e-chain-of-thought.md`, `concepts/alucinacao-grounding-e-faithfulness.md`,
`concepts/prompt-adversarial-e-ranking-de-modelos.md` e `patterns/maturidade-de-projetos-llm.md`.
**Ressalva**: o exemplo específico de "alucinação de futebol" citado na aula A0 não foi
retomado literalmente pela A10 (que demonstra com banco de dados e métricas financeiras) -- a
*técnica* de forçar/ranquear alucinação está resolvida, mas esse exemplo pontual nunca foi
explicado.

**Resolvido PARCIALMENTE pela aula A11** ("O Mapa Completo: De Texto a Agentes", a aula de
encerramento do módulo): L10 ganhou a definição conceitual de sistema agêntico (LLM + memória +
tools + estado + loop + observabilidade, vs. LLM puro como função estática) e os 3
fatores/4 tipos de memória que o sustentam -- ver `concepts/limitacoes-fundamentais-e-memoria.md`.
L1 ganhou uma única menção ao paper "Attention is All You Need" como origem do Transformer.
**Nenhum dos dois está resolvido por completo**: a mecânica de Tools/loop de agente (L10) e a
história completa pré-Transformer (L1, Turing etc.) ficam para módulos futuros do curso --
Módulo 6 (Agentes) resolve L10 na prática; L1 continua sem aula dedicada identificada.

A A11 também revelou o roteiro de módulos do curso **após** este módulo de fundamentos --
Context Engineering (M2), RAG (M4), Agentes (M6), Specs (M9), Evals (M11) -- ver
`patterns/estrutura-modulo-gni-fundamentals.md` > "A11: Aula de Encerramento" para a nota
completa sobre o que isso significa para o futuro deste domínio.

Perguntas que continuam explicitamente abertas (não devem ser inventadas antes das aulas
correspondentes, sejam elas deste módulo ou de módulos futuros do curso):

- O que é KB (knowledge base) e quais documentos "mudaram o landscape" mencionados no contexto
  da aula L1 (Turing ao Transformer)? A história completa pré-Transformer continua sem aula
  dedicada identificada.
- Mecânica prática de Tools, loop de decisão e observabilidade de um agente -- prometida para o
  Módulo 6 (Agentes) do curso, fora do Layer 1.
- Como implementar Episodic Memory e Semantic Memory na prática? (A11 define os conceitos, não
  a implementação -- "será aprofundado em módulos futuros")
- Como fazer fine-tuning na prática -- técnicas e ferramentas? (mencionado como habilidade
  central do AI Native Engineer, não detalhado em nenhuma aula até agora)
- Conteúdo completo de PR1/PR4 (as práticas "mão na massa" do módulo)?

Quando as aulas correspondentes (deste módulo ou de módulos futuros) forem processadas,
resolver o gap no arquivo relevante e atualizar `patterns/estrutura-modulo-gni-fundamentals.md`.
