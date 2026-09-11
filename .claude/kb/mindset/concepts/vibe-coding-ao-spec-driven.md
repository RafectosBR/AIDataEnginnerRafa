# Do Vibe Coding ao Spec-Driven (3 Níveis de Intencionalidade)

> **Purpose**: A progressão de maturidade na forma de abordar **uma tarefa** com IA -- de
> reativo (Vibe Coding) a arquitetural (Spec-Driven). Não confundir com os 4 Estágios de
> maturidade da *pessoa/empresa* (ver [Níveis de IA](niveis-de-ia.md)).
> **Confidence**: 0.90 -- extração fiel da aula A5 (`O Processo Mental: Pensar Antes de Construir`).
> **MCP Validated**: N/A -- ver nota em `../index.md`.

## Overview

A aula A5 apresenta três níveis de como um engenheiro pode abordar uma tarefa com IA. A diferença
entre eles é a quantidade de **pensamento que vem antes** de delegar -- e o resultado escala
diretamente com isso. Os slides rotulam cada um como "Nível X de 3".

| Nível | Nome | O que faz | Resultado |
|-------|------|-----------|-----------|
| 1 | **Vibe Coding (Reativo)** | Abre o terminal e prompta sem pensar. Sem contexto, sem especificação, sem constraints. | "Depende da sorte" -- imprevisível, frágil |
| 2 | **Structured Vibe (Intencional)** | Já pensou no que quer; adiciona intenção ao prompt -- contexto, restrições, exemplos. Mas a spec ainda está na cabeça, não no papel. | Previsível, mas **manual** |
| 3 | **Spec-Driven (Arquitetural)** | Escreve a spec ANTES de qualquer implementação. Spec → plano → tasks → implementação. Agentes executam com precisão cirúrgica. | Production-ready, determinístico |

A aula A11 (encerramento do Layer 0) dá um número ao Nível 1: chama-o de **"Prompt Copy-Paste"**
e estima que ele usa só **30-40% da capacidade real do modelo** -- 60-70% fica na mesa por falta
de spec, contexto e envelops. Ver o exercício prático de sentir essa diferença em
[Ritual de Ativação](../patterns/ritual-de-ativacao.md).

## A Lei Fundamental

> "A qualidade do input está literalmente 100% vinculada à qualidade do output."

É a mesma lei de [Especificação de Alta Qualidade](especificacao-de-alta-qualidade.md) ("a
qualidade do output é a qualidade do spec"), aqui com um corolário sobre **estado emocional**: no
Nível 1 o resultado depende do seu humor, do seu cansaço, de quantas coisas você está fazendo ao
mesmo tempo. Se você trabalhou 12h ontem e abre o terminal hoje, seu prompt reativo carrega isso.

> "Não é a ferramenta que falha, é a ausência do processo mental."

E a virada de chave sobre imprevisibilidade:

> "LLM é imprevisível? Sim, porque **você** é imprevisível." -- se você não colocou processo,
> guardrails, constraints, validações e evals, não há como esperar determinismo.

## O Exemplo (mesmo bug, três níveis)

```text
NÍVEL 1 -- "fix the bug in my code"
  Sem contexto, sem especificação, sem constraints. Resultado: depende da sorte.

NÍVEL 2 -- "fix the null pointer in UserService.getById(). The issue is that when
  userId is null, we don't check before querying the database. Add null check and
  return Optional.empty()"
  Tem intenção: onde está o problema, o que fazer, o que retornar. Resultado: previsível, manual.

NÍVEL 3 -- SDD spec:
  ## Problem
  UserService.getById() throws NullPointerException when userId is null or empty string.
  ## Requirements
  - Return Optional.empty() for null/empty userId
  - Log warning with correlation ID
  - Add unit tests for edge cases
  ## Constraints
  - Zero breaking changes to API
  - Must pass existing test suite
  Resultado: production-ready.
```

O Nível 3 separa **problema / requisitos / constraints** -- é o formato que torna o output
previsível porque o documento é previsível.

## Nenhuma Profissão Executa sem Planejar

> "Um cirurgião não opera sem um plano. Um arquiteto não constrói sem planta. Um AI Native
> não deve codificar sem specs."

O cirurgião calcula cada risco antes de entrar na sala; o arquiteto sabe que um erro de cálculo
na planta é catastrófico. Spec-Driven não é burocracia -- é a disciplina de pensar ANTES de
construir. A spec é o artefato que **prova que você entende o problema**.

## Domain Knowledge Ainda Importa (por enquanto)

Quem tem anos de fundamento navega isso com mais facilidade -- "se você entende, você é
cirúrgico". A base técnica ajuda a escrever a spec certa e a ser o quality gate. A aula sinaliza
que a formação vai reduzir essa dependência, mas não elimina o valor de entender o que se pede.

## Como Evoluir

O caminho é Nível 1 → 2 → 3, automatizando a cada passo o que antes era manual. E não para no 3:
combinar Spec-Driven com [Context Engineering](context-engineering.md) e outras técnicas é o que
aproxima o output do determinismo total. O ciclo é iterativo -- ver
[Framework dos 4 Pilares](../patterns/framework-4-pilares.md) para o processo mental
(Pensar → Especificar → Delegar → Revisar) e
[Quality Gates e Score de Confiança](../patterns/quality-gates-e-score-confianca.md) para
automatizar a etapa de revisão.

## Common Mistakes

### Wrong

Ficar no Nível 1 e culpar o modelo ("LLM é imprevisível"). Ou achar que o Nível 2 (intenção na
cabeça, prompt caprichado) já é o teto -- ele ainda é manual e não escala para uma frota de
agentes.

### Correct

Tratar a spec escrita como o entregável que destrava o Nível 3: previsível, delegável, e a prova
de que o problema foi entendido antes de uma linha de código.

## Related

- [Especificação de Alta Qualidade](especificacao-de-alta-qualidade.md) -- as técnicas da spec
- [Context Engineering](context-engineering.md) -- o multiplicador acima da spec
- [Níveis de IA (4 Estágios)](niveis-de-ia.md) -- maturidade da pessoa, não da tarefa
- [Framework dos 4 Pilares](../patterns/framework-4-pilares.md) -- o processo mental
- [Quality Gates e Score de Confiança](../patterns/quality-gates-e-score-confianca.md)
