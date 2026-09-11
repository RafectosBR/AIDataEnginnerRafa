# l0-code-orchestrator — Output

> Registro de proveniência para `learning/l0-code-orchestrator/`. Ver fluxo completo em
> [`../../LEARNING_CHARTER.md`](../../LEARNING_CHARTER.md).

## Aula de Origem

- **Arquivo fonte:** `D:\Formacao AI DataEnginner\LAYER 0  MINDSET AI-NATIVE ENGINEER\A2  O Shift De Code-Writer a Code-Orchestrator.json`
- **Título inferido:** "A2 - A Mudança de Code-Writer para Code-Orchestrator na Era da IA"
- **Layer:** Layer 0 (Mindset AI-Native Engineer) -- terceira aula processada, sequência de
  `A0` (`../l0-manifesto/`) e `A1` (`../l0-mudanca-paradigma/`).
- **`dominio_principal` (do JSON):** "Engenharia de Software, Inteligência Artificial,
  Transformação Digital, Carreira em TI"
- **Nível:** intermediário a avançado

## Classificação (conforme `LEARNING_CHARTER.md`)

Mesmo domínio das aulas anteriores -- estende `.claude/kb/mindset/` novamente.

**Diferença desta vez: nenhum concept/pattern novo foi criado.** Cruzando o conteúdo desta aula
com o que já estava documentado (regra confirmada com o usuário: sempre checar sobreposição antes
de criar nó/arquivo novo), ficou claro que "Code-Writer vs. Code-Orchestrator" é a **mesma virada
80/20 do Software 3.0** (já documentada em `concepts/software-3-0.md` desde a aula A0), só com
nomes de papel mais concretos e evidência de mercado nova. Da mesma forma, o "fluxo de 5 passos"
desta aula é a mesma sequência dos [Pilares Primitivos](../../.claude/kb/mindset/concepts/pilares-primitivos.md)
(Especificar→Delegar→Orquestrar→Verificar), só com um passo antes (entender negócio) e um depois
(deploy automatizado) -- portanto estende `patterns/framework-4-pilares.md` em vez de virar um
pattern novo.

## O que foi Gerado (tudo extensão de arquivo existente, zero arquivo novo em concepts/patterns/)

| Conteúdo do JSON | Arquivo estendido | Seção adicionada |
|---|---|---|
| Code-Writer / Code-Orchestrator, adoção de mercado (Google/Microsoft/Atlassian/Copilot), frases-chave, analogia do surfe, exemplo "100x" | `concepts/software-3-0.md` | "Code-Writer vs. Code-Orchestrator (aula A2)" |
| Especificação via PRD/SDD; 2 erros comuns (delegar = trabalho dobrado; pular guard rails) | `concepts/pilares-primitivos.md` | "Especificar na Prática: PRD/SDD (aula A2)" + itens em Common Mistakes |
| Fluxo de 5 passos (entender negócio → especificar → delegar → revisar/iterar → deploy) | `patterns/framework-4-pilares.md` | "Versão Estendida: Fluxo do Code-Orchestrator (aula A2)" |

**Mapa mental atualizado também** ([`mapa-mental/data/mindset.json`](../../mapa-mental/data/mindset.json))
-- mesma lógica: os novos fatos viraram filhos dos nós existentes (`Software 3.0 e o
Orquestrador`, `Framework 4 Pilares`), não branches novos.

**Manifesto atualizado:** [`.claude/kb/_index.yaml`](../../.claude/kb/_index.yaml) -- nova
entrada em `sources`, `last_updated: "2026-08-28"`, entrada em `changelog` explicando por que
não há concept/pattern novo desta vez.

## Suposições / [REVISAR]

- `mcp_validated` continua `null` -- mesmo motivo das aulas anteriores (manifesto/filosofia do
  curso, sem tecnologia externa a validar).
- **7 perguntas em aberto do JSON** (quais agentes/ferramentas usar, como escrever PRD/SDD na
  prática, como conectar agentes via CLI/API, como configurar deploy automatizado, armadilhas de
  segurança específicas de delegação, definição de "dogfooding", como medir "100x de
  velocidade") foram anexadas à seção "Gaps / Open Questions" de
  `.claude/kb/mindset/index.md`, sem inventar respostas.
- Nenhum arquivo do ShopAgent foi tocado.
