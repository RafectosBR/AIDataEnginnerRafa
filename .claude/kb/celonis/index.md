# Celonis OCPM Knowledge Base

> **Purpose**: Referência técnica de plataforma para construir projetos de process mining object-centric (OCPM) na Celonis — modelagem, transformations, camada semântica e visualização. Agnóstico ao domínio de negócio.
> **MCP Validated**: null — conteúdo extraído da retrospectiva de um projeto real (ago/2026). Ver changelog no `_index.yaml`.
> **Scope**: portável — não amarrado ao ShopAgent

## Quick Navigation

### Concepts (< 150 linhas cada)

| File | Purpose |
|------|---------|
| [concepts/ocpm-naming-conventions.md](concepts/ocpm-naming-conventions.md) | Convenção de nomes de tabela: `o_custom_*`, `e_custom_*`, `r_e_custom_*` |
| [concepts/object-event-ids.md](concepts/object-event-ids.md) | Regras de ID: separador `::`, imutabilidade, `COALESCE`, partição = ID |
| [concepts/transformations.md](concepts/transformations.md) | Sintaxe de transformation de objeto e evento; objeto raiz; subpasta Relationships; falha silenciosa |
| [concepts/perspectives-ocdm.md](concepts/perspectives-ocdm.md) | Um caminho por par de objetos; ciclos; versão do OCDM + deploy |
| [concepts/event-logs.md](concepts/event-logs.md) | Lead object, sorting column, relabel, aba Event Logs da Perspectiva |
| [concepts/pql.md](concepts/pql.md) | `NULLIF` não suportado; funções úteis; guarda de divisão por zero |
| [concepts/knowledge-model-yaml.md](concepts/knowledge-model-yaml.md) | Estrutura YAML do KM; ID do KPI é slug do Display Name |
| [concepts/views-yaml.md](concepts/views-yaml.md) | Estrutura YAML de View; tipos de componente |
| [concepts/vertica-sql.md](concepts/vertica-sql.md) | Motor SQL das transformations: funções analíticas aninhadas, `CONDITIONAL_TRUE_EVENT`, `UPDATE`+`MERGE`, segmentação |

### Patterns (< 200 linhas cada)

| File | Purpose |
|------|---------|
| [patterns/source-to-ocpm-pipeline.md](patterns/source-to-ocpm-pipeline.md) | Pipeline de referência T00-T08: fonte bruta → objetos e eventos carregados |
| [patterns/auditable-derived-metric.md](patterns/auditable-derived-metric.md) | Cálculo derivado com cada termo da fórmula em coluna visível (ex: ROI, custo, SLA, aderência) |
| [patterns/cockpit-assembly.md](patterns/cockpit-assembly.md) | Montagem do Knowledge Model + View em abas por tema |

### Specs (Machine-Readable)

| File | Purpose |
|------|---------|
| [specs/celonis-config.yaml](specs/celonis-config.yaml) | Referência de parâmetros: tipos de atributo, blocos YAML, funções PQL, gotchas |

---

## Quick Reference

- [quick-reference.md](quick-reference.md) — tabelas de consulta rápida

---

## Key Concepts

| Conceito | Descrição |
|----------|-----------|
| **OCPM** | Object-Centric Process Mining — o modelo é feito de objetos (entidades) e eventos, não de um único case ID |
| **Objeto** | Entidade de negócio num grão definido (pedido, fatura, execução, ticket). Prefixo `o_custom_*` |
| **Evento** | Algo que aconteceu com **um** objeto raiz num instante. Prefixo `e_custom_*` |
| **Relação** | Vínculo entre objetos ou entre evento e objeto. Prefixo `r_custom_*` / `r_e_custom_*` |
| **Perspectiva** | Recorte do modelo de dados com um único caminho por par de objetos, sem ciclo |
| **Knowledge Model** | Camada semântica: `records`, `kpis`, `filters`, `eventLogsV2` (YAML ou UI) |
| **View** | Análise/cockpit final: `tabs` com `grid.elements` + `components` (YAML ou UI) |
| **PQL** | Process Query Language — DSL da Celonis para KPIs. Não tem `NULLIF` |
| **Event Log** | Definição de qual objeto é o "caso" e como os eventos se ordenam e rotulam |

---

## Learning Path

| Nível | Arquivos |
|-------|----------|
| **Iniciante** | concepts/ocpm-naming-conventions.md, concepts/object-event-ids.md, concepts/pql.md |
| **Intermediário** | concepts/transformations.md, concepts/event-logs.md, concepts/vertica-sql.md |
| **Avançado** | patterns/source-to-ocpm-pipeline.md, patterns/auditable-derived-metric.md, concepts/perspectives-ocdm.md |

---

## Agent Usage

| Agent | Primary Files | Use Case |
|-------|---------------|----------|
| celonis | Todos os arquivos | Construção e debug de qualquer projeto OCPM na Celonis |
| the-planner | patterns/source-to-ocpm-pipeline.md | Planejamento das fases de um projeto Celonis |
| genai-architect | patterns/auditable-derived-metric.md | Design de modelo de dados auditável |

---

## Proveniência e escopo

O conteúdo desta KB foi extraído da retrospectiva de **um** projeto real (cockpit de automação RPA, ago/2026),
mas descreve o **comportamento da plataforma Celonis** — sintaxe, limitações, gotchas de OCPM / PQL / Vertica /
Knowledge Model / Views — que vale para qualquer domínio. Os exemplos de código usam nomes daquele projeto
(`o_custom_BOTExecucao`, `e_custom_BOTAtividade`) apenas como ilustração; substitua pelos objetos do seu caso.

## Relação com a skill portátil

A KB cobre a **referência técnica de plataforma** (como a Celonis se comporta).
A metodologia reaplicável — as 8 fases, regras de colaboração, princípios de engenharia — vive na skill
[`.claude/skills/celonis-ocpm-rpa/SKILL.md`](../../skills/celonis-ocpm-rpa/SKILL.md). A skill diz *como conduzir
o projeto*; a KB diz *como a plataforma responde*.
