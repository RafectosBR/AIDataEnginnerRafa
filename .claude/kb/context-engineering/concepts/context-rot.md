# Context Rot

> **Purpose**: O declínio de qualidade de um LLM ao longo de uma sessão à medida que mais
> conteúdo entra no contexto -- distinto (mas relacionado) de Lost in the Middle, que já está
> documentado no domínio `llm-internals`.
> **Confidence**: 0.90 -- aula A0 "A Ilusão da Instrução Perfeita".
> **MCP Validated**: N/A -- ver nota em `../index.md`.

## O Fenômeno

Context Rot é o apodrecimento/declínio de qualidade do LLM conforme mais conteúdo é empilhado
(*stuffing*) no contexto ao longo de uma sessão.

> Dado quantitativo da aula: a queda de qualidade entre o início e o fim de uma sessão de 100
> tokens é de **aproximadamente 39%**.

Quanto mais informação entra, mais o modelo degrada -- não é uma percepção subjetiva, é
mensurável. É a justificativa quantitativa para abandonar hiper-prompts e stuffing ingênuo.

## Context Rot ≠ Lost in the Middle (mas são parentes)

| | Context Rot | Lost in the Middle |
|---|---|---|
| O que mede | Degradação **acumulada ao longo da sessão** conforme mais conteúdo entra | Degradação **por posição** dentro de uma única janela (meio pior que extremidades) |
| Já documentado em | Este domínio (`context-engineering`) | KB `llm-internals`: [Janela de Contexto, RAG e Custo de Tokens](../../llm-internals/concepts/janela-de-contexto-e-rag-tokens.md) (curva U, até 40% menos recall no meio) |
| Mitigação principal | Progressive Disclosure -- revelar informação progressivamente, não tudo de uma vez | Posicionar fatos críticos no início/fim, nunca no meio |

Os números são próximos (~39% vs. ~40%) mas **medem coisas diferentes**: um é sobre *quantidade*
acumulada no tempo, o outro é sobre *posição* num dado momento. Tratar como o mesmo problema leva
a aplicar a mitigação errada.

## Tamanho de Contexto vs. Qualidade de Retrieval (Aula A1)

> "É melhor você ter um contexto de 256 e aprender a gerenciar isso de forma procedural ou em
> memórias do que de fato você ter um puta contexto grande e você não conseguir utilizar o
> mesmo."

Ter uma janela gigantesca (1M-2M tokens) não é o diferencial que o marketing sugere. O que
importa é a qualidade do *needle in a haystack* -- a capacidade de **achar** o dado relevante
dentro do contexto. Se essa capacidade é ruim, 2M tokens mal geridos perdem para 256 tokens bem
geridos (proceduralmente ou em memórias) com Progressive Disclosure. Mais contexto despejado de
uma vez só gera mais *noise* -- o mesmo mecanismo de Context Rot descrito acima, visto do ângulo
da decisão de arquitetura (quanto contexto montar) em vez do ângulo do sintoma (degradação ao
longo da sessão). Ver também Needle in a Haystack em KB `llm-internals`:
[Janela de Contexto, RAG e Custo de Tokens](../../llm-internals/concepts/janela-de-contexto-e-rag-tokens.md).

## Progressive Disclosure (Gap Resolvido na A3)

Citada como "extremamente importante" pela A0 e pela A1 sem mecânica; a A3 detalha:
"não pré-carregue tudo na RAM, traga só o necessário no momento necessário" -- ver
[Progressive Disclosure de Contexto](progressive-disclosure-de-contexto.md).

## Common Mistakes

### Wrong

Fazer *stuffing* de tudo que parece relevante no contexto, assumindo que "mais informação é
sempre melhor" -- ou tratar Context Rot e Lost in the Middle como o mesmo problema e aplicar só
uma mitigação (ex: só reposicionar, sem reduzir volume; ou só reduzir volume, sem reposicionar).

### Correct

Medir explicitamente: se a degradação cresce com o volume total da sessão, é Context Rot
(mitigar com Progressive Disclosure / retrieval seletivo). Se a degradação é por onde a
informação está posicionada dentro de uma janela, é Lost in the Middle (mitigar reposicionando).
Frequentemente os dois coexistem e exigem as duas mitigações.

## Related

- [Os 5 Componentes da Engenharia de Contexto](cinco-componentes-da-engenharia-de-contexto.md) --
  Context Rot é o que dá errado quando Retrieval/Memória não são seletivos
- KB `llm-internals`: [Janela de Contexto, RAG e Custo de Tokens](../../llm-internals/concepts/janela-de-contexto-e-rag-tokens.md) --
  **"Context Rotten"** naquele domínio (aula A2 do módulo GNI Fundamentals) é o MESMO fenômeno
  que "Context Rot" aqui -- saturação da janela por excesso de tokens irrelevantes. Nomes
  diferentes (rotten vs. rot), vindos de módulos/aulas diferentes do curso, mesmo conceito. Esta
  aula acrescenta o dado quantificado (~39%) que aquela não tinha. Também cobre Lost in the
  Middle e Needle in a Haystack em detalhe -- não duplicados aqui
