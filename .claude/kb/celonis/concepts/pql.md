# PQL — Process Query Language

> **Purpose**: Escrever KPIs que não quebram — sabendo o que a DSL da Celonis não suporta
> **Confidence**: 0.90
> **MCP Validated**: null (projeto real, ago/2026)

## Overview

PQL é a linguagem de consulta da Celonis para KPIs e atributos derivados. Ela **não** é SQL: várias funções que você espera não existem. A pegadinha mais comum é `NULLIF`, usada como guarda de divisão por zero — em PQL isso retorna `Unknown operator: [NULLIF]`. O padrão correto é `CASE WHEN`.

## The Pattern

```sql
-- Guarda de divisão por zero em KPI de razão (substituto do NULLIF)
SUM("o_custom_BOTRoiAno"."resultadoLiquidoAno") * 100.0
/ CASE WHEN SUM("o_custom_BOTRoiAno"."investimentoTotalAno") = 0
       THEN NULL
       ELSE SUM("o_custom_BOTRoiAno"."investimentoTotalAno")
  END

-- Contagem de casos que passaram por uma atividade
PU_COUNT("o_custom_BOTExecucao", "e_custom_BOTAtividade"."ID")

-- Throughput entre dois pontos
CALC_THROUGHPUT(
  CASE_START TO CASE_END,
  REMAP_TIMESTAMPS("e_custom_BOTAtividade"."Time", DAYS)
)
```

## Quick Reference

| Você quer | Não use | Use |
|-----------|---------|-----|
| Guarda de divisão por zero | `NULLIF(x, 0)` | `CASE WHEN x = 0 THEN NULL ELSE x END` |

| Função disponível | Uso |
|-------------------|-----|
| `PU_COUNT`, `PU_COUNT_DISTINCT` | Agregação "pull-up" ligando objeto a evento/relação |
| `VARIANT` | Sequência de atividades de um caso |
| `CALC_THROUGHPUT` | Tempo entre dois marcos do processo |
| `REMAP_TIMESTAMPS` | Converter timestamp em unidade (DAYS, HOURS...) |
| `DAYS_BETWEEN`, `SECONDS_BETWEEN` | Diferença entre dois timestamps |
| `ROUND_MONTH`, `ROUND_DAY` | Truncar timestamp para agrupamento temporal |
| `TODAY` | Data corrente |

## Common Mistakes

### Errado

```sql
SUM("roi"."resultado") / NULLIF(SUM("roi"."investimento"), 0)
-- Erro: Unknown operator: [NULLIF]
```

### Correto

```sql
SUM("roi"."resultado")
/ CASE WHEN SUM("roi"."investimento") = 0 THEN NULL ELSE SUM("roi"."investimento") END
```

Além disso: comparação de `Boolean` em PQL (`= 1` vs `= TRUE`) não foi confirmada de forma definitiva no projeto de origem — **teste** no seu ambiente antes de padronizar. `[REVISAR]`

## Related

- [knowledge-model-yaml.md](knowledge-model-yaml.md)
- [../patterns/auditable-derived-metric.md](../patterns/auditable-derived-metric.md)
