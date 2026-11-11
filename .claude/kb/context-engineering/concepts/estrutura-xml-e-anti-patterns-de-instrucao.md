# Estrutura XML e Anti-Patterns de Instrução

> **Purpose**: O que resolve o gap "estruturas e tags de instrução" deixado aberto pela A0 --
> as 3 tags canônicas (contexto/instrução/output) e os dois anti-patterns que pareciam ajudar
> e hoje prejudicam (all caps, "think step by step" em reasoning models).
> **Confidence**: 0.90 -- aula A1 "O Que Sobrou do Prompt: Estrutura e Tags".
> **MCP Validated**: N/A -- ver nota em `../index.md`.

## As 3 Tags Canônicas

| Tag | Conteúdo |
|---|---|
| `<contexto>` | Background, dados, exemplos, restrições, domínio |
| `<instrucao>` | O pedido em si -- o que se quer que o modelo faça |
| `<output>` | A forma exata da entrega (formato, campos, organização) |

```xml
<contexto>
Relatório financeiro Q3 2026. Empresa SaaS.
</contexto>
<instrucao>
Identifique três sinais de risco. Cite a métrica e a página.
</instrucao>
<output>
Lista numerada. Cada item: métrica, página, risco em uma frase.
</output>
```

**Regra mínima**: se não for usar XML completo, estruture pelo menos com essas três tags --
mesmo sem marcação formal, a separação explícita de contexto/instrução/output já reduz
ambiguidade.

## Por Que XML, Não Markdown

XML tem fronteiras explícitas de abertura e fechamento -- o modelo distingue com clareza qual é
o contexto, qual é a instrução, qual é a saída. Markdown é estruturalmente mais familiar, mas não
tem esse mesmo tipo de fronteira sintática.

| Provedor | Suporte a XML |
|---|---|
| Anthropic (Claude) | **Canônico** -- usado internamente para o modelo encontrar thresholds e processos |
| Google (Gemini) | Documentado oficialmente no Vertex AI |
| OpenAI (ChatGPT/Codex) | Tolera e leva em consideração |
| Moonshot (Kimi) | Tolera e leva em consideração |

Funciona bem em conjunto com [Progressive Disclosure](progressive-disclosure-de-contexto.md)
(A3): revelar as tags progressivamente em vez de despejar tudo de uma vez.

**Evidência empírica (A2):** o mesmo pedido de extração caiu de 328 para ~101 output tokens e
ficou ~3x mais rápido só por ganhar contexto/instrução/output -- ver
[Extração Estruturada com Teste A/B](../patterns/extracao-estruturada-com-teste-ab.md).

## Anti-Pattern 1: All Caps como Sinal de Risco

Caixa alta e linguagem imperativa agressiva ("or else", ameaças) não geram obediência --
geram um **sinal de risco**: o modelo escaneia a sentença por substantivos/adjetivos que
soem a ameaça e tende a fazer *refusal* da ideia, em vez de prestar atenção ao fato em si.

> "Instruções declarativas com motivação superam ordem em caixa alta."

| Wrong | Correct |
|---|---|
| `ANALISE O RELATÓRIO ABAIXO. NUNCA omita a métrica.` | `Analise o relatório abaixo. Inclua a métrica em cada item.` |

A Anthropic recomenda linguagem direta: prefira "Inclua X" a "Never include X".

## Anti-Pattern 2: "Think Step by Step" em Reasoning Models

Chain of Thought verbalizado ("pense passo a passo") gerava 10-40% de melhoria em modelos
**sem** raciocínio nativo -- técnica real, não lenda. Mas modelos de 2026 com *thinking mode*
nativo (ver KB `llm-internals`:
[Reasoning Models e Chain of Thought](../../llm-internals/concepts/reasoning-models-e-chain-of-thought.md))
já alocam *extra thinking tokens* internos sozinhos. Injetar CoT externo nesses modelos **não é
apenas redundante -- adiciona ruído** ao processo de raciocínio interno.

| Tipo de Modelo | "Think step by step" |
|---|---|
| Sem raciocínio nativo | Ainda gera melhoria comprovada de 10-40% |
| Reasoning model com thinking mode (Opus, Sonnet 4.6, ChatGPT/Codex, Kimi, Grok, Gemini thinking) | Adiciona ruído -- remover do prompt |

Ver também KB `prompt-engineering`: [Chain-of-Thought](../../prompt-engineering/concepts/chain-of-thought.md)
> "When NOT to Use CoT" -- a técnica de prompt em si continua válida fora de reasoning models.

## Common Mistakes

### Wrong

```text
Haja como especialista em finanças. PENSE PASSO A PASSO. ANALISE O RELATÓRIO ABAIXO.
E me diga o que está ruim. Seja detalhado.
```

Mistura all caps, CoT manual (redundante/ruidoso num reasoning model) e nenhuma fronteira entre
contexto/instrução/output.

### Correct

Usar as 3 tags canônicas (ou XML completo), linguagem declarativa com motivação, e confiar no
thinking mode nativo do modelo em vez de injetar CoT manual.

## Related

- [Os 5 Componentes da Engenharia de Contexto](cinco-componentes-da-engenharia-de-contexto.md) --
  este arquivo aprofunda o componente 1 (Instruções)
- [Output Forçado como Contrato](output-forcado-como-contrato.md) -- a outra metade do que a A1
  trouxe (componente 5, Schema de Saída)
- KB `llm-internals`: [Reasoning Models e Chain of Thought](../../llm-internals/concepts/reasoning-models-e-chain-of-thought.md) --
  o mecanismo de thinking mode nativo que torna CoT manual redundante/ruidoso
- KB `prompt-engineering`: [Chain-of-Thought](../../prompt-engineering/concepts/chain-of-thought.md) --
  a técnica de prompt em si, ainda válida fora de reasoning models
