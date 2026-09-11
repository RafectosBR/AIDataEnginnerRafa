# Montagem do Cockpit (Knowledge Model + View)

> **Purpose**: Levar objetos e eventos carregados até um cockpit navegável, sem perder itens em colagens de YAML que falham em silêncio
> **MCP Validated**: null — extraído de projeto real (ago/2026)

## When to Use

- Objetos e eventos já carregados, perspectiva versionada e deployada
- Você precisa de indicadores + Process Explorer + filtros num único cockpit
- Uma tentativa de colar o Knowledge Model inteiro em YAML "sumiu" com itens

## Implementation

```text
1. Perspectiva  → criar versão do OCDM → deploy   (senão o KM não enxerga os objetos)

2. Knowledge Model (key: km<algo>)
   records:
     - atributos do event log gerados pela UI + atributos derivados de faixa/agrupamento
   kpis:
     - blocos temáticos: operação | processo | financeiro | qualidade do dado
     - KPIs AUTOCONTIDOS (não dependem de atributo derivado) → criáveis em qualquer ordem
     - nome definitivo antes de criar; sem acento; prefixo consistente (ex: "#")
     - descrição autoexplicativa: escopo, exclusões, ressalvas de leitura
   filters:
     - reutilizáveis (ambiente, período, área)
   eventLogsV2:
     - leadObjectId, sortingColumn, relabel

3. View (key: <algo>) — criar VAZIA na UI primeiro
   - metadata.key = key gerada; knowledgeModelKey = key do KM
   - abas por tema:
       Visão Geral  → kpi-list + columns-line-chart por período + table por área
       Processo     → kpi-list + process-explorer + variant-explorer
       <Financeiro> → kpi-list + columns-chart por período + table por entidade
       Qualidade    → kpi-list + table de status/inatividade + % de dado inferido
   - toda referência KPI("...") usa o SLUG real gerado do Display Name

4. Se a colagem em massa falhar sem diagnóstico
   → mudar para criação item a item, com catálogo copiável
   → cada KPI reescrito para ser autocontido
```

## Configuration

| Setting | Valor | Descrição |
|---------|-------|-----------|
| Blocos de KPI | operação / processo / financeiro / qualidade do dado | Um bloco por aba |
| KPIs de qualidade | expostos junto dos de negócio | Cria pressão natural pela curadoria |
| Métrica com dado falso (não só incompleto) | fora do cockpit até a causa resolver | Documentar a exclusão e a condição de retorno |
| Estratégia de criação | item a item quando YAML em massa falha opaco | Diagnosticabilidade > velocidade |

## Example Usage

```text
Projeto de referência: KM com ~28 KPIs em 4 blocos, 8 filtros, eventLogsV2 com
leadObjectId = o_custom_BOTExecucao, sortingColumn = seqEvento, relabel de
e_custom_BOTAtividade por nomeEvento.
View com 4 abas rodando sobre 552.576 atividades e 14.140 execuções.
tempoLoopSeg / tempoDataprepSeg / tempoOciosoSeg ficaram FORA do cockpit até
o atributo de duração de etapa ser aplicado (métrica exibiria valor falso).
```

## See Also

- [../concepts/knowledge-model-yaml.md](../concepts/knowledge-model-yaml.md)
- [../concepts/views-yaml.md](../concepts/views-yaml.md)
- [../concepts/event-logs.md](../concepts/event-logs.md)
