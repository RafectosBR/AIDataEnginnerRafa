# l1-playground-instrucao-estruturada — Output

> Registro de proveniência para `learning/l1-playground-instrucao-estruturada/`. Ver fluxo
> completo em [`../../LEARNING_CHARTER.md`](../../LEARNING_CHARTER.md).

## Identificação

- **Arquivo fonte:** `D:\Formacao AI DataEnginner\LAYER 1 FOUNDATIONS\De Prompt Enginnering a Context Enginnering\A2  O Playground da Instrução Estruturada.json`
- **Título inferido:** "O Playground da Instrução Estruturada: configuração de modelos, Thinking,
  Effort e prompt com Contexto-Instrução-Output"
- **Layer:** Layer 1 (Foundations) -- módulo "De Prompt Engineering a Context Engineering". Aula A2.
- **`dominio_principal` (do JSON):** "Engenharia de Prompt / Uso de Playground de LLM / Extração
  Estruturada de Dados"
- **Nível:** intermediário
- **Ordem:** processada **depois da A3** (mesma sessão, 2026-11-09).

## Por Que Importa

É a A1 executada e medida: o mesmo pedido de extração cai de 328 para ~101 output tokens e fica
~3x mais rápido só com contexto/instrução/output. Traz também os controles do playground
(Effort, Thinking) que mudam custo antes de qualquer palavra do prompt.

## Classificação (conforme `LEARNING_CHARTER.md`)

**Extensão do domínio existente** `.claude/kb/context-engineering/`. O `dominio_principal` cita
"Engenharia de Prompt", mas o conteúdo é a continuação direta da A1 neste módulo -- não foi
para `prompt-engineering/`.

**Cross-referência feita antes de escrever:**
1. **Modos de Thinking / Adaptive** -- já em `llm-internals/concepts/reasoning-models-e-chain-of-thought.md`
   (seção "Três Modos de Thinking"). Só cross-referenciado; o que é novo aqui é *Effort*.
2. **System Prompt** -- já em `prompt-engineering/concepts/system-prompts.md`; cross-ref.
3. **3 tags / output forçado** -- teoria na A1; a A2 contribui evidência numérica e a regra do
   `null`, adicionadas aos arquivos existentes em vez de duplicar.

## O que foi Gerado

- **Concept novo:** `concepts/playground-e-controles-de-raciocinio.md` (confidence 0.85).
- **Pattern novo:** `patterns/extracao-estruturada-com-teste-ab.md` -- template reutilizável +
  protocolo A/B; candidato de validação no ShopAgent: extração sobre `reviews.jsonl`.
- **Estendidos:** `estrutura-xml-e-anti-patterns-de-instrucao.md` (evidência A2; também corrigida
  uma referência "Progressive Disclosure = gap aberto" que ficou stale após a A3),
  `output-forcado-como-contrato.md` (regra do `null`), `patterns/estrutura-modulo-prompt-a-context.md`,
  `index.md`, `quick-reference.md`.
- **Manifesto:** concept + pattern + source + changelog em `_index.yaml`; validado com `yaml.safe_load`.
- **Mapa mental:** ramo A2 (nós 60-66) inserido antes do ramo A3; `principal.json` nó 7
  atualizado. Validação estrutural sem screenshots.

## Suposições / [REVISAR]

- **"10-15% de High para Max"** -- estimativa verbal do instrutor, sem fonte; por isso confidence
  0.85 no concept.
- **Parâmetros do playground** (Effort, Budget Tokens, Adaptive) documentados como a aula
  mostrou, sem validar nomes/valores contra a documentação atual da API.
- **"Opus 4.6 vs 4.7"** -- escolha da demo sem critério; não virou recomendação.
- Nenhum arquivo do ShopAgent foi tocado.
