# l1-hackeando-cerebro-do-agente — Output

> Registro de proveniência para `learning/l1-hackeando-cerebro-do-agente/`. Ver fluxo completo
> em [`../../LEARNING_CHARTER.md`](../../LEARNING_CHARTER.md).

## Identificação

- **Arquivo fonte:** `D:\Formacao AI DataEnginner\LAYER 1 FOUNDATIONS\De Prompt Enginnering a Context Enginnering\A5  Hackeando o Cérebro do Agente.json`
- **Título inferido:** "Configurando Cursor Directory, Claude.md (pessoal, time e universal) e
  Agents.md para injeção de contexto persistente em agentes de IA no Cursor"
- **Layer:** Layer 1 (Foundations) -- módulo "De Prompt Engineering a Context Engineering". Aula A5.
- **`dominio_principal` (do JSON):** "Engenharia de contexto para agentes de IA em ambientes de
  desenvolvimento (Cursor IDE)"
- **Nível:** intermediário

## Por Que Importa

Aula curta e demonstrativa. Contribui duas ideias que a A4 não tinha: **camadas de contexto por
escopo** (ferramenta / pessoal / time / universal) e a **ordem da sessão** (contexto fixo
injetado antes do Progressive Disclosure).

## Classificação (conforme `LEARNING_CHARTER.md`)

**Extensão sem arquivo novo** -- o conteúdo é uma nova faceta do tema da A4, então seguiu a regra
do charter de estender o nó/arquivo existente em vez de criar um paralelo.

**Tensão reconciliada:** a A4 insiste em "não quebre o seu Agents.md"; a A5 mostra vários
arquivos. Registrado no concept: as camadas separam *escopo*, não duplicam conteúdo.

## O que foi Gerado

- **Estendidos:** `concepts/agents-md-fonte-unica-de-contexto.md` (seção "Camadas por Escopo"),
  `concepts/progressive-disclosure-de-contexto.md` (ordem), `patterns/anatomia-agents-md.md`
  (validação de camadas neste setup), `patterns/estrutura-modulo-prompt-a-context.md` (seção A5 +
  gap), `index.md`.
- **Manifesto:** comentário do concept, source e changelog em `_index.yaml`; validado.
- **Mapa mental:** ramo A5 (nós 80-83) + gap 68 (precedência entre camadas).

## Validação

Este setup tem só a camada de time/projeto (`.claude/CLAUDE.md`). Não existem
`~/.claude/CLAUDE.md`, `CLAUDE.local.md` nem `AGENTS.md`. As preferências pessoais estão na
auto-memória do Claude Code, que na prática cumpre o papel da camada pessoal. Nada alterado.

## Suposições / [REVISAR]

- **"Edge.mdc"** -- provável erro de transcrição para um arquivo de rules do Cursor (`.mdc` em
  `.cursor/rules/`); registrado genericamente como "rules da ferramenta (.mdc)".
- **"Ripple"** na abertura -- não identificado, não usado.
- Precedência entre camadas e o mecanismo do "link" não foram mostrados -- registrados como gap.
