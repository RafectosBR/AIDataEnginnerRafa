# Vertica — Motor SQL das Transformations

> **Purpose**: Escrever transformations que rodam no Vertica sem esbarrar nas restrições que o Postgres/T-SQL não têm
> **Confidence**: 0.90
> **MCP Validated**: null (projeto real, ago/2026)

## Overview

As transformations da Celonis rodam no Vertica. Três restrições pegam quem vem de Oracle/SQL Server: (1) funções analíticas **não podem ser aninhadas** (erro `3587`); (2) `UPDATE` não aceita função analítica direta; (3) concatenação com `||` retorna `NULL` se qualquer termo for `NULL`. `CONDITIONAL_TRUE_EVENT` é a função-chave para sessionizar log sem ID de execução.

## The Pattern

```sql
-- 1. Sessionização: LAG pré-calculado em CTE (não pode aninhar analítica)
WITH base AS (
  SELECT
    l.*,
    LAG(l.dtFim) OVER (
      PARTITION BY l.codigoBot, l.hostName, l.userName ORDER BY l.dtInicio
    ) AS dtFimAnterior
  FROM staging_log l
)
SELECT
  b.*,
  CONDITIONAL_TRUE_EVENT(
    b.dtFimAnterior IS NULL
    OR DATEDIFF(second, b.dtFimAnterior, b.dtInicio) > 900   -- gap de 15 min
  ) OVER (PARTITION BY b.codigoBot, b.hostName, b.userName ORDER BY b.dtInicio)
    AS seqSessao
FROM base b;

-- 2. UPDATE em massa que depende de ordenação → tabela temporária + MERGE
CREATE LOCAL TEMPORARY TABLE tmp_seq ON COMMIT PRESERVE ROWS AS
  SELECT "ID", ROW_NUMBER() OVER (PARTITION BY idExecucao ORDER BY dtFim) AS seq
  FROM "e_custom_BOTAtividade";
MERGE INTO "e_custom_BOTAtividade" t USING tmp_seq s ON t."ID" = s."ID"
  WHEN MATCHED THEN UPDATE SET seqEvento = s.seq;

-- 3. Concatenação segura
'BOTExec::' || COALESCE(codigoBot,'NA') || '::' || COALESCE(hostName,'NA')  AS "ID"

-- 4. Segmentação da tabela de saída
-- tabela grande agregada por chave:
--   ... SEGMENTED BY HASH(codigoBot) ALL NODES
-- tabela de referência pequena usada em muitos joins:
--   ... UNSEGMENTED ALL NODES
```

## Quick Reference

| Restrição | Erro / sintoma | Contorno |
|-----------|----------------|----------|
| Função analítica aninhada | código `3587` | Pré-calcular `LAG`/`LEAD`/`ROW_NUMBER` em CTE, referenciar como coluna comum |
| `UPDATE` com função analítica | rejeitado | Tabela temporária com a função + `MERGE INTO` |
| `\|\|` com termo `NULL` | ID `NULL` → `SQLSTATE 23502` | `COALESCE` em cada termo |
| `CONDITIONAL_TRUE_EVENT(cond) OVER (...)` | — | Incrementa contador a cada vez que `cond` é verdadeira na partição; base da sessionização |
| `SEGMENTED BY HASH(chave) ALL NODES` | — | Tabela grande agregada por uma chave |
| `UNSEGMENTED ALL NODES` | replica em todos os nós | Só para tabela de referência **pequena** |

## Common Mistakes

### Errado

```sql
-- Analítica dentro de analítica
CONDITIONAL_TRUE_EVENT(
  DATEDIFF(second, LAG(dtFim) OVER (PARTITION BY codigoBot ORDER BY dtInicio), dtInicio) > 900
) OVER (PARTITION BY codigoBot ORDER BY dtInicio)   -- erro 3587
```

### Correto

```sql
-- LAG numa CTE, depois CONDITIONAL_TRUE_EVENT lê a coluna já pronta
WITH base AS (
  SELECT *, LAG(dtFim) OVER (PARTITION BY codigoBot ORDER BY dtInicio) AS dtFimAnt
  FROM staging_log
)
SELECT CONDITIONAL_TRUE_EVENT(DATEDIFF(second, dtFimAnt, dtInicio) > 900)
       OVER (PARTITION BY codigoBot ORDER BY dtInicio) AS seqSessao
FROM base;
```

## Related

- [object-event-ids.md](object-event-ids.md)
- [../patterns/source-to-ocpm-pipeline.md](../patterns/source-to-ocpm-pipeline.md)
