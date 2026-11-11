# Output Forçado como Contrato

> **Purpose**: Por que "force JSON" bate "peça JSON" -- o componente Schema de Saída visto como
> um contrato de tipos obrigatórios entre sistemas, não como uma preferência de formatação.
> **Confidence**: 0.90 -- aula A1 "O Que Sobrou do Prompt: Estrutura e Tags".
> **MCP Validated**: N/A -- ver nota em `../index.md`.

## Forçar, Não Pedir

> "Não peça JSON. Force JSON. Isso é uma coisa muito importante."

Pedir JSON de forma livre ("me retorne um JSON") produz *free text* com formatação que varia
entre chamadas -- campos faltam, sobram, ou o parsing downstream quebra de forma intermitente.
Forçar um schema significa definir um **contrato de tipos obrigatórios** que o LLM deve respeitar
na saída. O *como* fazer isso (JSON mode da API, Pydantic, retry com reparo) já está documentado
em KB `prompt-engineering`: [Output Formatting](../../prompt-engineering/concepts/output-formatting.md)
-- este arquivo cobre o *porquê* e o *quando* é obrigatório, não o mecanismo de implementação.

**Regra do `null` (A2):** o contrato precisa dizer o que fazer com campo ausente -- "se não
existir no texto, retorne null". Sem isso o modelo inventa, omite a chave ou muda o formato.

## Quando é Obrigatório, Não Opcional

| Situação | Output forçado |
|---|---|
| Pergunta exploratória isolada, resposta consumida só por humano | Opcional -- *free text* pode bastar |
| Sistemas encadeados (upstream/downstream) | **Obrigatório** |
| Pipelines multiagente / subagentes | **Obrigatório** |

Se você não sabe exatamente o output que vai receber, o sistema consome mais tokens (tentativa e
erro, reparo) e é mais difícil medir. Dado estruturado é extremamente mais eficaz de analisar ao
longo do tempo do que dado não estruturado -- é o que permite instrumentar e avaliar um pipeline
(ver KB `langfuse`/`deepeval`, quando processados, para a camada de observabilidade sobre esse
dado estruturado).

## Common Mistakes

### Wrong

Pedir "retorne como JSON" no corpo do prompt e confiar que o modelo mantém o formato igual em
todas as chamadas de um pipeline de subagentes.

### Correct

Definir o schema como contrato (tipos obrigatórios por campo), reforçá-lo na tag `<output>` (ver
[Estrutura XML e Anti-Patterns de Instrução](estrutura-xml-e-anti-patterns-de-instrucao.md)) e
aplicar o enforcement a nível de API + validação -- ver o pattern completo em
[Output Formatting](../../prompt-engineering/concepts/output-formatting.md).

## Related

- [Os 5 Componentes da Engenharia de Contexto](cinco-componentes-da-engenharia-de-contexto.md) --
  este arquivo aprofunda o componente 5 (Schema de Saída)
- [Estrutura XML e Anti-Patterns de Instrução](estrutura-xml-e-anti-patterns-de-instrucao.md) --
  a outra metade do que a A1 trouxe (componente 1, Instruções)
- KB `prompt-engineering`: [Output Formatting](../../prompt-engineering/concepts/output-formatting.md) --
  o mecanismo de implementação (JSON mode, Pydantic, retry) que este arquivo não duplica
