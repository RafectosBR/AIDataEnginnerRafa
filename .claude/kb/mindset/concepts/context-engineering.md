# Context Engineering (introdução)

> **Purpose**: Registrar o conceito de Context Engineering como apresentado na aula A5 -- o
> "multiplicador de força" acima do prompt. O **detalhamento prático é território do Layer 1**;
> este arquivo é a introdução do mindset + ponte para lá.
> **Confidence**: 0.70 -- a aula A5 introduz o conceito e sua importância, mas explicitamente
> adia o "como fazer" para o Layer 1. Gap registrado em `../index.md`.
> **MCP Validated**: N/A -- ver nota em `../index.md`.

## Overview

A aula A5 encerra com uma virada de chave: **o prompt não é a grande parada do game -- Context
Engineering é.**

> "O prompt, isolado, é vago e sem direção. O contexto em que esse prompt é inserido -- a
> informação certa, no formato certo, no momento certo -- é o multiplicador de força que
> transforma qualquer interação com o LLM."

Definição da aula: Context Engineering é a arte e ciência de **construir o contexto** no qual o
prompt vive. Não é escrever um prompt melhor -- é montar o cenário completo (informação, formato,
momento) que faz o modelo responder com precisão.

## Os Três Eixos

| Eixo | Pergunta |
|------|----------|
| Informação certa | O modelo tem os dados/fatos/código de que precisa para esta tarefa? |
| Formato certo | Esses dados estão estruturados de um jeito que o modelo consome bem? |
| Momento certo | O contexto certo está presente **nesta** chamada, não numa anterior ou depois? |

## Onde se Encaixa

- **Acima do prompt**: mesmo um input de qualidade média, com Context Engineering em cima, rende
  resultados multiplicados.
- **Junto com Spec-Driven**: a aula propõe que Spec-Driven Development + Context Engineering +
  "todas as técnicas" é o que aproxima o output do **determinismo total**. Ver
  [Do Vibe Coding ao Spec-Driven](vibe-coding-ao-spec-driven.md).
- **Pilar Day One**: "Engenharia de Contexto" já aparece como um dos 4 pilares de produção em
  [Governança e Pilares de Produção](governanca-e-pilares-producao.md) -- A5 conecta o conceito
  de mindset a essa prática de produção.
- **A montante do contexto**: a aula A6 (Pensamento Sistêmico) mostra *o que* colocar no
  contexto -- o sistema mapeado (restrições, interfaces, falhas), não a tarefa isolada. A
  [Análise Sistêmica de 3 perguntas](../patterns/analise-sistemica-3-perguntas.md) produz a
  documentação estruturada que um agente consome.

## Gap Explícito (não inventar)

A própria aula adia o detalhamento:

> "Quando a gente entrar no Layer 1, você vai entender isso aqui."

Perguntas em aberto, a resolver quando a aula de Layer 1 sobre Context Engineering for processada:

- Como montar o contexto na prática -- estrutura, ferramentas, técnicas de retrieval?
- Como o "momento certo" é gerenciado (janela de contexto, ordem, compactação)?
- Qual a relação com RAG, memória de agente e MCP?

Quando o Layer 1 cobrir o tema, provavelmente nasce um domínio próprio
(`.claude/kb/context-engineering/`) -- este arquivo então vira ponteiro para lá, ou seu conteúdo
migra. Até isso acontecer, ele fica aqui como a introdução feita no mindset.

## Related

- [Do Vibe Coding ao Spec-Driven](vibe-coding-ao-spec-driven.md)
- [Especificação de Alta Qualidade](especificacao-de-alta-qualidade.md)
- [Governança e Pilares de Produção](governanca-e-pilares-producao.md) -- Engenharia de Contexto como pilar Day One
