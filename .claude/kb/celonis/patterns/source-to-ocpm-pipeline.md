# Pipeline Fonte Bruta → OCPM (T00–T08)

> **Purpose**: Sequência numerada de transformations que leva uma fonte bruta a objetos e eventos carregados na Celonis, com checkpoint bloqueante entre camadas
> **MCP Validated**: null — pipeline de referência extraído de um projeto real (cockpit RPA, ago/2026). Adapte os nomes e o número de objetos ao seu domínio.

## When to Use

- Você tem uma ou mais tabelas de origem e precisa de um modelo OCPM analisável
- A fonte quase certamente não bate com o documento de requisitos (chave, colunas, granularidade)
- Você quer uma ordem de execução clara, não um acúmulo de patches

## Implementation

```text
T00  Setup            DDL + tabelas de cadastro (de-para, aliases, escopo) com carga inicial
T01  Limpeza          normalização de encoding → normalização de categóricos → extração de
                      campos estruturados → identidade canônica (aliases, nulos recuperáveis) →
                      classificação motivoRejeicao / flagEscopoAnalise → sessionização (reconstrói
                      o grão superior) → geração de IDs com desempate → gravação de rejeitados →
                      carga incremental por anti-join
T02  Cadastro         FULL OUTER JOIN das fontes de metadados com precedência declarada →
                      normalização da chave organizacional → ciclo de vida observado no log →
                      semeadura congelada na 1ª carga → flags de qualidade → denominador de
                      rateio/agregação por período
T03  Referência       tabela sem chave de join → dicionário de constantes: escopo declarado em
                      tabela → pivot para 1 linha por período → carry-forward bidirecional →
                      flag de origem do valor → validação de período sem valor crítico
T04  Cálculo derivado fato por entidade × período → join de período → cada termo da fórmula em
                      coluna → resultado e razão → consolidado por área → leitura certificada × total
T05  Objetos          objetos por grão (não por tabela) → relações objeto-objeto como coluna →
                      tipos de atributo corretos (monetário = Floating point)
T06  Eventos          lê direto das tabelas de objeto → objeto raiz em Attributes → Time que
                      progride dentro do caso → coluna de ordenação (seqEvento)
T07  Relações evento  vínculos evento-objeto adicionais em scripts separados na subpasta
                      Relationships → conferir COUNT(*) das r_e_custom_*
T08  Objeto derivado  objeto no grão do cálculo (ex: entidade × ano), relacionado só com o
                      necessário (sem fechar ciclo)
```

### Checkpoint bloqueante ao fim de cada T

```sql
-- Unicidade do ID
SELECT "ID", COUNT(*) FROM <tabela> GROUP BY "ID" HAVING COUNT(*) > 1;   -- deve retornar 0 linhas

-- Nenhum valor não mapeado num campo de tipo
SELECT DISTINCT tipo FROM <tabela> WHERE tipo NOT IN (SELECT valor FROM cad_tipos);

-- Nenhum período com valor crítico nulo
SELECT periodo FROM ref_custos WHERE custo_critico IS NULL;

-- Idempotência: rodar a transformation 2x não muda a contagem
SELECT COUNT(*) FROM <tabela>;   -- antes e depois da 2ª execução

-- Auditoria pré-insert: COUNT(*) vs MAX(sequencial) por chave
SELECT chave, COUNT(*), MAX(seq) FROM staging GROUP BY chave HAVING COUNT(*) <> MAX(seq);
```

## Configuration

| Setting | Valor de referência | Descrição |
|---------|---------------------|-----------|
| Gap de sessionização | 900 s (15 min) | Ajuste ao ritmo do seu processo |
| Categorias de exclusão | `rejeitada` (sai da base) / `fora de escopo` (fica, sai da análise) | Nunca remova linha que quebra sessão |
| Carga | incremental por anti-join | ID estável é pré-requisito |
| Prefixo de dado sintético | `DEMO_` / `DEMO_` | Permite `WHERE` de limpeza depois |

## Example Usage

```text
Fase 1 (diagnóstico) revelou: chave primária proposta com 17.307 colisões, tipo de registro
"dataprep" ausente na amostra, mojibake em ~17k linhas, 30/41 entidades com ação única.
→ Fase 2: dataset sintético com schema de produção destrava a modelagem de eventos.
→ T01–T08 rodam em ordem, cada um com seu checkpoint.
→ Resultado: 552.576 transações/atividades, 14.140 execuções/marcos, relações populadas, IDs únicos.
```

## See Also

- [../concepts/vertica-sql.md](../concepts/vertica-sql.md)
- [../concepts/object-event-ids.md](../concepts/object-event-ids.md)
- [../concepts/transformations.md](../concepts/transformations.md)
- [auditable-derived-metric.md](auditable-derived-metric.md)
