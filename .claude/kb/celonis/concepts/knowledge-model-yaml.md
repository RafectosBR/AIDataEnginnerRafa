# Knowledge Model (YAML)

> **Purpose**: Estruturar a camada semântica e entender por que renomear um KPID quebra tudo
> **Confidence**: 0.90
> **MCP Validated**: null (projeto real, ago/2026)

## Overview

O Knowledge Model (KM) é a camada semântica: records (objetos + atributos), KPIs, filtros, variáveis e event logs. Pode ser editado em YAML ou pela UI. **O identificador real de um KPI — o que se usa em `KPI("...")` — é um slug gerado do Display Name, não o ID que você digita ao criar.** Minúsculas, não-alfanumérico vira `_`, acento vira `_`, marcadores iniciais (`#`, `%`) são descartados. Renomear o KPI depois muda o slug e quebra toda referência.

## The Pattern

```yaml
# Knowledge Model — key: kmrpa
records:
  - id: O_CUSTOM_BOTEXECUCAO
    attributes:
      - id: faixaDuracao
        displayName: "Faixa de duração"
        pql: 'CASE WHEN ... END'
        format: STRING
        type: ATTRIBUTE
        attributeSource: KNOWLEDGE_MODEL

kpis:
  - id: execucoes
    displayName: "# Execucoes"                 # slug gerado: "execucoes"
    pql: 'COUNT("o_custom_BOTExecucao"."ID")'
    format: INTEGER
    unit: ""
    type: KPI
    origin: PACKAGE

filters:
  - id: apenas_producao
    displayName: "Apenas producao"
    pql: 'FILTER "o_custom_BOTExecucao"."ambiente" = ''PROD'';'
```

## Quick Reference — geração do slug do KPI

| Display Name | ID usado em `KPI(...)` |
|--------------|-----------------------|
| `# Execucoes` | `execucoes` |
| `Tempo médio de rodada (min)` | `tempo_m_dio_de_rodada_min_` |
| `Bots por gerência (média)` | `bots_por_ger_ncia_m_dia_` |
| `% Execuções abortadas` | `_execu_es_abortadas` |

Regras: minúsculo · não-alfanumérico → `_` · acento → `_` · `#`/`%` inicial descartado · renomear = novo ID = referências quebradas.

| Bloco YAML | Conteúdo |
|------------|----------|
| `records` / `attributes` | Objetos e atributos derivados (`type: ATTRIBUTE`) |
| `kpis` | Métricas (`type: KPI`, `origin: PACKAGE`) |
| `filters` | `pql: 'FILTER ...;'` |
| `variables` | `${...}` — se não resolver, a validação falha |
| `eventLogsV2` | Ver [event-logs.md](event-logs.md) |

## Common Mistakes

### Errado

```yaml
# Criar o KPI com nome provisório e renomear depois
- id: RPA_Metric_Executions
  displayName: "Execucoes (provisorio)"
# ... mais tarde renomeia para "# Execucoes" → slug muda de
#     "executions_provisorio_" para "executivas" e toda View que
#     referenciava KPI("executions_provisorio_") quebra
```

### Correto

```yaml
# Nome definitivo ANTES de criar. Sem acento, sem caractere especial além do # inicial.
- id: execucoes
  displayName: "# Execucoes"
  pql: 'COUNT("o_custom_BOTExecucao"."ID")'
  # descrição autoexplicativa: escopo, exclusões, ressalvas de leitura
```

**Gotchas de edição:** o lint reclama de propriedades que o backend aceita (`isDataModelFromBG`, `type: ATTRIBUTE`) — falso positivo. Em compensação, **entradas realmente inválidas podem ser descartadas em silêncio ao salvar**. Se uma colagem em massa "sumir" itens sem dizer quais, mude para criação item a item.

## Related

- [pql.md](pql.md)
- [event-logs.md](event-logs.md)
- [views-yaml.md](views-yaml.md)
- [../patterns/cockpit-assembly.md](../patterns/cockpit-assembly.md)
