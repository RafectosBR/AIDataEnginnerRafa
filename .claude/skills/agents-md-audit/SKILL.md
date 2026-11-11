---
name: agents-md-audit
description: Audita (ou cria do zero) o arquivo de contexto de agentes de um repositório -- AGENTS.md, CLAUDE.md, .cursorrules, .cursor/rules/*.mdc, copilot-instructions.md -- contra a anatomia de 5 blocos (Build & Run, Estrutura, Convenções, Security Boundaries, Git), detecta context bloating, duplicação entre arquivos e referências desatualizadas, e propõe um diff. Use quando o usuário pedir para revisar, enxugar, criar ou padronizar o arquivo de contexto do agente.
---

# /agents-md-audit

Audita o arquivo de contexto que todo agente carrega na RAM a cada sessão. Cada linha ali custa
tokens em **toda** sessão -- por isso ele tem que ser enxuto, correto e completo.

**Modos** (argumento opcional):
- `audit` (padrão) -- relatório + diff proposto, sem editar
- `create` -- repo sem arquivo de contexto: inspeciona o repo e propõe um do zero
- `fix` -- aplica o diff do audit **depois** de mostrar e o usuário aprovar

## Regras

- **Nunca edite sem aprovação explícita.** Audit mostra; fix só depois do "sim".
- **Nunca leia arquivos de segredo** (`.env`, `*.env`, `*.pem`, `secrets/`) -- nem para "conferir".
  Só os nomes deles importam (para a seção de Security Boundaries).
- **Não invente comandos.** Todo comando proposto precisa existir no repo (script em
  `package.json`, alvo de `Makefile`, `pyproject.toml`, `docker-compose.yml`, CI) -- cite a origem.
- Mantenha o idioma e o tom do arquivo existente.

## Passo 1 -- Inventário

Procure, a partir da raiz (e `~/.claude/CLAUDE.md` só se o usuário pedir a camada pessoal):

| Arquivo | Ferramenta |
|---|---|
| `AGENTS.md` | Padrão universal (Codex, Cursor, Copilot, Windsurf, Jules, ...) |
| `CLAUDE.md`, `.claude/CLAUDE.md`, `CLAUDE.local.md` | Claude Code |
| `.cursorrules`, `.cursor/rules/*.mdc` | Cursor |
| `.github/copilot-instructions.md` | GitHub Copilot |
| `.windsurfrules` | Windsurf |

Para cada um: linhas, `@imports`/links para os outros, se é symlink.

## Passo 2 -- Os 5 Blocos

Classifique cada seção num bloco (ou "fora"):

| # | Bloco | Precisa ter |
|---|---|---|
| 1 | **Build & Run** | install, dev/run, test, build -- comandos exatos e verificados |
| 2 | **Estrutura** | Tree curto dos diretórios principais e o que mora em cada um |
| 3 | **Convenções** | Padrões arquiteturais, decisões tomadas, naming de alto nível, portas |
| 4 | **Security Boundaries** | O que não ler/escrever, o que é read-only, comandos proibidos |
| 5 | **Git & Testing** | Remotes, branching, padrão de commit, hooks, quando commitar |

Bloco ausente = achado **alto**. Contexto de domínio curto (o que o projeto é, arquitetura em
poucas linhas) é legítimo e entra junto de Convenções.

## Passo 3 -- Context Bloating

Marque para remoção, indicando para onde vai:

| Sintoma | Destino |
|---|---|
| Indentação, line length, aspas, ponto e vírgula | Formatter via hook/CI |
| Naming de variáveis, regras de lint | Linter via hook/CI |
| Listas que já têm fonte própria (catálogo de módulos, agentes, endpoints) | Uma linha apontando para a fonte |
| Tutorial/explicação longa | Doc separada, referenciada |
| Checklist de revisão detalhado | Sub-agente revisor |

Pergunta-teste por linha: **ajuda o agente a decidir melhor, ou uma ferramenta já garante?**

## Passo 4 -- Correção e Frescor

- Todo caminho citado existe? Todo comando existe e roda? (verifique com Glob/leitura, sem executar
  comandos destrutivos)
- Contagens e listas batem com o repo (ex: "18 módulos" quando existem 22)?
- Diretórios "a criar" que já existem, ou que sumiram?

## Passo 5 -- Duplicação Entre Arquivos

Se há mais de um arquivo de contexto: o que é universal deve morar **uma vez** (no `AGENTS.md`,
ou no único arquivo que existir). Os outros só guardam o que é exclusivo da ferramenta/camada e
apontam para a fonte (`@AGENTS.md`, symlink ou sync). Conteúdo repetido e divergente = achado alto.

Só recomende migrar para `AGENTS.md` se o time usa **mais de uma ferramenta** de agente. Time com
uma ferramenta só: o arquivo dela basta.

## Passo 6 -- Relatório

```markdown
## Audit: <arquivo> (<N> linhas, alvo 100-200)

| Bloco | Status | Nota |
|---|---|---|
| Build & Run | ✅/⚠️/❌ | ... |
| ... |

### Achados (alto → baixo)
1. [alto] <o quê> -- <por quê> -- <proposta>

### Bloating (linhas a remover → destino)
### Desatualizado
### Diff proposto
```

Feche com uma pergunta: aplicar o diff?

## Modo `create`

Inspecione manifestos (`package.json`, `pyproject.toml`, `Makefile`, `docker-compose.yml`, CI),
o tree de 1-2 níveis, `.gitignore` (para os segredos) e `git log --oneline -20` (padrão de
commit). Gere o arquivo nos 5 blocos, 100-200 linhas no máximo (menos é melhor), marcando com
`<!-- confirmar -->` tudo que for inferência. Mostre antes de escrever.

## Manutenção

O arquivo de contexto é um organismo vivo: rode este audit quando mudarem comandos, estrutura,
deploy, ambientes ou decisões de arquitetura -- ou periodicamente.

---
*Origem: aulas A4 "AGENTS.md e o Fim do Caos" e A5 "Hackeando o Cérebro do Agente" (Formação AI
Data Engineer, Layer 1). Base de conhecimento: `.claude/kb/context-engineering/patterns/anatomia-agents-md.md`
(no repo de origem). Esta skill é autocontida -- pode ser copiada para qualquer projeto.*
