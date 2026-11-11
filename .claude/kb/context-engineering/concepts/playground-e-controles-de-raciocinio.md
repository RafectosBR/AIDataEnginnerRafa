# Playground e Controles de Raciocínio

> **Purpose**: Os botões que mudam custo, tempo e qualidade antes de qualquer palavra do prompt
> -- modelo, max tokens, Thinking, Effort, System vs User -- e o hábito de ler o Thinking como log.
> **Confidence**: 0.85 -- aula A2 "O Playground da Instrução Estruturada". Números de Effort
> (High vs Max) são estimativa do instrutor, sem fonte citada.
> **MCP Validated**: N/A -- conteúdo do curso, não validado contra a documentação da API.

## O Playground

Console autenticado do provedor (Anthropic na aula; Grok e ChatGPT têm equivalentes) para
testar modelo, prompt e parâmetros **sem construir aplicação**. Não substitui avaliação e
observabilidade de um sistema em produção.

## Controles

| Controle | O que faz | Recomendação da aula |
|---|---|---|
| **Modelo** | Muda raciocínio, custo e velocidade | Opus 4.6 na demo (sem critério comparativo) |
| **Max response tokens** | Teto da saída | 20k basta para a demo |
| **Thinking** | Off · On com *Budget Tokens* · *Adaptive* | Adaptive em modelos recentes -- o modelo decide se precisa de CoT longo |
| **Effort** | Low · Medium · High · Max -- quanto o modelo itera/raciocina | **High por padrão**; Max queima mais tokens por ~10-15% de ganho |
| **System Prompt** | Tom, contexto e comportamento persistentes (embutido e invisível em apps como ChatGPT/Claude app) | Separar do User Prompt |
| **User Prompt** | O que o usuário realmente pede | A fala concreta, sem instrução persistente misturada |

Modos de Thinking em detalhe (Thinking / Extended / Adaptive, quando habilitar): KB
`llm-internals`: [Reasoning Models e Chain of Thought](../../llm-internals/concepts/reasoning-models-e-chain-of-thought.md).
Não duplicado aqui.

## Ler o Thinking como Log

> "Sempre, se você tiver tempo, e eu recomendo demais você fazer isso, passe muito tempo
> lendo Thinking."

Assim como se lê log em engenharia de dados/software, o Thinking mostra **como** o modelo
interpretou o pedido e **por que** escolheu um formato. É a ferramenta de diagnóstico mais
barata disponível -- e o primeiro sinal de que o prompt estava ambíguo (Thinking longo para
tarefa simples).

## Meta Prompting (Generate Prompt)

O próprio modelo gera um prompt estruturado a partir de uma descrição ("extraia nome, data de
aniversário, contrato e e-mail de um parágrafo em português"). Na demo, o Claude devolveu um
prompt já com output em JSON. Fluxo: gerar → colar → adicionar entrada → executar → (opcional)
*Evaluate*. Acelera o rascunho; o prompt gerado ainda precisa ser revisado e testado.

## Common Mistakes

### Wrong

Effort Max "porque mais é melhor"; nunca abrir o Thinking; misturar instruções persistentes e
o pedido no mesmo campo.

### Correct

High como padrão, Max só se o custo não importar; ler o Thinking ao testar; System Prompt para
tom/contexto, User Prompt para o pedido.

## Related

- [Extração Estruturada com Teste A/B](../patterns/extracao-estruturada-com-teste-ab.md) -- a
  demo da aula aplicada
- KB `prompt-engineering`: [System Prompts](../../prompt-engineering/concepts/system-prompts.md)
- KB `llm-internals`: [Parâmetros de Geração](../../llm-internals/patterns/parametros-de-geracao-cheat-sheet.md)
