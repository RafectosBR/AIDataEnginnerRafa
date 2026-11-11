# Self-Attention e Multi-Head Attention

> **Purpose**: O estágio 4 da [Engrenagem Invisível](engrenagem-invisivel-8-estagios.md) -- o
> mecanismo que resolve referências e relações de longo alcance entre tokens, o porquê do
> paralelismo (e das GPUs), e como múltiplas "cabeças" de atenção capturam múltiplas dimensões
> de significado simultaneamente.
> **Confidence**: 0.90 -- aula A6 "O Coração do Transformer: Atenção e Memória" (o instrutor
> posiciona esta aula como "a mais importante do módulo 1"). Detalhe matemático completo da
> fórmula fica fora de escopo (o próprio instrutor admite simplificar o lado estatístico).
> **MCP Validated**: N/A -- ver nota em `../index.md`.

## Self-Attention: Cada Token Pergunta a Todos os Outros

> "Cada token pergunta a todos os outros, incluindo a si mesmo, quanto cada um deles importa
> para entender o seu próprio significado nesse contexto."

Self-attention é o mecanismo central do Transformer: cada token atribui pesos de importância a
todos os outros tokens da sequência, capturando dependências **independentemente da distância
posicional** entre eles. É isso que permite resolver referência pronominal: em "O gato sentou no
tapete porque **ele** estava cansado", o token "ele" pesa 71% de atenção em "gato" (gênero,
número e contexto semântico combinam) -- é como o cérebro humano faz, "só que com matemática".

## Query, Key, Value -- a Implementação Prática

> Analogia da aula: numa biblioteca, você pergunta "tem algo sobre São Paulo?" (**Query**). O
> bibliotecário consulta as fichas dos livros (**Key**). Você pega o conteúdo dos livros que
> casam com a pergunta (**Value**).

Cada token gera três vetores, via projeção linear do seu embedding:

```markdown
1. EMBEDDING -- representação vetorial do token (ver embeddings-fundamentos.md)
2. PROJEÇÃO -- gera Query (o que procuro), Key (como me descrevo), Value (o que ofereço)
3. SCORE -- compara a Query de um token com a Key de todos os outros (similaridade)
4. SOFTMAX + MÉDIA PONDERADA -- score vira percentual; usa o percentual para fazer uma média
   ponderada de todos os Values -> resultado é a representação final do token "pesando" o
   quanto cada outro token importa para o seu significado neste contexto
```

Resumo não-matemático do instrutor: "pega sua pergunta (Query), compara com todos os índices
(Keys), vira em porcentagem (softmax), e usa essa porcentagem pra fazer uma média ponderada dos
conteúdos (Values)."

## Multi-Head Attention: Várias Perspectivas em Paralelo

Multi-head attention executa **múltiplas** operações de self-attention em paralelo, cada uma com
sua própria projeção de Query/Key/Value -- cada "cabeça" aprende a detectar um tipo diferente de
relação (sintaxe, concordância sujeito-verbo, co-referência pronominal, polaridade emocional,
entidades nomeadas, tempo verbal, relações causais, tópico discursivo). **GPT-3 tem 96 cabeças e
96 layers.** Os resultados de todas as cabeças são concatenados e passam por uma transformação
linear final.

> "Isso faz o LLM fazer um 'mimicking' do cérebro humano, processando diferentes aspectos da
> linguagem ao mesmo tempo."

## Por Que Paralelismo Importa (e Por Que GPU, Não CPU)

Antes do Transformer, arquiteturas como RNNs processavam tokens **sequencialmente** (um por
vez) e "esqueciam" informação do passado em sequências longas. Self-attention calcula a relação
de **todos** os tokens entre si **simultaneamente** -- não serial. Isso só é viável com hardware
que "ama paralelismo": GPUs. Sem paralelismo, treinar LLMs na escala atual não seria possível.

## Heatmap de Atenção

A matriz de atenção pode ser visualizada como um heatmap: cada célula = peso de atenção entre
dois tokens (linha x coluna). Cores claras = atenção forte; a diagonal principal é a atenção de
cada token a si mesmo. Ferramenta interativa recomendada pela aula para explorar isso:
`poloclub.github.io` (Transformer Explainer).

## Common Mistakes

### Wrong

Tratar a atenção como uma "caixa-preta estatística" sem entender que é, na prática, uma busca
(Query contra Key) seguida de uma média ponderada (por Value) -- ou assumir que o Transformer
processa tokens em sequência, como um RNN.

### Correct

Lembrar que toda relação entre dois tokens passa por Query-Key-Value e roda **em paralelo** para
todos os tokens ao mesmo tempo -- é isso que explica tanto a capacidade de resolver referências
de longo alcance quanto a necessidade de GPU para treinar/servir o modelo.

## Related

- [Engrenagem Invisível: os 8 Estágios](engrenagem-invisivel-8-estagios.md) -- Atenção é o
  estágio 4, entre Embeddings (estágio 3) e Context Window (estágio 5)
- [Embeddings: Fundamentos](embeddings-fundamentos.md) -- Query/Key/Value nascem de projeções
  lineares do embedding do token
- [Janela de Contexto, RAG e Custo de Tokens](janela-de-contexto-e-rag-tokens.md) -- o que
  acontece depois que a atenção processa a sequência inteira
- [Gestão de Contexto: as 5 Regras Práticas](../patterns/gestao-de-contexto-5-regras.md) --
  aplicação prática do entendimento deste estágio
