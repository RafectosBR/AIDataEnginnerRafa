# A Linguagem dos Padrões (Vocabulário Arquitetural)

> **Purpose**: 2º modelo mental do Ato 3 -- a precisão do vocabulário está diretamente atrelada à
> qualidade do output da IA. Nomear o padrão certo faz o "narrowing" no mecanismo de atenção.
> **Confidence**: 0.88 -- extração fiel da aula A7 (`A Linguagem dos Padrões: Vocabulário Arquitetural`).
> **MCP Validated**: N/A -- ver nota em `../index.md`.

## Overview

> "Coisas genéricas geram outputs bons, mas coisas específicas geram ainda mais -- mais
> inteligência, foco e menos alucinação."

A tese da A7: o vocabulário não é enfeite, é alavanca. Pedir "revisa isso" e pedir um
"reflection loop" acessam partes diferentes do modelo. Nomear o padrão (`factory`, `adapter`,
`CQRS`, `routing`, `prompt chaining`) direciona o mecanismo de atenção para o foco exato -- é o
que o instrutor chama de **narrowing**.

> "Se você não tem um vocabulário forte e enriquecido para o que está perguntando, você não
> consegue fazer o narrowing correto."

Sem esse vocabulário, **cada conversa começa do zero** -- sem referência, sem padrão, sem
entendimento -- e o retrabalho vira constante.

## O Precedente: Padrões Sempre Foram Vocabulário

| Onda | Quando | Exemplos | O que trouxe |
|------|--------|----------|--------------|
| **Gang of Four (GoF)** | 1994 -- livro *Design Patterns* (Gamma, Helm, Johnson, Vlissides) | factory, adapter, observer... (22 padrões OO) | vocabulário comum + soluções reutilizáveis para problemas recorrentes |
| **Sistemas distribuídos em escala** | ~2010 | microserviços, event-driven, CQRS, circuit breaker | como quebrar monolito, separar leitura/escrita, isolar falha |
| **AI Agent Patterns** | ~2024-25 | reflection, routing, prompt chaining, orchestrator, planning, multiagentes | ver [ai-agent-patterns.md](../patterns/ai-agent-patterns.md) |

O ponto: "não existia dois, três anos atrás, mas já existe hoje". Aprender **os padrões, as
melhores práticas e como perguntar** vale mais, na era do Software 3.0, do que decorar a sintaxe
de mais uma linguagem (Python, Go, Rust, Kotlin). Entenda a estrutura das linguagens -- mas
invista no vocabulário arquitetural. Ver [Software 3.0](software-3-0.md).

## Os 3 Pilares: Diagnosticar, Comunicar, Decidir

Os padrões que precisam estar na cabeça do AI Native Engineer:

| Pilar | O que é |
|-------|---------|
| **Diagnosticar** | gastar tempo entendendo o problema, identificando padrões e o que é reutilizável/componentizável |
| **Comunicar** | falar continuamente com o vocabulário preciso, **adaptando a linguagem ao interlocutor** -- CEO, data architect, agente. "Você não chega para um CTO com a sua carga tecnológica." |
| **Decidir** | escolher a arquitetura certa para o contexto (workflow vs. agêntico; quais padrões combinar) |

> "O sucesso da entrega do resultado vai ser muito baixo" se você errar a linguagem do interlocutor
> -- e isso vale igual para humanos e para agentes.

## Por que Importa

Este é o modelo mental que conecta os outros: [Pensamento Sistêmico](pensamento-sistemico.md) diz
*o que* analisar; a linguagem dos padrões dá as *palavras* para diagnosticar, comunicar e decidir
com precisão -- e para reaplicar (padrões viram processo mental, tirando você do loop). É também a
base de uma boa [engenharia de contexto](context-engineering.md): o contexto certo usa os termos
certos.

## Common Mistakes

### Wrong

Interagir com a IA em linguagem genérica ("me escreve um prompt melhor", "faz um workflow") por
não conhecer o vocabulário do domínio ou dos agent patterns. Sintoma: output genérico, alucinação,
muitas iterações, cada conversa recomeça do zero.

### Correct

Nomear o padrão. "Preciso de um workflow de **routing** que classifica o ticket antes do
**prompt chaining**." Quanto mais detalhe preciso, melhor o narrowing e o output.

## Related

- [AI Agent Patterns (catálogo)](../patterns/ai-agent-patterns.md) -- o vocabulário concreto dos sistemas agênticos
- [Pensamento Sistêmico](pensamento-sistemico.md) -- 1º modelo mental do Ato 3
- [Software 3.0 e o Orquestrador](software-3-0.md) -- "patterns > sintaxe de linguagem"
- [Especificação de Alta Qualidade](especificacao-de-alta-qualidade.md) -- detalhe preciso > genérico
- [Mindset, Meta-skills e Modelos Mentais](mindset-meta-skills.md) -- Ato 3
