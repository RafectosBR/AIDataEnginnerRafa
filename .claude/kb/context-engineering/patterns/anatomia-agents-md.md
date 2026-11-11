# Anatomia do Agents.md

> **Purpose**: Os 5 blocos de um Agents.md eficaz, o que fica de fora (context bloating) e o
> sub-agente que o mantém vivo. Template reaplicável em qualquer repo.
> **Confidence**: 0.90 -- aula A4 "AGENTS.md e o Fim do Caos".
> **MCP Validated**: N/A -- ver nota em `../index.md`.

## When to Use

- Criar o arquivo de contexto (Agents.md / CLAUDE.md) de um repo novo
- Auditar um arquivo existente que cresceu demais ou envelheceu

## Os 5 Blocos

| # | Bloco | Conteúdo |
|---|---|---|
| 1 | **Build & Run** | install, dev, test, build -- os comandos exatos |
| 2 | **Estrutura** | Tree curto dos diretórios principais e o que mora em cada um |
| 3 | **Convenções** | Naming de alto nível, portas, padrões arquiteturais, decisões de arquitetura |
| 4 | **Security Boundaries** | O que pode/não pode ler ou escrever; o que é read-only; comandos proibidos |
| 5 | **Git & Testing** | Branching, padrão de commit, hooks, processo de entrega |

**Tamanho-alvo: 100-200 linhas.** Contra-exemplo positivo citado: um CLAUDE.md de 20-30
linhas, estrito, que funciona.

## Template

```markdown
# <Projeto>

## Commands
- install: pnpm install
- dev: pnpm dev
- test: pnpm test
- build: pnpm build

## Structure
app/     -- frontend
server/  -- API
db/      -- schema e migrations
infra/   -- IaC

## Conventions
- <padrão arquitetural, portas, organização de módulos, decisões tomadas>

## Security Boundaries
- Nunca leia .env
- Nunca rode rm -rf
- infra/secrets é read-only

## Git
- branch: feature/*
- commits: <padrão>
- hooks: <o que roda no pre-commit>
```

## O Que NÃO Entra (Context Bloating)

| Fora do Agents.md | Onde enforçar |
|---|---|
| Indentação, line length, ponto e vírgula | Formatter (Prettier, Ruff format) via hook |
| Naming de variáveis, regras de lint | Linter (Ruff, ESLint) via hook/CI |
| Checklists de revisão detalhados | Sub-agente revisor |

> "Isso aqui tem que ser enforçado por hooks [...], nos próprios sub-agents, [...] dentro do
> seu processo de entrega, não dentro do contexto que você faz toda hora."

Teste para cada linha: **ajuda o agente a decidir melhor, ou é ruído que uma ferramenta já
garante?**

## Sub-Agente Mantenedor

```text
1. Abrir uma sessão independente
2. Dar contexto rico: o que é o Agents.md, os 5 blocos, a lista "não entra", 100-200 linhas
3. Pedir a criação de um sub-agente que atualiza e poda o Agents.md
4. Acioná-lo quando mudarem comandos, estrutura, deploy, ambientes ou decisões
```

Como configurar o sub-agente tecnicamente (ferramentas, prompt, gatilho) não foi detalhado.

## Validação Neste Repo

Auditoria inicial do `.claude/CLAUDE.md` (165 linhas): tinha Build & Run, Estrutura e Convenções;
faltavam Security Boundaries e Git; tabelas de 18 domínios de KB e 18 sub-agentes eram bloating e
estavam **desatualizadas** (o repo já tinha mais de ambos); citava `docs/`, que não existe.
**Ajustado em 2026-11-10** (125 linhas): bloco Commands, tree corrigido, tabelas trocadas por
ponteiros para `_index.yaml` e `agents/`, blocos Security Boundaries e Git novos.

Este pattern virou a skill portátil [`/agents-md-audit`](../../../skills/agents-md-audit/SKILL.md).

Camadas (A5): este setup tem **só a camada de time/projeto** (`.claude/CLAUDE.md`) -- sem
`~/.claude/CLAUDE.md` pessoal, sem `CLAUDE.local.md`, sem `AGENTS.md`. As preferências
pessoais hoje vivem na auto-memória do Claude Code, que na prática faz o papel da camada pessoal.

## Related

- [Agents.md: Fonte Única de Contexto](../concepts/agents-md-fonte-unica-de-contexto.md)
- [Os 6 Blocos de Context Engineering](seis-blocos-de-context-engineering.md) -- o Agents.md é
  o "input" fixo de toda sessão
- KB `genai`: [Guardrails](../../genai/concepts/guardrails.md) -- Security Boundaries em runtime
