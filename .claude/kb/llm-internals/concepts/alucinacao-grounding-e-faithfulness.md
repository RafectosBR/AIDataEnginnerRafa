# Alucinação, Grounding e Faithfulness

> **Purpose**: Por que LLMs alucinam mesmo quando "pensam" antes de responder, e os dois níveis
> de mitigação -- grounding (dar fatos reais) e faithfulness (garantir que o modelo seja fiel a
> esses fatos) -- que resolvem causas diferentes do mesmo problema.
> **Confidence**: 0.90 -- aula A9 "Pensam, Erram e Competem: O Mapa dos LLMs" + aula A10
> "Quebrando o LLM: Alucinação e Seu Ranking" (arquitetura multi-store por trás do grounding
> moderno). A implementação prática de guardrails/evals/rules para faithfulness fica para aulas
> futuras (gap explícito).
> **MCP Validated**: N/A -- ver nota em `../index.md`.

## Por Que o LLM Alucina: Ele é um Preditor de Token

O LLM não "sabe" fatos -- ele atribui probabilidade ao próximo token dado o contexto. Quando a
probabilidade da resposta correta é baixa, ele **pesca na cauda da distribuição**: seleciona
tokens pouco prováveis e produz uma afirmação confiante e errada.

> "É a mesma coisa como nós, seres humanos: quando não sabemos de algo, uma forma é falar 'não
> sei'. É muito difícil escutar isso de um LLM -- você vai escutar 'ah, eu acho que é isso'."

Isso conecta diretamente com temperatura/Top-K/Top-P (ver
[Não-Determinismo e Amostragem](nao-determinismo-e-amostragem.md)): quanto mais a configuração
permite explorar a cauda, maior o risco de alucinação -- mas o problema de fundo não é a
configuração, é a **ausência de uma âncora factual**.

## Grounding: a Primeira Camada de Mitigação

Grounding é "pousar" o modelo em fatos reais e verificáveis antes de gerar a resposta. A forma
mais comum é **RAG** (Retrieval Augmented Generation): recuperar informação de uma base externa
e injetá-la no prompt (ver
[Embeddings, Similaridade e RAG](embeddings-similaridade-e-rag.md) para o mecanismo, e KB
`genai`: [RAG Architecture](../../genai/concepts/rag-architecture.md) para a arquitetura de
produção). Sem grounding, o modelo depende só do seu conhecimento paramétrico -- congelado no
tempo e propenso a alucinação.

## Grounding Moderno é Multi-Store, Não Só RAG/Vector DB

Modelos mais antigos dependiam quase inteiramente de RAG sobre um Vector Database (~90%, por
estimativa da aula A10) -- o que explica alucinação de **valores exatos**: busca por
similaridade semântica não garante precisão numérica. LLMs modernos combinam **três tipos de
store**, cada um para um propósito:

| Store | Guarda | Resolve |
|---|---|---|
| **Ledger** | Valores transacionais exatos (receita, métricas financeiras) | Alucinação de números -- a resposta vem de um registro, não de geração probabilística |
| **Grafos** | Relações entre entidades (conhecimento referencial) | Perguntas relacionais/contextuais que busca por similaridade sozinha não resolve bem |
| **Vector Database** | Embeddings para busca semântica | Recuperação por significado, não por valor exato (ver [Embeddings, Similaridade e RAG](embeddings-similaridade-e-rag.md)) |

**Teste empírico (aula A10)**: perguntar a mesma métrica factual (receita de uma empresa num
trimestre) em 3 chats independentes -- os **valores numéricos** saem idênticos entre execuções
(prováveis vindos de um Ledger), mas o **texto ao redor** desses valores varia (geração
probabilística normal, ver [Não-Determinismo e Amostragem](nao-determinismo-e-amostragem.md)).
Isso é uma forma concreta de testar se um sistema tem grounding real em dados exatos ou está
apenas "parecendo" consistente.

> Erro comum: assumir que todo valor vindo de um LLM é igualmente instável. Se o número se
> repete entre execuções mas o texto varia, é sinal de Ledger por trás; se o número também
> varia, não há grounding exato -- é pura geração.

## Faithfulness: a Segunda Camada -- e a Mais Negligenciada

> "Quando você está pensando em LLM nível Enterprise, você não está pensando só em grounding.
> Você está pensando em como garantir Faithfulness."

**Grounding correto não é suficiente.** Mesmo com o RAG retornando o documento certo e o prompt
contendo o contexto correto, o modelo pode **contradizer, ignorar ou distorcer** esse conteúdo:

```markdown
- Sumarização que adiciona um fato que não está no texto original
- Tradução que altera uma nuance crucial
- Resposta que contradiz diretamente o documento recuperado
```

Esse é o erro **mais perigoso**, porque o usuário confia no sistema exatamente *porque* o
grounding foi feito -- a falha é invisível até alguém verificar o output contra a fonte. Em
nível Enterprise, faithfulness se garante com **guardrails, evals e rules** (implementação
prática ainda não detalhada no módulo -- gap explícito, ver `../index.md`).

## Reasoning Não É Mitigação de Alucinação

> "O Chat GPT, o Claude pensa, e mesmo assim todos alucinam."

Ver [Reasoning Models e Chain of Thought](reasoning-models-e-chain-of-thought.md): o fator de
"pensar extra" melhora qualidade lógica, mas não ataca a causa raiz (falta de grounding e de
faithfulness). Um modelo com Extended Thinking habilitado alucina do mesmo jeito se não tiver
uma âncora factual.

## Common Mistakes

### Wrong

Achar que fazer RAG (grounding) "resolve" alucinação por completo; medir sucesso de um sistema
RAG só verificando se o documento certo foi recuperado, sem checar se a resposta final é fiel a
ele; assumir que um Reasoning Model é mais confiável por padrão.

### Correct

Tratar grounding e faithfulness como duas camadas distintas e necessárias: grounding garante que
a informação certa chegou ao contexto; faithfulness garante que o modelo não distorceu essa
informação ao gerar a resposta. Validar as duas, não só a primeira.

## Related

- [Reasoning Models e Chain of Thought](reasoning-models-e-chain-of-thought.md) -- por que
  reasoning não substitui grounding/faithfulness
- [Não-Determinismo e Amostragem](nao-determinismo-e-amostragem.md) -- a mecânica da "cauda da
  distribuição" por trás da alucinação
- [Embeddings, Similaridade e RAG](embeddings-similaridade-e-rag.md) -- o mecanismo de RAG usado
  para grounding
- [Maturidade de Projetos com LLM](../patterns/maturidade-de-projetos-llm.md) -- onde grounding
  (nível 3) e faithfulness (nível 4-5, Enterprise) se encaixam na evolução de um projeto
- [Prompt Adversarial, Viés de Premissa e Ranking de Modelos](prompt-adversarial-e-ranking-de-modelos.md) --
  como induzir alucinação deliberadamente e como gerações de modelo diferem na robustez
- [Limitações Fundamentais e os 4 Tipos de Memória](limitacoes-fundamentais-e-memoria.md) --
  Knowledge Cutoff é a limitação que o grounding resolve; Ledger/Grafos aqui = On-Demand/Semantic
  Memory vistos do ângulo de produto
