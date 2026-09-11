# Boas Práticas de ID de Objeto e Evento

> **Purpose**: Gerar IDs que não duplicam, não fundem entidades e sobrevivem à carga incremental
> **Confidence**: 0.95
> **MCP Validated**: null (projeto real, ago/2026)

## Overview

Todo objeto e evento customizado precisa de um `ID` único. O motor da Celonis usa esse ID no **particionamento** interno, então ele deve ser o mais curto possível e usar o separador `::` entre os componentes. Três regras de ouro: (1) toda coluna do `PARTITION BY` que gera o registro precisa aparecer no ID, na mesma granularidade; (2) o ID só usa valores **imutáveis** da origem; (3) cada termo da concatenação precisa de `COALESCE`, porque `||` com um `NULL` zera o ID inteiro.

## The Pattern

```sql
-- ID de evento: prefixo curto + chaves imutáveis + desempate
'BOTTrx::'
  || COALESCE(codigoBot, 'NA')
  || '::' || TO_CHAR(dtInicio, 'YYYYMMDDHH24MISS')
  || '::' || COALESCE(chaveAcao, 'NA')
  || '::' || seqDesempate                       AS "ID"

-- ID de objeto (execução) reconstruído por sessionização
'BOTExec::'
  || COALESCE(codigoBot, 'NA')
  || '::' || seqSessao
  || '::' || COALESCE(hostName, 'NA')
  || '::' || COALESCE(userName, 'NA')            AS "ID"

-- A partição que gerou seqSessao/seqDesempate PRECISA ter as mesmas colunas do ID:
ROW_NUMBER() OVER (
  PARTITION BY codigoBot, hostName, userName     -- = colunas do ID do objeto
  ORDER BY dtInicio
)
```

## Quick Reference

| Regra | Consequência se violada |
|-------|-------------------------|
| Coluna do `PARTITION BY` ausente no ID | Entidades distintas fundidas (ex: execuções de 2 usuários viram uma, tempo de parede de 93 dias) |
| Granularidade diferente entre partição e ID | Duplicatas (ex: ID trunca timestamp no segundo, partição usa milissegundo → 50 duplicatas) |
| Valor de tabela editável (de-para) no ID | Cadastrar 1 linha nova muda todos os IDs; anti-join não reconhece o histórico; base reinserida duplicada |
| Termo sem `COALESCE` numa concatenação `\|\|` | ID inteiro vira `NULL` → `SQLSTATE 23502` (violação de NOT NULL) |
| ID longo | Particionamento do motor mais lento |

## Common Mistakes

### Errado

```sql
-- Partição por nomeAcao, mas o ID usa nomeEvento (valor do de-para)
ROW_NUMBER() OVER (PARTITION BY idExecucao, nomeAcao ORDER BY dtFim)  AS seq
...
'BOTTrx::' || idExecucao || '::' || nomeEvento || '::' || seq         AS "ID"
-- Resultado: 17.307 colisões de chave
```

### Correto

```sql
-- Partição e ID usam a MESMA chave bruta (nomeAcao), e o de-para vira atributo
ROW_NUMBER() OVER (PARTITION BY idExecucao, nomeAcao ORDER BY dtFim)  AS seq
...
'BOTTrx::' || idExecucao || '::' || nomeAcao || '::' || seq           AS "ID",
depara.nomeEvento                                                     AS "nomeEvento"  -- atributo, nao ID
```

## Related

- [vertica-sql.md](vertica-sql.md)
- [transformations.md](transformations.md)
- [../patterns/source-to-ocpm-pipeline.md](../patterns/source-to-ocpm-pipeline.md)
