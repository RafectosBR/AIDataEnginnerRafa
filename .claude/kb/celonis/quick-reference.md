# Celonis OCPM Quick Reference

> Tabelas de consulta rápida. Para exemplos de código, ver os arquivos linkados.
> **MCP Validated:** null — extraído de projeto real (ago/2026)

## Convenção de nomes de tabela

| Prefixo | Significa | Exemplo |
|---------|-----------|---------|
| `o_custom_*` | Objeto customizado | `o_custom_BOTExecucao` |
| `e_custom_*` | Evento customizado | `e_custom_BOTAtividade` |
| `r_custom_*` | Relação objeto-objeto | `r_custom_BOTExecucao__BOTMetadados` |
| `r_e_custom_*` | Relação evento-objeto | `r_e_custom_BOTAtividade__BOTExecucao` |
| `el_*` | Event log gerado pelo sistema | não pode ser marcado como default |

## Tipos de atributo OCPM

| Tipo | Uso | Gotcha |
|------|-----|--------|
| `String` | Texto | — |
| `Long integer` | Contagem, tempo em segundos | Valor monetário decimal declarado aqui é truncado para 0 **sem erro** |
| `Datetime` | Timestamps | — |
| `Floating point` | Todo valor monetário | Use sempre para R$/custo |
| `Boolean` | Flags | Aceita `NULL` — preserve o terceiro estado quando significativo |

## PQL — o que não existe

| Função SQL padrão | Substituto em PQL |
|-------------------|-------------------|
| `NULLIF(x, 0)` | `CASE WHEN x = 0 THEN NULL ELSE x END` |

Funções úteis: `PU_COUNT`, `PU_COUNT_DISTINCT`, `VARIANT`, `CALC_THROUGHPUT`, `REMAP_TIMESTAMPS`, `DAYS_BETWEEN`, `SECONDS_BETWEEN`, `ROUND_MONTH`, `ROUND_DAY`, `TODAY`.

## Vertica — restrições do motor

| Restrição | Erro | Contorno |
|-----------|------|----------|
| Funções analíticas não podem ser aninhadas | código `3587` | Pré-calcular `LAG`/`LEAD` em CTE ou tabela temporária |
| `UPDATE` não aceita função analítica direta | — | Tabela temporária com a função + `MERGE INTO` |
| `\|\|` retorna `NULL` se qualquer termo for `NULL` | `SQLSTATE 23502` (violação de NOT NULL) | `COALESCE` em cada termo da concatenação |

## Segmentação de tabela (Vertica)

| Cláusula | Quando |
|----------|--------|
| `SEGMENTED BY HASH(chave) ALL NODES` | Tabela grande agregada por uma chave |
| `UNSEGMENTED ALL NODES` | Tabela de referência **pequena** usada em muitos joins (replica em todos os nós) |

## Onde declarar cada relação

| Vínculo | Onde | Falha se errado |
|---------|------|-----------------|
| Objeto → objeto | Coluna na transformation do objeto (`Attributes`) | — |
| Evento → objeto raiz | Coluna na transformation do evento (`Attributes`) | — |
| Evento → objeto **adicional** | Script próprio na subpasta `Relationships` | `r_e_custom_*` carrega **0 linhas** com status `Success` |

## Componentes de View

| Componente | Robustez |
|------------|----------|
| `kpi-list`, `table` | Mais robustos — comece por eles |
| `process-explorer`, `variant-explorer` | Dependem do event log configurado |
| `columns-line-chart`, `columns-chart`, `pie-chart`, `stacked-columns-chart`, `histogram`, `pivot-table`, `bar-chart`, `case-explorer` | Dependem do encadeamento `visuals → encodings → field → dataSources.attributes.id` |
| `text-box`, `filter-dropdown`, `quick-filters`, `date-range` | Auxiliares |

## Decision Matrix

| Caso | Escolha |
|------|---------|
| Log só tem o grão fino mas a análise precisa do grão superior | Dois objetos (execução + transação) |
| Muitas atividades distintas que mudam com o tempo | Um tipo de evento + nome em atributo + relabel |
| Compor o ID de um evento | Só valores brutos imutáveis da origem |
| Linha atrapalha a análise mas está no meio de uma sessão | Manter com `flagEscopoAnalise` (não remover) |
| Colagem de YAML do KM falhou sem dizer o que quebrou | Criar item a item, KPIs autocontidos |
| Cadastro de custos sem chave de join | Pivotar para 1 linha por período, consumir por broadcast |

## Common Pitfalls

| Don't | Do |
|-------|-----|
| Aceitar a chave primária do requisito | `GROUP BY`/`HAVING` na amostra antes de codificar |
| `PARTITION BY` diferente da composição do ID | Mesma chave, mesma granularidade nos dois |
| Valor do de-para (editável) no ID | Valor bruto imutável da origem |
| Vínculo adicional de evento em `Attributes` | Subpasta `Relationships` + conferir contagem de linhas |
| `NULLIF` em KPI | `CASE WHEN ... THEN NULL` |
| Renomear KPI depois de criado | Nome definitivo antes — o ID é slug do Display Name |
| Colar KM inteiro em YAML | Criar item a item |
| `LIKE '%...%'` em filtro de custo | Tabela de escopo com valor exato |

## Related Documentation

| Tópico | Caminho |
|--------|---------|
| Pipeline completo | `patterns/source-to-ocpm-pipeline.md` |
| Cálculo derivado auditável | `patterns/auditable-derived-metric.md` |
| Índice completo | `index.md` |
| Metodologia (skill) | `.claude/skills/celonis-ocpm-rpa/SKILL.md` |
