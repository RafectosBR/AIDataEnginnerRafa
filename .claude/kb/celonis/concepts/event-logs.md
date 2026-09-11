# Event Logs

> **Purpose**: Definir o que é um "caso", garantir ordem determinística e rotular atividades sem explodir o número de tipos de evento
> **Confidence**: 0.90
> **MCP Validated**: null (projeto real, ago/2026)

## Overview

O event log liga objetos e eventos numa sequência analisável. Três parâmetros decidem se o Process Explorer mostra algo útil: **lead object** (o que é um caso), **sorting column** (desempate quando timestamps empatam) e **relabel** (diferenciar atividades por um atributo, em vez de criar um tipo de evento por atividade). A criação de event log no Perspective Builder está sendo descontinuada em favor do Knowledge Model (`eventLogsV2`).

## The Pattern

```yaml
# Knowledge Model — bloco eventLogsV2
eventLogsV2:
  - id: el_execucao_bot
    leadObjectId: o_custom_BOTExecucao          # 1 caso = 1 execução
    sortingColumn: seqEvento                    # ROW_NUMBER de desempate
    activityDetailAttributes:
      - ActivityName
      - nomeEvento                              # relabel: nome da atividade vem de atributo
```

```sql
-- A sorting column é gerada na transformation do evento:
ROW_NUMBER() OVER (
  PARTITION BY idExecucao
  ORDER BY dtFim, dtInicio, "ID"                -- critérios de desempate em cascata
) AS seqEvento
```

## Quick Reference

| Parâmetro | Função | Gotcha |
|-----------|--------|--------|
| `leadObjectId` | Define o caso | Grão fino demais → 1 evento por caso (sem fluxo); grão grosso demais → histórico todo num traço só |
| `sortingColumn` | Desempata timestamps iguais | Sem ela, a ordem vem de detalhe de implementação (alfanumérica) e o grafo mostra variantes que não existem |
| `relabel` (`activityDetailAttributes`) | Nome da atividade via atributo | Só use atributo de **texto**. Atributo numérico gera agrupamento por valor distinto e pode estourar limites |
| Aba "Event Logs" da Perspectiva | Eventos indiretamente ligados ao lead object | Criação ali está sendo descontinuada; event logs `el_*` do sistema não podem ser default |
| Campo `Time` do evento | Timestamp que ordena o fluxo | Precisa **progredir** dentro do caso. Se for constante (ex: cronômetro acumulado gravando `dtInicio` fixo), o tempo entre atividades é zero e o explorador perde o gargalo — troque para `dtFim` |

## Common Mistakes

### Errado

```yaml
# 57 tipos de evento, um por atividade
# → 57 cadastros, e um novo toda vez que o processo ganha um passo
eventTypes: [Login, AbrirTela, Consultar, ..., Logout]   # insustentável
```

### Correto

```yaml
# 1 tipo de evento (BOTAtividade) + nome da atividade em atributo + relabel
# → mudar o de-para muda o rótulo sem invalidar nenhum ID
eventLogsV2:
  - id: el_execucao_bot
    leadObjectId: o_custom_BOTExecucao
    sortingColumn: seqEvento
    activityDetailAttributes: [nomeEvento]
```

## Related

- [knowledge-model-yaml.md](knowledge-model-yaml.md)
- [perspectives-ocdm.md](perspectives-ocdm.md)
- [object-event-ids.md](object-event-ids.md)
