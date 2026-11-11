# Agents.md: Fonte Única de Contexto

> **Purpose**: O padrão que acaba com a fragmentação de arquivos de contexto entre ferramentas
> agênticas -- um Markdown na raiz que todo agente lê a cada sessão.
> **Confidence**: 0.85 -- aulas A4 "AGENTS.md e o Fim do Caos" e A5 "Hackeando o Cérebro
> do Agente" (camadas por escopo). Números de adoção e o status de
> suporte de cada ferramenta são retrato da data da aula -- conferir antes de citar.
> **MCP Validated**: N/A -- ver nota em `../index.md`.

## O Caos (2023 →)

Cada ferramenta inventou seu arquivo: `.cursorrules` (Cursor), `CLAUDE.md` (Claude Code),
`copilot-instructions.md` (Copilot), Windsurf Rules... Mesmo contexto copiado em N arquivos,
divergindo com o tempo. Trocar de ferramenta = reescrever o contexto.

## O Padrão

| Atributo | Valor (segundo a aula) |
|---|---|
| Formato | Markdown puro, **sem YAML frontmatter** |
| Local | Raiz do repositório |
| Governança | Linux Foundation (neutra) |
| Adoção | ~60 mil repos open source; 8+ ferramentas (Codex, Cursor, Windsurf, Copilot, Amp, Devin, Jules, Factory...) |
| Papel | **Single Source of Truth** -- os formatos proprietários derivam dele |

No modelo do [LLM como OS](llm-como-sistema-operacional.md), o Agents.md é o que entra na RAM
**em toda sessão** -- por isso cada linha custa tokens sempre, e o arquivo precisa ser enxuto
(ver [Anatomia do Agents.md](../patterns/anatomia-agents-md.md)).

## Precisa Migrar?

| Ambiente | Decisão |
|---|---|
| Todos usam a mesma ferramenta (ex: só Claude Code) | `CLAUDE.md` sozinho é suficiente |
| Várias ferramentas em uso, ou quer estar pronto para trocar | Agents.md como fonte primária + derivados |

## Compatibilidade com Claude Code

Na data da aula, o Claude Code não lia o Agents.md nativamente (issue #6235, ~5 mil reações).
Três pontes:

| Opção | Como |
|---|---|
| Symlink | `CLAUDE.md` → `AGENTS.md` |
| **Sync** (recomendada pelo instrutor) | Gerar/atualizar `CLAUDE.md` a partir do `AGENTS.md` |
| `@import` | `CLAUDE.md` contendo só `@AGENTS.md` (+ extras específicos do Claude) |

O passo a passo do sync não foi mostrado na aula. Se o suporte nativo já existir quando você
ler isto, as pontes são desnecessárias.

## Camadas por Escopo (A5)

A A5 mostra o setup real do instrutor: vários arquivos, **linkados**, cada um com um escopo.

| Camada | Arquivo | Conteúdo |
|---|---|---|
| Ferramenta | Rules do Cursor (`.mdc`) | O que é específico daquela ferramenta |
| Pessoal | CLAUDE.md pessoal | Preferências e contexto individual |
| Time | CLAUDE.md do time | Diretrizes compartilhadas -- "bem mais narrowed", o que cada um deve fazer |
| Universal | Agents.md | O que vale para qualquer agente e qualquer pessoa |

**Não contradiz "não quebre o seu Agents.md":** camadas separam por *escopo*, não duplicam
conteúdo. O que é universal mora uma vez só, no Agents.md; as outras camadas só guardam o que
é exclusivo delas e apontam para ele. Precedência entre camadas conflitantes e o mecanismo
exato do "link" não foram mostrados.

**Ordem da sessão:** o agente lê esses arquivos ao iniciar e os injeta na RAM; **só depois**
começa o [Progressive Disclosure](progressive-disclosure-de-contexto.md) da tarefa. Contexto
fixo primeiro, revelação progressiva depois.

**Descoberta de integrações:** o Cursor Directory (cursor.directory) lista plugins, MCPs e
rules prontos (ex: Supabase) -- ponto de partida antes de escrever integração do zero.

## Um Organismo Vivo

Padrões, testes, deploys e ambientes mudam; decisões arquiteturais mudam menos. O arquivo
envelhece -- daí a recomendação de **um sub-agente mantenedor** em vez de edição manual.

## Common Mistakes

### Wrong

Manter `CLAUDE.md`, `.cursorrules` e `copilot-instructions.md` editados à mão, cada um com
uma versão da verdade; ou fragmentar o Agents.md em arquivos concorrentes ("não quebre o seu
Agents.md" -- repetido 5 vezes na aula).

### Correct

Um Agents.md coeso como fonte; derivados gerados por sync/symlink/import; um agente cuida da
manutenção.

## Related

- [Anatomia do Agents.md](../patterns/anatomia-agents-md.md) -- o que entra e o que não entra
- [Progressive Disclosure de Contexto](progressive-disclosure-de-contexto.md) -- por que enxuto
- [LLM como Sistema Operacional](llm-como-sistema-operacional.md)
