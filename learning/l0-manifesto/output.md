# l0-manifesto — Output

> Registro de proveniência para `learning/l0-manifesto/`. Ver fluxo completo em
> [`../../LEARNING_CHARTER.md`](../../LEARNING_CHARTER.md).

## Aula de Origem

- **Arquivo fonte:** `D:\Formacao AI DataEnginner\LAYER 0  MINDSET AI-NATIVE ENGINEER\A0  Overview do Módulo.json`
  (unidade `D:`, dois espaços entre "A0" e "Overview" -- preservado como está no disco).
- **Título inferido:** "Manifesto AI Native Engineer: Mindset, Jornada e Paradigmas para a Nova
  Era do Software 3.0"
- **Layer confirmada pelo próprio path do arquivo:** `LAYER 0  MINDSET AI-NATIVE ENGINEER` --
  esta é oficialmente a **Layer 0 (Mindset AI-Native Engineer)** da formação, o módulo zero /
  manifesto introdutório mencionado em `learning/README.md`. Nenhuma suposição foi necessária
  aqui: o caminho do arquivo já confirma isso.
- **`dominio_principal` (do JSON):** "AI Engineering, Engenharia de Software, Mentalidade e
  Estratégia para Inteligência Artificial"
- **Nível:** iniciante

## Classificação (conforme `LEARNING_CHARTER.md`)

Conteúdo de mindset/filosofia profissional -- não é uma ferramenta técnica, não tem código
(`processamento.campos_vazios: ["codigo"]` no JSON). É um princípio geral de engenharia/carreira,
totalmente reaplicável em qualquer projeto (não amarrado ao ShopAgent).

Pela regra vigente do charter ("todo `dominio_principal` vira domínio de KB por enquanto"), foi
criado um **domínio de KB novo**: `.claude/kb/mindset/`, marcado com `scope: portable`.

## O que foi Gerado

**Domínio de KB:** [`.claude/kb/mindset/index.md`](../../.claude/kb/mindset/index.md)

```
.claude/kb/mindset/
  index.md                              # navegação, key concepts, gaps/open questions
  quick-reference.md                    # tabelas de lookup rápido
  concepts/
    ai-native-engineer.md               # identidade central do manifesto
    software-3-0.md                     # paradigma 2.0→3.0 + papel do Orquestrador
    pilares-primitivos.md               # especificar/delegar/orquestrar/verificar
    mindset-meta-skills.md              # camada Mindset + Meta-skills + Modelos Mentais
    niveis-de-ia.md                     # os 4 estágios de proficiência (parcialmente aberto)
  patterns/
    framework-4-pilares.md              # processo dos 4 pilares + Regra 80-20
    estrutura-formacao.md               # 4 camadas + processo Aprender→Dominar→Construir
```

**Manifesto atualizado:** [`.claude/kb/_index.yaml`](../../.claude/kb/_index.yaml) -- nova
entrada `mindset` em `domains:`, `scope: portable`, `last_domain_added: mindset`,
`last_updated: "2026-08-25"`, entrada em `changelog:` explicando por que `mcp_validated` ficou
`null`.

## Consolidação dos 8 Conceitos-Núcleo em 5 Arquivos de `concepts/`

O JSON trazia 8 `conceitos_nucleares` (mais que o padrão de 4-7 dos outros domínios). Foram
consolidados em 5 arquivos coerentes, sem perda de conteúdo:

| Conceitos do JSON | Arquivo consolidado | Critério |
|---|---|---|
| AI Native Engineer | `concepts/ai-native-engineer.md` | Identidade central -- mantido isolado (profundidade própria + Q&A + citação-chave) |
| Software 3.0, Orquestrador | `concepts/software-3-0.md` | Mesma mudança de paradigma (regra 80-20); Orquestrador é o papel que o Software 3.0 exige -- mesclados numa única narrativa |
| Pilares Primitivos | `concepts/pilares-primitivos.md` | Mantido isolado -- framework de 4 passos com profundidade própria (>50 linhas de conteúdo real) e Q&A dedicado |
| Mindset, Meta-skills, Modelos Mentais | `concepts/mindset-meta-skills.md` | O JSON já descreve Meta-skills e Modelos Mentais como componentes internos da camada Mindset ("relacoes" apontam entre si) -- mesclados como seções de um mesmo conceito |
| Quatro Estágios de Níveis de IA | `concepts/niveis-de-ia.md` | Mantido isolado -- tem decisão própria (nível superficial vs. nível 4) e é o único conceito com gap explícito (níveis não detalhados na fonte) |

## Patterns (frameworks/processos, sem código -- conforme `processamento.campos_vazios`)

- `patterns/framework-4-pilares.md` -- Especificar→Delegar→Orquestrar→Verificar como processo
  aplicável, com a Regra 80-20 (orquestração vs. código).
- `patterns/estrutura-formacao.md` -- progressão em 4 camadas (Mindset→Fundamentos→Workshops→
  Bootcamps) + processo de 3 fases (Aprender→Dominar→Construir).

Ambos usam as seções normais do template (`When to Use`, `Implementation`, `Example Usage`,
`Common Pitfalls`/`See Also`), com `Implementation` descrevendo o framework/processo em markdown
estruturado em vez de código -- não havia código na aula-fonte.

## Suposições / [REVISAR]

- **`mcp_validated: null`** em `_index.yaml` -- decisão deliberada, não uma omissão. Este é
  conteúdo de manifesto/filosofia do curso, sem biblioteca/API externa para validar via
  Context7/RefTools/Exa. Ver nota completa no `changelog` do `_index.yaml`.
- **`concepts/niveis-de-ia.md`** recebeu `confidence: 0.75` (mais baixo que os demais 0.90) e um
  bloco explícito "O que Fica em Aberto", porque a aula-fonte menciona os 4 níveis mas não
  detalha o que caracteriza cada um -- isso está listado em `perguntas_que_ficam_abertas` do
  próprio JSON. Nenhum critério de nível foi inventado.
- **5 perguntas em aberto do JSON** (níveis de IA, paradigmas de design pattern multiagente,
  meta-skills específicas, técnicas da aula de modelos mentais, funcionamento do agente de
  acompanhamento) foram replicadas em `.claude/kb/mindset/index.md` → "Gaps / Open Questions",
  para serem resolvidas quando as aulas correspondentes forem processadas.
- Nenhum arquivo do ShopAgent (`src/`, `gen/`, `prompts/d1-d4`, `presentation/`) foi tocado.
- Nenhum resquício de tentativas anteriores (ex: domínio de tokenização) foi referenciado ou
  recriado -- esta tarefa partiu de um estado limpo, conforme confirmado pelo usuário.
