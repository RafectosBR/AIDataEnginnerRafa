# Context Engineering (introdução)

> **Purpose**: Registrar o conceito de Context Engineering como apresentado na aula A5 -- o
> "multiplicador de força" acima do prompt. **O domínio dedicado já nasceu**:
> `.claude/kb/context-engineering/` (Layer 1, módulo "De Prompt Engineering a Context
> Engineering") -- este arquivo fica como a introdução feita no mindset + ponte para lá.
> **Confidence**: 0.70 -- a aula A5 introduz o conceito e sua importância, mas explicitamente
> adia o "como fazer" para o Layer 1 -- que já começou a ser processado (2026-10-20).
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

## O Layer 1 Já Chegou (2026-10-20)

> "Quando a gente entrar no Layer 1, você vai entender isso aqui."

A previsão se confirmou: o módulo "De Prompt Engineering a Context Engineering" começou a ser
processado, e o domínio `.claude/kb/context-engineering/` nasceu. O que a A5 chamava de "os três
eixos" (informação certa, formato certo, momento certo) corresponde, em termos mais precisos do
Layer 1, aos [5 Componentes da Engenharia de
Contexto](../../context-engineering/concepts/cinco-componentes-da-engenharia-de-contexto.md)
(instruções, retrieval, memória, ferramentas, schema de saída) -- uma versão mais granular do
mesmo framework.

Perguntas que a A5 deixou abertas, e onde elas estão agora:

- Como montar o contexto na prática? → parcialmente resolvido pelo framework de 5 componentes;
  a mecânica fina (Progressive Disclosure, LLMS OS) ainda é gap explícito **naquele** domínio.
- Como o "momento certo" é gerenciado? → ver [Context Rot](../../context-engineering/concepts/context-rot.md)
  e, no domínio `llm-internals`, Lost in the Middle / Context Rotten (mesmo fenômeno, nomes
  diferentes de aulas diferentes).
- Qual a relação com RAG, memória de agente e MCP? → RAG e memória já têm mecanismo documentado
  em `llm-internals` (embeddings-similaridade-e-rag.md, limitacoes-fundamentais-e-memoria.md);
  MCP continua sem cobertura em nenhum domínio até agora.

Este arquivo permanece como a introdução do **mindset** (o "por quê" da virada de prioridade);
o "como fazer" vive agora em `context-engineering/`, não aqui -- não duplicar.

## Related

- [Do Vibe Coding ao Spec-Driven](vibe-coding-ao-spec-driven.md)
- [Especificação de Alta Qualidade](especificacao-de-alta-qualidade.md)
- [Governança e Pilares de Produção](governanca-e-pilares-producao.md) -- Engenharia de Contexto como pilar Day One
- KB `context-engineering`: [Os 5 Componentes da Engenharia de Contexto](../../context-engineering/concepts/cinco-componentes-da-engenharia-de-contexto.md) --
  o detalhamento prático que este arquivo prometia
