# Convenção de Nomes de Tabela OCPM

> **Purpose**: Nomear tabelas de objeto, evento e relação de forma que a plataforma e os scripts se entendam
> **Confidence**: 0.90
> **MCP Validated**: null (projeto real, ago/2026)

## Overview

No modelo object-centric da Celonis, cada tabela tem um prefixo que declara seu papel (`o_` objeto, `e_` evento, `r_` relação), um namespace (`custom` para conteúdo criado por usuário) e o nome do tipo. A plataforma provisiona a tabela física quando o tipo é criado na UI — o nome exato pode variar por versão e **deve ser confirmado** no ambiente antes de referenciá-lo num script.

## The Pattern

```text
o_custom_BOTExecucao                          -- objeto: 1 linha por rodada de bot
e_custom_BOTAtividade                          -- evento: 1 linha por passo executado
r_e_custom_BOTAtividade__BOTExecucao           -- relação evento->objeto (duplo underscore separa os lados)
r_custom_BOTExecucao__BOTMetadados             -- relação objeto->objeto
el_<algo>                                      -- event log gerado pelo sistema (nao pode ser default)
```

Regra de composição: `<prefixo>_<namespace>_<TipoDeOrigem>__<TipoDeDestino>` para relações; `<prefixo>_<namespace>_<Tipo>` para objetos e eventos.

## Quick Reference

| Prefixo | Papel | Onde a relação é populada |
|---------|-------|---------------------------|
| `o_custom_*` | Objeto | — |
| `e_custom_*` | Evento | — |
| `r_custom_*` | Relação objeto→objeto | Coluna na transformation do objeto |
| `r_e_custom_*` | Relação evento→objeto | Objeto raiz: `Attributes`. Adicional: subpasta `Relationships` |
| `el_*` | Event log do sistema | Não pode ser marcado como default |

## Common Mistakes

### Errado

```sql
-- Assumir o nome da tabela de objeto sem confirmar no ambiente
SELECT * FROM "o_custom_bot_execucao";   -- pode ser o_custom_BOTExecucao, varia por versao
```

### Correto

```sql
-- Confirmar o nome exato na UI (Objects and Events) antes de escrever o script,
-- e referenciar a tabela de objeto direto, sem prefixo de datasource:
SELECT e."ID", e.idExecucao
FROM "o_custom_BOTExecucao" e;
```

## Related

- [transformations.md](transformations.md)
- [object-event-ids.md](object-event-ids.md)
- [perspectives-ocdm.md](perspectives-ocdm.md)
