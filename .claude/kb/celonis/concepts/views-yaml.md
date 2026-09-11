# Views (YAML)

> **Purpose**: Montar o cockpit em abas e componentes, sabendo o que precisa existir antes de colar o YAML
> **Confidence**: 0.85
> **MCP Validated**: null (projeto real, ago/2026)

## Overview

A View é o cockpit final: `metadata` + `tabs` (cada aba com `grid.elements` posicionando `components`) + `filters`. **Não dá para criar a View colando YAML** — é preciso criar a View vazia na UI primeiro, e `metadata.key` precisa bater com a key gerada, `knowledgeModelKey` com a key do KM. Os componentes `kpi-list` e `table` são os mais robustos; os charts dependem de um encadeamento `visuals → encodings → field → dataSources.attributes.id`.

## The Pattern

```yaml
metadata:
  key: cockpit-rpa
  name: "Cockpit RPA"
  knowledgeModelKey: kmrpa

tabs:
  - name: "Visao Geral"
    grid:
      elements:
        - componentId: kpis_topo
          x: 0, y: 0, w: 12, h: 2
        - componentId: tendencia_mes
          x: 0, y: 2, w: 12, h: 4
    components:
      - id: kpis_topo
        type: kpi-list
        settings:
          dataSources:
            - attributes:
                - pql: 'KPI("execucoes")'
                  columnType: KPI
                - pql: 'KPI("tempo_m_dio_de_rodada_min_")'
                  columnType: KPI
      - id: tendencia_mes
        type: columns-line-chart
        settings:
          dataSources:
            - attributes:
                - id: mes
                  pql: 'ROUND_MONTH("o_custom_BOTExecucao"."Time")'
                  referencedEntity: o_custom_BOTExecucao
```

## Quick Reference

| Componente | Robustez / uso |
|------------|----------------|
| `kpi-list`, `table` | Mais robustos — comece por eles |
| `process-explorer`, `variant-explorer` | Dependem do event log configurado no KM |
| `columns-line-chart`, `columns-chart`, `stacked-columns-chart`, `bar-chart`, `pie-chart`, `histogram`, `pivot-table` | Encadeamento `visuals → encodings → field → dataSources.attributes.id` |
| `case-explorer` | Lista de casos |
| `text-box`, `filter-dropdown`, `input-dropdown`, `quick-filters`, `date-range`, `button`, `image-v` | Auxiliares / navegação |

| Pré-requisito | Detalhe |
|---------------|---------|
| View vazia criada na UI | YAML não cria o asset do zero |
| `metadata.key` | Precisa bater com a key gerada pela UI |
| `knowledgeModelKey` | Precisa bater com a key do KM |
| Referências `KPI("...")` | Usar o **slug real** gerado do Display Name (ver [knowledge-model-yaml.md](knowledge-model-yaml.md)) |

## Common Mistakes

### Errado

```yaml
# Criar a View colando este YAML direto num asset novo → não funciona
# Referenciar KPI pelo ID digitado no KM em vez do slug → componente vazio
- pql: 'KPI("RPA_Metric_Executions")'   # esse ID nunca existiu
```

### Correto

```yaml
# 1. Criar View vazia na UI, anotar a key gerada
# 2. metadata.key = essa key; knowledgeModelKey = key do KM
# 3. Referenciar KPI pelo slug real (peça o de-para ao usuário se os KPIs já existem)
- pql: 'KPI("execucoes")'
```

## Related

- [knowledge-model-yaml.md](knowledge-model-yaml.md)
- [event-logs.md](event-logs.md)
- [../patterns/cockpit-assembly.md](../patterns/cockpit-assembly.md)
