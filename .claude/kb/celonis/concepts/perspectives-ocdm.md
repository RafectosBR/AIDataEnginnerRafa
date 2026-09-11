# Perspectivas e Deploy do OCDM

> **Purpose**: Montar o recorte do modelo de dados sem ciclos e deixá-lo visível para o Knowledge Model
> **Confidence**: 0.85
> **MCP Validated**: null (projeto real, ago/2026)

## Overview

Uma **perspectiva** é um recorte do object-centric data model (OCDM) que declara quais objetos, eventos e relações entram numa análise. A regra dura: **apenas um caminho de relação por par de objetos**. Atalhos criados por conveniência de PQL podem fechar um ciclo — a relação continua existindo no modelo de dados, mas não pode entrar na perspectiva. Depois de salvar, é preciso **criar uma versão do OCDM e fazer deploy** antes que o Knowledge Model consiga referenciar a perspectiva.

## The Pattern

```text
Cadeia válida (sem ciclo):
  BOTMetadados ──1:N──> BOTExecucao ──1:N──> BOTTransacao
       │                     ▲
       └────── 1:N ──────────┘  (BOTCusto ──1:N──> BOTExecucao também entra)

Atalho que FECHA CICLO (fica fora da perspectiva):
  BOTMetadados ──1:N──> BOTTransacao   ← existe no modelo, NÃO marcar como Included
```

Passos:
1. Criar a perspectiva, marcar as relações como **Included** (só um caminho por par).
2. Deixar de fora qualquer atalho que feche ciclo.
3. Salvar → **criar versão do OCDM** → **deploy**.
4. Só então o objeto líder aparece na lista ao criar o event log no Knowledge Model.

## Quick Reference

| Item | Regra |
|------|-------|
| Caminhos por par de objetos | Exatamente **1** |
| Ciclo na perspectiva | Proibido — a carga falha |
| Relação fora da perspectiva | Continua no modelo de dados, só não é analisável ali |
| Versão + deploy do OCDM | Obrigatório após salvar, antes do KM enxergar a perspectiva |
| Sintoma de "esqueci o deploy" | Objeto líder não aparece na lista de event log |

## Common Mistakes

### Errado

```text
Marcar as 4 relações como Included:
  Metadados↔Execucao, Execucao↔Transacao, Custo↔Execucao, Metadados↔Transacao
→ Metadados↔Transacao + Metadados↔Execucao↔Transacao = dois caminhos = ciclo
→ a perspectiva não carrega
```

### Correto

```text
Incluir só: Metadados↔Execucao, Execucao↔Transacao, Custo↔Execucao
Deixar Metadados↔Transacao fora (o vínculo é alcançável via Execucao)
Salvar → versão do OCDM → deploy
```

## Related

- [transformations.md](transformations.md)
- [event-logs.md](event-logs.md)
- [knowledge-model-yaml.md](knowledge-model-yaml.md)
