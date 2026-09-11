# Cálculo Derivado Auditável

> **Purpose**: Modelar uma métrica calculada (ROI, custo rateado, SLA, aderência) de forma que um auditor refaça o número olhando só para a linha
> **MCP Validated**: null — extraído de um modelo de ROI de projeto real (ago/2026); o padrão vale para qualquer cálculo derivado.

## When to Use

- O projeto tem um número calculado que alguém de negócio vai questionar
- A fórmula tem termos que hoje vêm de fontes diferentes (volume, custo, denominador de rateio)
- Parte do insumo é inferida/heurística e você não pode simplesmente omitir os registros incertos

## Implementation

```text
1. Objeto dedicado no grão do cálculo
   - Não recalcule via PQL a partir de objetos existentes se o denominador não existe em nenhum
   - Crie um objeto no grão certo (ex: entidade × período), 1 linha = 1 cálculo

2. Cada termo da fórmula em coluna própria e visível
   - volume, tempoUnitario, custoSegundo, economiaBruta ...
   - qtdEntidadesNaArea (denominador), investimentoRecorrenteGerencia (valor cheio),
     investimentoRateado (resultado do rateio) — os três lado a lado

3. Rateio compartilhado entre N entidades
   - Exponha N e o valor cheio junto do rateado (não esconda a conta)
   - Denominador reflete a realidade do PERÍODO, não a de hoje
     (entidade hoje inativa contribuiu nos períodos em que operou)

4. Duas leituras quando há dado inferido
   - "Certificada" (só o que tem dado confiável) × "Total" (tudo)
   - % de dado inferido como indicador próprio no cockpit

5. Validação nos dois extremos
   - Rode a fórmula num caso deliberadamente NEGATIVO
   - Modelo que nunca dá resultado ruim não é modelo, é carimbo
```

```sql
-- Objeto BOTRoiAno — 1 linha por entidade × ano, cada termo visível
SELECT
  'ROI::' || m.codigoBot || '::' || f.ano                      AS "ID",
  m.codigoBot                                                  AS "BOTMetadados",
  f.ano                                                        AS "ano",
  f.volumeTotal                                                AS "volume",
  f.tempoParedeSegTotal                                        AS "tempoParedeSeg",
  c.custoSegundoMOI                                            AS "custoSegundo",
  f.volumeTotal * f.tempoUnitarioAnalista * c.custoHoraAnalista AS "economiaBrutaAno",
  n.qtdBotsNaArea                                              AS "qtdEntidadesNaArea",
  cg.investimentoRecorrenteGerencia                            AS "investimentoCheioGerencia",
  cg.investimentoRecorrenteGerencia / n.qtdBotsNaArea          AS "investimentoRateado",
  -- resultado e razão, com guarda de divisão por zero (PQL não tem NULLIF):
  f.economiaBrutaAno - (cg.investimentoRecorrenteGerencia / n.qtdBotsNaArea)  AS "resultadoLiquidoAno"
FROM fato_bot_ano f
JOIN "o_custom_BOTMetadados" m ON m.codigoBot = f.codigoBot
JOIN ref_custos c             ON c.ano = f.ano
JOIN denom_area_ano n         ON n.gerencia = m.gerencia AND n.ano = f.ano
JOIN custo_gerencia_ano cg    ON cg.gerencia = m.gerencia AND cg.ano = f.ano;
```

## Configuration

| Setting | Default | Descrição |
|---------|---------|-----------|
| Grão do objeto de cálculo | entidade × período | O grão em que o denominador de rateio existe |
| Regra de rateio | divisão igual | A soma das partes reconstitui o todo por construção — ideal em auditoria |
| Denominador (N) | todas as entidades do período | Inclui inativas que operaram no período |
| Relação do objeto de cálculo | só com o dimensional (ex: Metadados) | Relacionar com custo fecharia ciclo — o ano já é atributo |

## Example Usage

```text
KPI de razão no Knowledge Model (com a correção do NULLIF):
  SUM("o_custom_BOTRoiAno"."resultadoLiquidoAno") * 100.0
  / CASE WHEN SUM("o_custom_BOTRoiAno"."investimentoTotalAno") = 0
         THEN NULL ELSE SUM("o_custom_BOTRoiAno"."investimentoTotalAno") END

Cockpit expõe: ROI Certificado × ROI Total lado a lado, % de go-live inferido,
# de anos com custo herdado.
```

## See Also

- [../concepts/pql.md](../concepts/pql.md)
- [../concepts/perspectives-ocdm.md](../concepts/perspectives-ocdm.md)
- [source-to-ocpm-pipeline.md](source-to-ocpm-pipeline.md)
