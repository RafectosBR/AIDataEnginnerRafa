# Embeddings: Fundamentos

> **Purpose**: O estágio 3 da [Engrenagem Invisível](engrenagem-invisivel-8-estagios.md) --
> o que é um embedding, como ele é aprendido (não hash-eado), a aritmética vetorial que prova
> que ele captura significado, e por que a posição do token precisa ser codificada separadamente.
> **Confidence**: 0.90 -- aula A4 "O Universo Invisível: Embeddings" explica o mecanismo e a
> matemática; aula sobre visualização 3D (ver nota de proveniência em `../index.md`) confirma
> empiricamente a geometria. Implementação de treinamento de um embedding do zero fica fora de
> escopo do curso.
> **MCP Validated**: N/A -- ver nota em `../index.md`.

## O Que é um Embedding

Embedding é uma representação vetorial **densa** de uma palavra, frase ou documento, em um
espaço de alta dimensionalidade (256, 1536 ou 3072 floats, tipicamente). Cada dimensão captura
um aspecto **latente** do significado (ex: uma dimensão pode pesar "é um animal", outra "é
doméstico"). A distância entre dois vetores reflete similaridade semântica: "gato" e "felino"
ficam próximos; "feliz" e "raiva" ficam distantes.

## Hash vs Embedding -- Não é a Mesma Coisa

| | Hash | Embedding |
|---|---|---|
| Como nasce | Função determinística (fórmula fixa) | **Aprendido** por treinamento em bilhões de exemplos |
| Mesma entrada | Sempre o mesmo número | Sempre o mesmo vetor (modelo fixo) |
| Geometria | Nenhuma -- números próximos não significam nada | Vetores próximos = significados próximos |
| Serve para | Lookup determinístico (ex: chave de cache) | Busca semântica, similaridade, RAG |

**Erro comum**: confundir os dois porque ambos "transformam palavra em número". Se não é
possível comparar similaridade ou fazer `rei - homem + mulher = rainha`, é hash, não embedding.

## Como é Aprendido: Pares Positivos e Negativos

O treinamento expõe o modelo a **pares positivos** (semanticamente próximos: "gato"/"felino") e
**pares negativos** (semanticamente distantes: "feliz"/"raiva"), repetido bilhões de vezes, até
os pesos convergirem para uma geometria onde proximidade = similaridade. É esse mecanismo que dá
ao embedding a propriedade que hash nunca terá.

## Aritmética Vetorial: `rei - homem + mulher = rainha`

> "Subtrair vetor não é subtrair número, é cancelar uma direção."

Subtrair o vetor "homem" do vetor "rei" cancela a direção "masculino", sobrando "realeza".
Somar "mulher" injeta a direção "feminino" -- resultado: "rainha". Essa propriedade foi provada
por Mikolov no Word2Vec (2013) e é a demonstração central de que embeddings capturam **relações**
geométricas, não só palavras isoladas -- é essa álgebra que roda por baixo de qualquer RAG (ver
[Embeddings, Similaridade e RAG](embeddings-similaridade-e-rag.md)).

## Vetor Posicional (Positional Encoding)

Embeddings por si só não carregam ordem: se apenas somássemos os embeddings de cada palavra,
"cachorro morde homem" e "homem morde cachorro" gerariam o **mesmo vetor** -- a informação de
quem fez o quê com quem se perderia. Por isso, em transformers, cada token recebe um **vetor
posicional** (codifica a posição 0, 1, 2...) que é somado ao seu embedding de significado antes
de seguir para o algoritmo de atenção.

```markdown
"homem morde cachorro" -> tokenizado em 3 posições (0, 1, 2)
homem (posição 0): embedding de significado + vetor posicional da posição 0
                    = embedding final (significado + ordem combinados)
```

Sem isso, a ordem das palavras -- e portanto quem é sujeito e quem é objeto -- não seria
capturada pelo modelo.

## A Geometria é Fruto do Treinamento -- Não é Universal

A organização espacial de um espaço de embeddings reflete **inteiramente** o corpus de treino,
não alguma verdade semântica universal. Explorando o espaço vetorial visualmente (ex: no
TensorFlow Embedding Projector, `project.tensorflow.org`), "Python" aparece vizinho de `script`,
`Perl`, `Java` -- porque o corpus de treino associou Python a linguagens de programação, não por
alguma necessidade lógica. Trocar de modelo (treinado em outro corpus) muda os vizinhos.

> "Isso tudo depende de como o seu treinamento foi feito [...] e das suas bases de dados que
> foram injetadas."

Ver o playbook [Depurar Embeddings com o TensorFlow Embedding
Projector](../patterns/debug-embeddings-tensorflow-projector.md) para como usar essa exploração
visual para depurar um RAG que recupera resultados estranhos.

## Evolução Histórica (1990-2026)

| Era | Marco | O que resolveu |
|---|---|---|
| 1990s | One-Hot Encoding | Primeira tradução palavra→número, mas sem similaridade |
| 2013 | Word2Vec (Google, Mikolov) | Primeiros vetores aprendidos com geometria e similaridade |
| 2018 | BERT (contextual) | Significado em contexto: "banco financeiro" ≠ "banco de sentar" |
| 2020 | Indexação de parágrafos inteiros | Granularidade maior que palavra/frase isolada |
| 2024 | Multimodal | Texto e imagem no mesmo espaço vetorial |

## Common Mistakes

### Wrong

Tratar embedding como hash "mais chique" -- ou assumir que o embedding da palavra sozinho já
captura o significado completo da frase, ignorando que a ordem (vetor posicional) muda tudo.

### Correct

Lembrar que embedding é aprendido (não calculado por fórmula fixa) e que, em transformers, ele
sempre viaja junto com um vetor posicional -- significado e ordem são informações separadas que
se somam.

## Related

- [Engrenagem Invisível: os 8 Estágios](engrenagem-invisivel-8-estagios.md) -- Embeddings é o
  estágio 3
- [Embeddings, Similaridade e RAG](embeddings-similaridade-e-rag.md) -- como essa matemática
  sustenta a recuperação de informação em RAG
- KB `qdrant`: [Collections and Points](../../qdrant/concepts/collections-and-points.md) --
  como esses vetores são armazenados e comparados na prática (distance metrics)
- KB `genai`: [RAG Architecture](../../genai/concepts/rag-architecture.md) -- arquitetura de
  aplicação que consome embeddings
- [Depurar Embeddings com o TensorFlow Embedding Projector](../patterns/debug-embeddings-tensorflow-projector.md) --
  validar essa geometria empiricamente, no seu próprio domínio
