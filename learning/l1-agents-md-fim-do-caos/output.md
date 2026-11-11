# l1-agents-md-fim-do-caos — Output

> Registro de proveniência para `learning/l1-agents-md-fim-do-caos/`. Ver fluxo completo em
> [`../../LEARNING_CHARTER.md`](../../LEARNING_CHARTER.md).

## Identificação

- **Arquivo fonte:** `D:\Formacao AI DataEnginner\LAYER 1 FOUNDATIONS\De Prompt Enginnering a Context Enginnering\A4  AGENTS.md e o Fim do Caos.json`
- **Título inferido:** "Agents.md e o Fim do Caos: Engenharia de Contexto para Agentes de IA"
- **Layer:** Layer 1 (Foundations) -- módulo "De Prompt Engineering a Context Engineering". Aula A4.
- **`dominio_principal` (do JSON):** "Engenharia de Contexto (Context Engineering) para Sistemas
  Agênticos de IA"
- **Nível:** intermediário

## Por Que Importa

Fecha dois gaps: o "Agents.md" que a A3 anunciou como próxima aula, e as "padronizações entre
ferramentas e produtos" abertas desde a A0. É também a aula mais diretamente aplicável a este
próprio repo (que tem um `.claude/CLAUDE.md`).

## Classificação (conforme `LEARNING_CHARTER.md`)

**Extensão do domínio existente** `.claude/kb/context-engineering/`. A anatomia de 5 blocos é
um template reaplicável -- candidata a virar Skill portátil (ex: `/agents-md-audit`) se você
pedir; não extraída automaticamente, conforme o charter.

**Cross-referência feita antes de escrever:** nenhum outro domínio de KB menciona Agents.md,
`.cursorrules` ou context bloating -- conteúdo novo. Ligado a Progressive Disclosure e LLM como
OS (A3) e a `genai/concepts/guardrails.md` (security boundaries).

## O que foi Gerado

- **Concept novo:** `concepts/agents-md-fonte-unica-de-contexto.md` (confidence 0.85).
- **Pattern novo:** `patterns/anatomia-agents-md.md` -- 5 blocos, template, o que não entra,
  sub-agente mantenedor, e auditoria do `.claude/CLAUDE.md` deste repo.
- **Estendidos:** `progressive-disclosure-de-contexto.md`, `patterns/estrutura-modulo-prompt-a-context.md`
  (seção A4 + gaps), `index.md`, `quick-reference.md`.
- **Manifesto:** concept + pattern + source + changelog em `_index.yaml`; validado com `yaml.safe_load`.
- **Mapa mental:** ramo A4 (nós 70-76); gaps 54 (padronizações) e 57 (Agents.md) removidos;
  gap 67 novo (configuração do sub-agente/sync). `principal.json` nó 7 atualizado.

## Validação (passo 4 do charter)

Auditoria do `.claude/CLAUDE.md` contra os 5 blocos: 165 linhas (ok); tem Build & Run,
Estrutura, Convenções; **faltam Security Boundaries e Git** (regras de `origin`/`upstream`
vivem só no `LEARNING_CHARTER.md`); tabelas de 18 domínios e 18 sub-agentes são candidatas a
bloating. **Nenhuma alteração feita no CLAUDE.md** -- decisão do usuário.

**Follow-up (2026-11-10, pedido do usuário):** CLAUDE.md ajustado (165 → 125 linhas, blocos
Commands / Security Boundaries / Git, tabelas desatualizadas trocadas por ponteiros, `docs/`
inexistente removido) e skill portátil `.claude/skills/agents-md-audit/SKILL.md` extraída do
pattern -- `portable: true`.

## Suposições / [REVISAR]

- **Status de suporte do Claude Code ao Agents.md** e números de adoção (60 mil repos, issue
  #6235 com ~5 mil reações) são o retrato da data da aula -- não verificados agora; podem ter
  mudado.
- **"HOO"** provavelmente é Goose (Block); **"Bodies Turning"** (CLAUDE.md de 20-30 linhas) é
  erro de transcrição não identificado -- citado só como "contra-exemplo positivo".
- **"Big Fives"** da Linux Foundation não nomeadas na aula -- não inventadas.
