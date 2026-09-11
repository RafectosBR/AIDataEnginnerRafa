# Transformations de Objeto e Evento

> **Purpose**: Escrever os scripts que populam objetos, eventos e suas relações — e evitar a falha silenciosa mais cara do OCPM
> **Confidence**: 0.95
> **MCP Validated**: null (projeto real, ago/2026)

## Overview

Ao criar um tipo de objeto/evento na UI (Objects and Events), a Celonis provisiona a tabela e espera uma transformation SQL que a preenche. Relações objeto-objeto viram **colunas** na transformation do objeto. Cada evento tem **um** objeto raiz, declarado como coluna no script de `Attributes`; qualquer vínculo evento-objeto **adicional** precisa de um script próprio na subpasta `Relationships`. Colocar o vínculo adicional no lugar errado não gera erro — a tabela de relação carrega com 0 linhas e o job reporta `Success`.

## The Pattern

```sql
-- Transformation de OBJETO: relação objeto->objeto declarada como coluna
-- (o valor é o ID recriado do objeto de destino)
SELECT
  'BOTExec::' || e.codigoBot || '::' || e.seqSessao   AS "ID",
  e.dtInicio                                          AS "dataInicio",
  'BOTMeta::' || e.codigoBot                          AS "BOTMetadados"  -- <- a relação
FROM staging_execucoes e;

-- Transformation de EVENTO: objeto raiz como coluna em Attributes
SELECT
  a."ID"                                              AS "ID",
  a.nomeAtividade                                     AS "nomeEvento",
  a.dtFim                                             AS "Time",
  a.idExecucao                                        AS "BOTExecucao"   -- <- objeto RAIZ
FROM "o_custom_BOTTransacao" a;                        -- lê direto da tabela de objeto

-- Vínculo adicional evento->objeto: script SEPARADO em Relationships/BOTMetadados
SELECT
  a."ID"          AS "BOTAtividade",
  a.codigoBot_id  AS "BOTMetadados"
FROM "e_custom_BOTAtividade" a;
```

## Quick Reference

| Vínculo | Onde declarar | Sintaxe |
|---------|---------------|---------|
| Objeto → objeto | Coluna na transformation do objeto (`Attributes`) | `'PREFIXO::' \|\| chave AS "NomeDoObjetoDestino"` |
| Evento → objeto raiz | Coluna na transformation do evento (`Attributes`) | `origem.fk AS "NomeDoObjetoRaiz"` |
| Evento → objeto adicional | Script próprio em `Relationships → <Objeto>` | `SELECT evento_id AS "NomeEvento", objeto_id AS "NomeObjeto"` |
| Referência a tabela de objeto | Direto, sem datasource | `"o_custom_BOTExecucao"` |
| Referência a tabela do data pool | Com datasource | `<%=DATASOURCE:NOME_DO_POOL%>."TABELA"` |

## Common Mistakes

### Errado

```sql
-- Vínculo adicional colocado como coluna no script de Attributes do evento
SELECT
  a."ID"                AS "ID",
  a.idExecucao          AS "BOTExecucao",
  a.codigoBot_id        AS "BOTMetadados"   -- <- FALHA SILENCIOSA
FROM "o_custom_BOTTransacao" a;
-- r_e_custom_BOTAtividade__BOTMetadados carrega 0 linhas, job = Success
```

### Correto

```sql
-- Attributes: só o objeto raiz
SELECT a."ID" AS "ID", a.idExecucao AS "BOTExecucao"
FROM "o_custom_BOTTransacao" a;

-- Relationships/BOTMetadados: script separado
SELECT a."ID" AS "BOTAtividade", e.codigoBot_id AS "BOTMetadados"
FROM "e_custom_BOTAtividade" a
JOIN "o_custom_BOTExecucao" e ON e."ID" = a.idExecucao;
```

**Sempre** confira `SELECT COUNT(*) FROM "r_e_custom_*"` depois da carga — não confie só no status do job.

## Related

- [ocpm-naming-conventions.md](ocpm-naming-conventions.md)
- [object-event-ids.md](object-event-ids.md)
- [perspectives-ocdm.md](perspectives-ocdm.md)
