# Reasoning Models e Chain of Thought

> **Purpose**: O mapa de 2025/2026 dos LLMs que "param para pensar" -- o que é um Reasoning
> Model, como Chain of Thought e Extended Thinking funcionam, e o trade-off concreto entre
> latência/custo e qualidade lógica que decide quando vale a pena usá-los.
> **Confidence**: 0.90 -- aula A9 "Pensam, Erram e Competem: O Mapa dos LLMs" + aula A10
> "Quebrando o LLM" (Adaptive Thinking, demonstração do thought process real).
> **MCP Validated**: N/A -- ver nota em `../index.md`.

## O Que é um Reasoning Model

Um Reasoning Model é um LLM treinado para gerar uma trilha de pensamento interna (Chain of
Thought) **antes** da resposta final -- trocando latência por qualidade em tarefas de lógica,
código e matemática. Surgiu como categoria em setembro de 2024 (OpenAI O1) e se consolidou em
2025: OpenAI (O1, O3, O4-mini), Anthropic (Claude Extended Thinking), Google (Gemini Thinking).

```markdown
1. Usuário envia o prompt
2. Modelo decide (ou o usuário habilita via toggle / "Think Harder") se precisa de extra thinking
3. Modelo gera a trilha de pensamento (Chain of Thought) -- tokens que o usuário não vê
4. Modelo gera a resposta final com base nessa trilha
```

## Chain of Thought: de Técnica de Prompt a Capacidade Embedada

Antes de 2025, Chain of Thought era algo que se **forçava via prompt** ("pense passo a passo" --
ver KB `prompt-engineering`: [Chain-of-Thought](../../prompt-engineering/concepts/chain-of-thought.md)
para a técnica aplicada). A partir de 2025, tornou-se **embedada no próprio modelo** -- o
Reasoning Model gera essa trilha automaticamente, sem precisar de instrução explícita no prompt.

**Não é só redundante -- adiciona ruído** (aula A1 do módulo "De Prompt Engineering a Context
Engineering"): o modelo já aloca *extra thinking tokens* internos sozinho; injetar CoT externo
nesse processo poluiu o raciocínio em vez de reforçá-lo. Em modelos **sem** raciocínio nativo, o
CoT verbalizado continua válido e gera melhoria comprovada de 10-40%. Ver detalhamento do
anti-pattern em KB `context-engineering`:
[Estrutura XML e Anti-Patterns de Instrução](../../context-engineering/concepts/estrutura-xml-e-anti-patterns-de-instrucao.md).

> Exemplo: "João tem três maçãs, dá uma e recebe duas, quantas restam?" -- o COT interno é "tinha
> três, deu uma, ficou com duas, recebeu duas, ficou com quatro". Resposta final: quatro maçãs.

## O Trade-off: Latência/Custo vs. Qualidade Lógica

Exemplo da aula (problema de dois trens se cruzando): sem Extended Thinking, resposta rápida com
~60% de acurácia; com Extended Thinking, resposta ~14x mais lenta (mais tokens internos) com
~94% de acurácia. O ganho é real, mas caro.

| Habilitar Reasoning/Extended Thinking | NÃO habilitar |
|---|---|
| Matemática, lógica formal | Chat casual, conversacional |
| Código, debugging | Geração criativa (copy -- aí é caso de temperatura, ver [nao-determinismo-e-amostragem.md](nao-determinismo-e-amostragem.md)) |
| Planejamento com múltiplas restrições | Sumarização/reescrita rápida |
| Tarefas com verificações implícitas | Qualquer endpoint user-facing com SLA de poucos segundos |

> "Muitas vezes você não vai precisar de Chain of Thought, mas muitas vezes você vai precisar."
> O caso de uso dita a escolha -- não existe default universal.

## Três Modos de Thinking (não só on/off)

A aula A10 refina o modelo binário "reasoning ligado/desligado" em três modos:

| Modo | Comportamento |
|---|---|
| **Thinking** | Nível balanceado de raciocínio interno -- o padrão |
| **Extended Thinking** | Raciocínio mais longo e detalhado, sob demanda (toggle manual) |
| **Adaptive Thinking** | Ajusta a profundidade **dinamicamente** conforme a complexidade detectada na pergunta -- sem o usuário precisar escolher |

Exemplo (pipeline ETL com cálculo de partições/shuffle): com Adaptive Thinking, o modelo expõe o
*thought process* completo antes do resultado final -- "ele está trabalhando sobre um processo
técnico de ETL... preciso entender as partições de shuffle... começo com os números" -- e só
então entrega os números calculados. Isso consome mais tokens que uma resposta direta, mas torna
o raciocínio **verificável** (dá para auditar se o modelo decompôs o problema certo).

## Reasoning Não Elimina Alucinação

Erro comum: achar que "pensar mais" resolve confiabilidade. Não resolve -- ver
[Alucinação, Grounding e Faithfulness](alucinacao-grounding-e-faithfulness.md). O fator de
pensar extra melhora qualidade **lógica**, mas a causa raiz da alucinação (falta de grounding e
de faithfulness) continua intacta mesmo em modelos que raciocinam.

## Common Mistakes

### Wrong

Habilitar Extended Thinking "por padrão" em todo endpoint, inclusive em chat casual ou
sumarização rápida -- pagando 14x de latência sem necessidade; ou assumir que um Reasoning Model
nunca alucina porque "ele pensou antes de responder".

### Correct

Decidir caso a caso: tarefas com raciocínio multi-step (matemática, código, planejamento)
justificam o custo; tarefas conversacionais/criativas não. Tratar reasoning e mitigação de
alucinação (grounding/faithfulness) como dois problemas distintos, não um substituto do outro.

## Related

- [Alucinação, Grounding e Faithfulness](alucinacao-grounding-e-faithfulness.md) -- por que
  reasoning por si só não resolve confiabilidade
- [Não-Determinismo e Amostragem](nao-determinismo-e-amostragem.md) -- o mecanismo estatístico
  de base (sampling, temperatura) sobre o qual o reasoning opera
- [Maturidade de Projetos com LLM](../patterns/maturidade-de-projetos-llm.md) -- onde reasoning
  se encaixa na evolução de um projeto (nível 4-5)
- KB `prompt-engineering`: [Chain-of-Thought](../../prompt-engineering/concepts/chain-of-thought.md)
  -- a técnica de prompt que precede (e ainda complementa) o reasoning embedado
- [Prompt Adversarial, Viés de Premissa e Ranking de Modelos](prompt-adversarial-e-ranking-de-modelos.md) --
  como gerações de modelo diferem em robustez, inclusive sob diferentes modos de thinking
