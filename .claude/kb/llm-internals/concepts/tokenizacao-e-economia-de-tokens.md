# Tokenização e Economia de Tokens

> **Purpose**: O estágio 2 da [Engrenagem Invisível](engrenagem-invisivel-8-estagios.md) --
> o que é um token, como o algoritmo BPE constrói o vocabulário do tokenizer, e por que o
> idioma do prompt é uma decisão financeira, não só linguística.
> **Confidence**: 0.95 -- aula A0 (fato/recomendação) + aula A2 "A Moeda Secreta dos LLMs"
> (algoritmo BPE, matemática de custo, exemplos numéricos) + aula A3 "Quanto Custa o Seu Texto"
> (ferramenta tokenizer.vcweb, formatos densos JSON/SQL, evolução de tokenizers) combinadas.
> **MCP Validated**: N/A -- ver nota em `../index.md`.

## O Que é um Token

Token é a unidade mínima de processamento de um LLM -- não é palavra, nem caractere, mas um
**pedaço estatístico de texto**: uma palavra inteira, parte de uma palavra, um sufixo, um
prefixo, pontuação ou até um único caractere. O LLM não vê palavras; ele vê números, pesos e
frequências que correspondem a tokens.

> "O GPT é o GPT. Ele não vê palavras. [...] Na verdade, ele vê números, pesos e frequências."

## BPE (Byte-Pair Encoding) -- Como o Vocabulário Nasce

BPE é o algoritmo que monta o vocabulário do tokenizer, em 3 passos:

```markdown
1. COMEÇA COM OS BYTES -- o alfabeto inteiro cabe em 256 bytes. Cada caractere é uma peça
   mínima. Funciona para qualquer idioma, emoji ou Unicode.

2. FUNDE OS PARES MAIS FREQUENTES -- conta os pares de caracteres que aparecem juntos com mais
   frequência no corpus de treino e funde em uma peça única (ex: 'T' + 'O' = 'TO'). Repete
   milhares de vezes; o vocabulário cresce com peças cada vez maiores ('THE', 'ING', 'TOKEN').

3. CONGELA O VOCABULÁRIO -- a tabela fixa (ex: 100 mil peças) é congelada e acompanha o modelo.
   Usada para tokenizar qualquer texto novo daí em diante.
```

> "Os tokens não respeitam fronteiras humanas. Eles contam espaço, pontuação e viram o seu chip
> próprio." / "O token é um conceito de compressão, não de gramática."

**Consequência direta**: como o corpus de treino é dominado por inglês (internet de 2010-2023),
palavras em inglês tendem a virar 1 token. Palavras raras -- ou de idiomas com acentos e
morfologia rica -- são quebradas em múltiplos subpedaços, custando mais.

| Palavra/Termo | Idioma | Tokens |
|---|---|---|
| Tokenization | Inglês | 1 |
| Tokenização | Português | 3 (ex: `To`, `can`, `ização`) |
| Data Engineering | Inglês | 2 |
| Engenharia de Dados | Português | 6 (3x mais) |

**Tokenizer também evolui por versão do modelo, não só por idioma**: o mesmo termo pode custar
tokens diferentes em modelos diferentes, porque cada um congela seu próprio vocabulário BPE a
partir do corpus com que foi treinado. Ex: "tokenização" custava 3 tokens em modelos mais
antigos e passa a custar 2 em modelos treinados com mais português no corpus (ex: GPT-4WOW) --
ferramentas como o `tokenizer.vcweb` (tokenizer CL100k-base e variantes) permitem medir isso
empiricamente antes de escolher modelo.

## Não-Determinismo e o Problema do "Strawberry"

O core do LLM é estatístico (probabilidades, pesos, frequências), não regras fixas -- por isso o
mesmo input pode gerar outputs diferentes. A tokenização BPE amplifica isso em tarefas de
contagem de caracteres: `Strawberry` pode ser quebrado em chunks como `Straw` + `Berry`, e o "R"
na fronteira entre os chunks não é visto como caractere isolado pelo modelo -- só como parte de
um token atômico. Chain-of-Thought (ver KB `prompt-engineering`:
[chain-of-thought.md](../../prompt-engineering/concepts/chain-of-thought.md)) força o modelo a
"pensar" passo a passo e mitigar essa limitação, mas não elimina o não-determinismo de base.

## Formatos Densos: JSON e SQL

JSON e SQL são dominados por caracteres especiais de alta frequência (aspas, colchetes,
chaves, palavras-chave) -- o tokenizer reconhece esses padrões e os representa de forma densa,
~0,3 token por caractere. Um JSON de saída típico de LLM pode ter 31 tokens só de estrutura,
antes de qualquer dado.

Apesar da densidade (mais tokens por informação útil que texto livre), JSON/SQL continuam sendo
a escolha recomendada para saída de LLM em produção: o ganho em determinismo e
parseabilidade compensa o custo extra. Ver KB `prompt-engineering`:
[Output Formatting](../../prompt-engineering/concepts/output-formatting.md) e
[Structured Extraction](../../prompt-engineering/concepts/structured-extraction.md) para como
reforçar esse determinismo na prática (JSON mode, schema, validação Pydantic) -- aqui o foco é
só o custo em tokens dessa escolha.

## Custo por Token (API)

Cada chamada de API cobra por tokens de **input** e de **output**, com preços diferentes por
milhão de tokens. Como o português gera mais tokens para o mesmo conteúdo semântico, o custo por
chamada em português é **sistematicamente 50% a 100% mais caro** que o equivalente em inglês.

> Exemplo da aula: "São Paulo" = 3 tokens, "New York" = 2 tokens. A $2,50 por 1 milhão de
> tokens, 1 milhão de chamadas custa $7,50 vs. $5,00 -- diferença de 50% só pela escolha de
> idioma/localidade no prompt.

O princípio é universal, não exclusivo do português -- o tokenizer reflete o corpus, e quanto
mais raro o idioma no corpus, mais caro ele fica:

| Idioma | Custo relativo (baseline = inglês) |
|---|---|
| Inglês | 1x |
| Espanhol | 1,2x |
| Português | 1,5x a 2x |
| Hindi | 3x a 5x |
| Tailandês | 5x a 10x |

## FinOps de Tokens -- A Nova Moeda

> "A nova moeda de qualquer empresa vai se chamar tokens." / "Quem orça pelo número de
> palavras, paga a conta no final do mês."

FinOps de tokens é a prática de gerenciar esse custo: escolher a linguagem mais eficiente,
otimizar prompts, controlar o que entra na janela de contexto (ver
[janela-de-contexto-e-rag-tokens.md](janela-de-contexto-e-rag-tokens.md)), fazer chunking
inteligente e monitorar gasto por API. Sem isso, empresas pagam 50%-100% a mais sem perceber,
especialmente em produtos não-ingleses.

## Common Mistakes

### Wrong

Orçar custo de API pelo número de **palavras** do prompt/produto, ou escrever prompts de
sistema/produção em português por padrão sem considerar o multiplicador de custo.

### Correct

Orçar e medir em **tokens** (ex: `tiktoken`) antes de enviar. Prompts de sistema e produção em
inglês por padrão -- reservar o idioma local para o que precisa ser lido por humanos (ex: a
resposta final ao usuário final brasileiro).

## Related

- [Engrenagem Invisível: os 8 Estágios](engrenagem-invisivel-8-estagios.md)
- [Janela de Contexto, RAG e Custo de Tokens](janela-de-contexto-e-rag-tokens.md) -- o que
  acontece com os tokens depois que eles existem (armazenamento, recall, re-ranking)
- [Cálculo de Custo de Tokenomics na Prática](../patterns/tokenomics-calculo-de-custo.md) --
  fórmula de custo em escala, ferramenta tokenizer.vcweb e checklist de otimização em camadas
- KB `prompt-engineering`: [Chain-of-Thought](../../prompt-engineering/concepts/chain-of-thought.md) --
  a técnica que mitiga limitações de tokenização em tarefas de raciocínio
- KB `prompt-engineering`: [System Prompts](../../prompt-engineering/concepts/system-prompts.md) --
  onde a recomendação de idioma se aplica na prática
