# LLM Internals Quick Reference

> Fast lookup tables. For full explanations, see linked files. Para tabelas numéricas (custo,
> dimensionalidade, parâmetros de geração), ver [quick-reference-parametros.md](quick-reference-parametros.md).
> **MCP Validated:** N/A -- conteúdo do curso, não de uma tecnologia externa.

## Os 8 Estágios da Engrenagem Invisível

| # | Estágio | Em uma frase |
|---|---------|--------------|
| 1 | Texto Humano | input bruto |
| 2 | Tokenização | texto → tokens (IDs numéricos); PT gasta ~1,5x-2x mais que EN |
| 3 | Embeddings | token → vetor com significado/peso semântico, aprendido (não hash) |
| 4 | Algoritmo de Atenção | o CORAÇÃO -- self-attention + multi-head, pondera a relação entre todos os tokens, em paralelo |
| 5 | Context Window | a "memória de trabalho" (4K a 2M tokens) -- Lost in the Middle, Needle in a Haystack |
| 6 | Geração / Config. de Saída | não-determinístico por design; temperatura, Top-K/Top-P, modo de saída; Reasoning Models pensam antes de responder |
| 7 | Produtização | LLM cru → produto (ChatGPT, Claude, Gemini) |
| 8 | Agentes Autônomos | loop recursivo: quebra tarefa, interage, decide -- nível 4-5 da escada de maturidade |

## 3 Limitações do LLM Puro / 4 Tipos de Memória

| Limitação | Resolve com | Tipo de memória | O que guarda |
|---|---|---|---|
| Knowledge Cutoff | RAG + Tools | On-Demand | Busca externa ativa (RAG) |
| Cegueira (sem internet/API/disco) | Tools | Working | O turno atual / context window |
| Amnésia (stateless) | Camadas de memória | Episodic | Histórico persistente, escopo de usuário |
| -- | -- | Semantic | Conhecimento estável, Knowledge Graph |

## Decision Matrix

| Use Case | Choose |
|----------|--------|
| RAG retornando lixo | Percorrer os 8 estágios como checklist -- raramente é "o RAG que é ruim" de forma vaga |
| "RAG" que só injeta documentos no prompt | Não é RAG -- é Context Stuffing/In-Context Learning; falta indexação + embeddings + banco vetorial |
| Resultado de RAG ignora sinônimo/ordem | Checar se é hash em vez de embedding, ou se falta vetor posicional/ordem no pipeline |
| Modelo não resolve referência pronominal/relação distante | Investigar self-attention -- se o contexto não tem a info necessária na mesma chamada, não há o que atender |
| Modelo ignora fato que estava no prompt longo | Checar se a informação está no MEIO do contexto (Lost in the Middle) -- mover para início/fim |
| Mesma chamada de API deu respostas diferentes | Esperado -- não-determinismo por design (amostragem + paralelismo GPU + dynamic batching) |
| Preciso de saída previsível (SQL, extração, classificação) | Temperatura baixa (0-0,5) + Top-P 0,9 -- ver quick-reference-parametros.md |
| Preciso de saída criativa (copy, brainstorming) | Temperatura alta (1,3-1,4) -- ver quick-reference-parametros.md |
| Saída precisa alimentar um pipeline/sistema downstream | JSON Mode, não freeform -- sempre parseável, mais barato |
| Saída rotulada só como "alucinou" | Checar grounding (tem RAG/fonte real?) e faithfulness (o modelo foi fiel ao contexto?) -- não aceitar "alucinou" como explicação final |
| Tarefa exige raciocínio multi-step (matemática, código, debugging, planejamento) | Habilitar Reasoning/Extended Thinking -- troca latência por acurácia |
| Chat casual, copy, sumarização rápida, endpoint com SLA de segundos | NÃO habilitar Reasoning -- o custo de latência (~14x) não compensa |
| Modelo com Extended Thinking ainda alucinou | Esperado -- reasoning não ataca a causa raiz (falta de grounding/faithfulness) |
| Valor numérico de um LLM é consistente, mas o texto ao redor varia | Normal -- número provavelmente vem de um Ledger (exato); texto é geração probabilística |
| Preciso testar a robustez de um modelo contra viés antes de produção | Prompt adversarial: inserir premissa falsa e ver se o modelo aceita ou corrige |
| Solução "esquece" tudo entre sessões | Amnésia esperada em LLM puro -- implementar Episodic Memory (histórico) e/ou Semantic Memory (conhecimento estável) |
| Esperar que uma solução construída do zero tenha memória/tools "de graça" | Não tem -- ChatGPT/Claude resolvem isso "por debaixo dos panos"; em build próprio, cada camada é trabalho seu |
| Escrever prompt de sistema / spec de produção | Inglês, por custo de tokens -- ver tokenizacao-e-economia-de-tokens.md |

## Common Pitfalls

| Don't | Do |
|-------|-----|
| Tratar o LLM como caixa preta ("imputo, não saiu bom, deve ser o prompt") | Ver como sistema de engenharia: identificar o estágio exato do problema |
| Achar que Transformer processa tokens em sequência (como RNN) | Self-attention processa TODOS os tokens em paralelo -- por isso GPU, não CPU |
| Confundir embedding com hash | Embedding é aprendido e tem geometria (similaridade); hash não |
| Assumir que relações semânticas de um modelo de embedding são universais | A geometria reflete o corpus de treino -- validar empiricamente para o seu domínio |
| Achar que LLM é determinístico (mesma entrada = mesma saída) | É estatístico por design -- testar com tolerância semântica, não comparação byte-a-byte |
| Usar a config default do provedor pra tudo | Ajustar temperatura/Top-P/modo de saída ao caso de uso -- ver quick-reference-parametros.md |
| Rotular saída ruim como "alucinação" sem investigar causa raiz | Perguntar: falta grounding? config errada? retrieval ruim? qual estágio? |
| Achar que RAG (grounding) sozinho elimina alucinação | Validar também faithfulness -- o modelo pode contradizer/distorcer o contexto certo (guardrails, evals, rules) |
| Habilitar Reasoning "por padrão" em todo endpoint | Ligar só quando a tarefa exige raciocínio multi-step -- senão é latência/custo sem ganho |
| Inserir afirmação não verificada no prompt como se fosse fato | Verificar a premissa antes -- modelos antigos aceitam e reforçam, nem todo modelo novo corrige |
| Confiar no "ranking geral" de um modelo sem testar | Testar com prompt adversarial do seu próprio domínio -- robustez varia por caso de uso |
| Achar que "LLM puro" e "sistema agêntico" são a mesma coisa com mais features | São categorias diferentes -- função estática (stateless) vs. organismo (memória+tools+estado+loop) |

## Related Documentation

Navegação completa: [`index.md`](index.md). Tabelas numéricas de custo, dimensionalidade e
parâmetros de geração: [`quick-reference-parametros.md`](quick-reference-parametros.md).
