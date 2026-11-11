# Limitações Fundamentais de um LLM Puro e os 4 Tipos de Memória

> **Purpose**: Por que um LLM "cru" (sem engenharia em volta) é limitado de três formas
> específicas e nomeáveis, os quatro tipos de memória que resolvem isso, e a diferença de
> natureza entre "LLM puro" e "sistema agêntico" -- não é uma questão de grau, é de categoria.
> **Confidence**: 0.90 -- aula A11 "O Mapa Completo: De Texto a Agentes", aula de encerramento
> do módulo GNI Fundamentals. A implementação técnica de cada tipo de memória, de Tools e de
> loop de agente fica para o módulo futuro do curso dedicado a Agentes (fora do escopo do
> Layer 1) -- gap explícito.
> **MCP Validated**: N/A -- ver nota em `../index.md`.

## As Três Limitações Fundamentais de um LLM Puro

> "Quando você usa ChatGPT/Claude/Gemini, essas funcionalidades estão embutidas 'por debaixo dos
> panos'. Ao construir do zero, é fácil esquecer que o LLM puro é cego, amnésico e congelado no
> tempo."

| Limitação | O que significa | Resolvida com |
|---|---|---|
| **Knowledge Cutoff** | Conhecimento congelado na data de corte do treinamento -- não sabe de nada depois | RAG (dados externos) + Tools (busca ao vivo) |
| **Cegueira** | Sem acesso a internet, APIs, discos -- só o que está no prompt + peso do treino | Tools (function calling / acesso externo) |
| **Amnésia** | Stateless entre sessões -- cada chamada é independente, sem retenção | Camadas de memória (ver abaixo) |

Essas três limitações conectam diretamente com conteúdo já coberto neste domínio: Knowledge
Cutoff e a tentação de "confiar demais" no conhecimento paramétrico do modelo é exatamente o
que [Grounding](alucinacao-grounding-e-faithfulness.md) resolve; Amnésia é o motivo pelo qual
[Context Window](janela-de-contexto-e-rag-tokens.md) existe como conceito -- sem ele, não
haveria nem a "memória de curto prazo" de uma única conversa.

## Os Quatro Tipos de Memória

> "Nós, seres humanos, temos as quatro embutidas dentro de nós. Sistemas frontier (Gemini,
> OpenAI, Anthropic) já têm as quatro. O LLM puro tem zero."

| Tipo | O que guarda | Equivalente já coberto neste domínio |
|---|---|---|
| **On-Demand (RAG)** | Busca ativa em fonte externa quando precisa | [Embeddings, Similaridade e RAG](embeddings-similaridade-e-rag.md) |
| **Working Memory** | O turno atual, o que está na janela de contexto agora | [Janela de Contexto](janela-de-contexto-e-rag-tokens.md) (In-Context Learning) |
| **Episodic Memory** | Histórico persistente, interações passadas, escopo de usuário | Novo -- implementação em módulo futuro |
| **Semantic Memory** | Conhecimento estável de longo prazo, Knowledge Graph | O "Grafos" da [arquitetura multi-store](alucinacao-grounding-e-faithfulness.md) é essa mesma ideia, visto do ângulo de produto em vez de infraestrutura |

**On-Demand e Working Memory já estavam resolvidos** por conceitos existentes deste domínio --
Episodic e Semantic são o que falta para um sistema ter continuidade entre sessões, não só
dentro de uma.

## LLM Puro vs. Sistema Agêntico: Diferença de Categoria, Não de Grau

> "LLM puro é uma função estática: input → output, stateless. Sistema agêntico é um organismo
> vivo: LLM + memória + ferramentas + estado + loop + observabilidade do ambiente."

Isso é a definição conceitual do **estágio 8** (Agentes Autônomos) da [Engrenagem
Invisível](engrenagem-invisivel-8-estagios.md) -- aqui só no nível de "o que é e por que
importa". A mecânica de Tools, loop de decisão e observabilidade na prática fica para o módulo
de Agentes do curso (fora do escopo deste módulo de fundamentos).

## Common Mistakes

### Wrong

Construir uma solução do zero e assumir que ela vai "lembrar", "saber coisas atuais" ou
"executar ações" só porque ChatGPT/Claude fazem isso -- essas capacidades são engenharia
adicional (RAG, Tools, Memória), não propriedades do LLM em si.

### Correct

Para cada uma das três limitações, perguntar explicitamente: "como vou resolver isso nesta
solução?" -- Knowledge Cutoff e dados privados com RAG, ações externas com Tools, continuidade
entre sessões com a camada de memória certa (Working já existe via contexto; Episodic/Semantic
precisam ser construídas).

## Related

- [Alucinação, Grounding e Faithfulness](alucinacao-grounding-e-faithfulness.md) -- Knowledge
  Cutoff é a razão de ser do grounding; a arquitetura multi-store (Ledger/Grafos/Vector DB) é a
  mesma ideia dos 4 tipos de memória vista pelo ângulo de infraestrutura
- [Janela de Contexto, RAG e Custo de Tokens](janela-de-contexto-e-rag-tokens.md) -- Working
  Memory é exatamente o que esse concept já descreve como context window
- [Embeddings, Similaridade e RAG](embeddings-similaridade-e-rag.md) -- o mecanismo por trás da
  memória On-Demand
- [Engrenagem Invisível: os 8 Estágios](engrenagem-invisivel-8-estagios.md) -- Sistema Agêntico
  é o estágio 8, aqui só na definição; mecânica fica para módulo futuro do curso
