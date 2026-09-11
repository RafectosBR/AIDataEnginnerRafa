# Skill: RPA Process Mining com Celonis OCPM

*Metodologia + referência técnica para construir cockpits de process mining object-centric (OCPM)
na Celonis a partir de logs brutos de execução de RPA. v1 -- extraída de um projeto real
(ago/2026), evolui conforme novos projetos/aulas. Copie este arquivo inteiro como contexto de
projeto no Cursor, num `.github/copilot-instructions.md`, ou em qualquer assistente de código.*

**Quando usar:** você tem uma tabela bruta de logs de execução de robôs (RPA) e precisa construir,
na Celonis, (a) uma visão de processo real (Process Explorer) e (b) indicadores de
negócio/ROI auditáveis -- partindo de dados que quase certamente não batem com o que o
documento de requisitos descreve.

---

## 1. Processo -- as 8 Fases

### Fase 1 -- Leitura do pedido e diagnóstico da amostra
**Objetivo:** testar cada premissa do documento de requisitos contra os dados reais antes de
escrever qualquer código.
**Ações:** ler o documento de requisitos por completo -> perfilar o dataset (linhas, nulos por
coluna, cardinalidade, ranges de data) -> testar empiricamente a chave primária proposta e contar
duplicatas -> confirmar que as colunas citadas no requisito existem de fato -> medir o impacto
isolado de cada regra de limpeza proposta -> detectar encoding/aliases/divergências de identidade
-> produzir diagnóstico com números e backlog de perguntas por criticidade.
**Heurística:** nunca aceite a chave primária proposta sem testá-la -- um `GROUP BY/HAVING` sobre
a amostra custa minutos e evita descobrir dezenas de milhares de duplicatas depois da carga em
produção.
**Erro comum:** aceitar o requisito como verdade e começar a codificar; confundir amostra com
base completa (a amostra tinha 84 mil linhas, a produção 578 mil no projeto de referência).
**Resultado esperado:** diagnóstico com bloqueadores quantificados + lista de decisões pendentes
do cliente.

### Fase 2 -- Dataset sintético para destravar modelagem
**Objetivo:** construir e validar a modelagem quando o dado real ainda não tem a estrutura futura
esperada.
**Ações:** reproduzir o cenário do requisito em dados sintéticos com o schema idêntico ao de
produção -> plantar variantes de processo (caminho feliz, retentativa, aborto, exceção) -> plantar
sujeira controlada, uma linha por regra de limpeza, com manifesto auditável -> fixar seed pra
reprodutibilidade -> definir teste de aceite (quantas linhas devem sobrar / cair em rejeitados).
**Heurística:** quando o dado real não tem a estrutura futura, gere dado sintético com a forma
esperada em vez de esperar. O dataset com sujeira plantada vira o teste de aceite da limpeza.
**Erro comum:** gerar dados "limpos demais" que não exercitam as regras de limpeza; não
documentar qual regra cada linha suja testa.
**Resultado esperado:** CSV com schema de produção, variantes reais e manifesto do que deve ser
descartado.

### Fase 3 -- Limpeza e construção de identidade
**Objetivo:** transformar o log bruto em base confiável, com IDs únicos e rastreabilidade do que
foi descartado.
**Ações:** normalizar encoding antes de agrupar por texto -> normalizar categóricos -> extrair
info estruturada de campos de caminho -> resolver identidade canônica (aliases, nulos
recuperáveis) -> classificar cada linha (rejeitada / fora de escopo / válida) -> sessionizar pra
reconstruir o grão superior -> gerar IDs com desempate -> gravar rejeitados com motivo -> carregar
de forma incremental por anti-join.
**Decisão-chave:** duas categorias de exclusão distintas -- "rejeitada" sai da base; "fora de
escopo" fica na base e sai só da análise (remover linha do meio de uma sessão quebra a
sessionização).
**Heurística:** antes de descartar por regra global (fim de semana, horário), verifique se o
comportamento é recorrente na entidade -- se for agenda, não é lixo. Classifique por desvio do
padrão da própria entidade, não por regra fixa.
**Erro comum:** partição do `ROW_NUMBER` divergir da composição do ID; usar valor mutável no ID;
descartar linha que quebra a sessionização; filtrar por negação em campo com mais de dois valores.
**Resultado esperado:** tabela cumulativa limpa + tabela de rejeitados auditável.

### Fase 4 -- Unificação de cadastro e ciclo de vida
**Objetivo:** consolidar fontes de metadados e derivar atributos de ciclo de vida que ainda não
existem como cadastro formal.
**Ações:** `FULL OUTER JOIN` entre fontes de cadastro com precedência declarada -> normalizar
chave de agrupamento organizacional -> observar ciclo de vida no log (primeira/última ocorrência)
-> semear cadastro na primeira carga e congelar -> derivar status e flags de qualidade -> calcular
o denominador de rateio por período.
**Heurística:** para atributo sem cadastro ainda, use o padrão **declarado + inferido + origem
visível** -- tudo a jusante lê só a coluna efetiva, então o cadastro pode ser preenchido aos
poucos sem reescrever regra nenhuma.
**Erro comum:** recalcular o valor inferido a cada carga (histórico muda sozinho); deixar
variação de grafia criar grupo duplicado no denominador do rateio.
**Resultado esperado:** cadastro unificado com ciclo de vida e denominador de rateio por período.

### Fase 5 -- Tabela de referência de custos
**Objetivo:** transformar cadastro de custos sem chave de join em dicionário de constantes por
período.
**Ações:** declarar explicitamente quais linhas de custo alimentam cada componente -> pivotar
pra uma linha por período -> aplicar carry-forward bidirecional -> marcar origem de cada valor
(vigência própria ou herdada) -> validar que nenhum período ficou sem valor crítico.
**Heurística:** quando existem linhas concorrentes pro mesmo componente, declare a escolha numa
tabela de escopo em vez de embutir no SQL -- a correção não exige mexer em código depois.
**Erro comum:** `LIKE` genérico casar com a linha errada e `MAX()` escolher o valor mais caro;
período sem valor zerar o cálculo em silêncio.
**Resultado esperado:** uma linha por período, todos os componentes preenchidos, origem
rastreável.

### Fase 6 -- Modelo financeiro auditável
**Objetivo:** calcular o retorno com cada termo da fórmula visível e refazível.
**Ações:** montar o fato por entidade x período -> trazer custo via join de período -> trazer o
denominador de rateio -> expor cada termo em coluna própria -> calcular resultado e razão ->
produzir consolidado por área -> produzir duas leituras (certificada e total).
**Heurística:** modelo de retorno que nunca dá negativo não é modelo, é carimbo -- valide a
fórmula nos dois extremos, incluindo um caso deliberadamente negativo.
**Erro comum:** somar duração de linhas que se sobrepõem; contar volume de preparação junto com o
de transação; usar negação em filtro de tipo.
**Resultado esperado:** uma linha por entidade x período, com fórmula auditável.

### Fase 7 -- Modelagem object-centric (OCPM)
**Objetivo:** levar o dado preparado a objetos e eventos, com cardinalidade explícita e sem
ciclos.
**Ações:** definir objetos por grão (não por tabela de origem) -> definir cardinalidade de cada
relação -> escolher um único caminho por par de objetos -> definir tipo de dado de cada atributo
-> definir eventos (quantos tipos, objeto raiz de cada um) -> criar eventos sintéticos de marco
quando o processo tem atividade única -> adicionar coluna de ordenação quando timestamps podem
empatar.
**Heurística:** o objeto líder define o que é um "caso" no explorador de processo -- escolha o
grão que produz "uma execução = um traço"; grão acima ou abaixo produz diagrama inútil. Prefira
**um** tipo de evento com atributo de nome + relabel em vez de N tipos de evento por atividade.
**Erro comum:** atalho de relação criar ciclo; declarar vínculo adicional no lugar errado e
carregar 0 linhas sem erro (falha silenciosa); declarar valor monetário como inteiro e zerar o
cálculo.
**Resultado esperado:** objetos e eventos carregados, relações populadas, IDs únicos.

### Fase 8 -- Camada semântica e visualização
**Objetivo:** expor indicadores e o fluxo de processo pro usuário final.
**Ações:** criar atributos derivados de agrupamento -> criar indicadores organizados por tema ->
criar filtros reutilizáveis -> configurar event log (objeto líder, coluna de ordenação, relabel)
-> montar a visualização em abas por tema.
**Heurística:** escreva o nome definitivo do indicador antes de criá-lo -- em ferramenta que gera
o identificador a partir do nome, renomear depois quebra tudo que referencia. Indicadores
autocontidos (sem depender de atributo derivado) reduzem acoplamento.
**Erro comum:** colar YAML grande de uma vez e não conseguir descobrir onde está o erro; assumir
que o identificador do indicador é o que foi digitado.
**Resultado esperado:** cockpit com abas de operação, processo, retorno e qualidade do dado.

---

## 2. Regras de Colaboração (lições aprendidas com o cliente/usuário)

**Diagnóstico e validação antes de codificar**
- Ler o documento de requisitos por completo antes de propor qualquer solução.
- Testar cada premissa do requisito contra os dados reais -- não assumir que o requisito é fato.
- Conhecimento de domínio do usuário precede diagnóstico técnico: antes de fechar um diagnóstico
  sobre comportamento operacional, pergunte como o sistema realmente opera -- pode eliminar
  hipóteses inteiras (ex: "sobreposição de horários" parecia paralelismo, mas era estrutural).
- Pedir exemplos reais de artefatos já em produção no ambiente do usuário antes de escrever código
  pra plataforma pouco documentada -- eles revelam convenção que a documentação omite.

**Não travar, destravar**
- Ao encontrar bloqueio de estrutura ausente nos dados, oferecer dataset sintético com o schema
  de produção como caminho de destravamento, em vez de só reportar o bloqueio.
- Ao avaliar atalho proposto pelo usuário, checar se ele resolve a causa raiz e quais efeitos
  colaterais gera; oferecer a alternativa que preserva o que já funciona.

**Decisões, contradições e pontas soltas**
- Ao propor regra de rateio/distribuição, apresentar a opção simples como alternativa legítima --
  simplicidade auditável pode vencer sofisticação estatística.
- Quando duas decisões do usuário se contradizem, expor a contradição com dado concreto e
  oferecer as saídas possíveis -- nunca escolher uma silenciosamente.
- Atributo derivado exige estratégia completa: quando congela, quem sobrescreve, o que acontece
  na recarga, como a origem do valor fica visível. Meia definição não é aceitável.
- Quando uma decisão estrutural muda vários artefatos a jusante, perguntar antes de produzir.
- Quando o usuário propõe um mecanismo, preservar a intenção e refinar a mecânica (explicitando
  os furos) em vez de substituir a ideia por outra.

**Evidência muda decisão**
- Antes de aplicar regra de descarte global, verificar se o comportamento é recorrente em alguma
  entidade -- apresentar o número e propor classificação por desvio do padrão da própria entidade.
- Volume concentrado num horário/dia específico é sinal de agenda, não de ruído -- confirmar
  antes de descartar.
- Nunca calibrar filtro de cadastro por rótulo de documento -- pedir os valores reais (`SELECT
  DISTINCT`) antes de escrever o filtro.

**Entrega e comunicação**
- Após duas ou três correções sobre o mesmo artefato, consolidar num arquivo completo e numerado
  -- patch acumulado vira dívida de navegação.
- Diante de frustração do usuário, responder com clareza estrutural (tabela de "onde mexer",
  checklist executável) em vez de mais prosa -- e contextualizar honestamente se os bugs
  repetem a mesma causa raiz.
- Quando o usuário pede reapresentação, entregar os arquivos inteiros integrados, informando o
  que pode ser descartado -- não só o delta.
- Ao entregar artefato que exige passos de UI, detalhar onde clicar, o que criar antes, e em que
  ordem.
- Entregar em artefatos separados quando os consumidores são diferentes (doc de navegação humana
  vs. JSON/YAML que uma máquina consome), explicando o motivo da separação.

**Particularidades de plataforma são lição, não detalhe**
- Registrar em documento persistente as particularidades de plataforma descobertas em produção,
  especialmente as que falham em silêncio.
- Quando uma estratégia falha de forma opaca (ex: colar YAML grande sem diagnóstico de qual item
  falhou), abandoná-la por uma diagnosticável (criação item a item).
- Não assumir disponibilidade de função SQL padrão numa DSL nova (ex: PQL não tem `NULLIF`).
- Em ferramenta que deriva identificador do nome de exibição, confirmar o identificador real
  antes de referenciá-lo em qualquer lugar.
- Nomear identificadores (KPIs, atributos) sem acentos/caracteres especiais, com prefixo
  consistente, e sempre com descrição autoexplicativa (escopo, exclusões, ressalvas de leitura).

---

## 3. Princípios Gerais de Engenharia

1. **Toda coluna do `PARTITION BY` precisa aparecer no ID, na mesma granularidade.** Divergência
   entre partição e ID gera chave duplicada ou funde entidades distintas -- causa raiz mais
   recorrente de bug de identidade neste tipo de projeto.
2. **Chave nunca usa valor derivado de tabela editável.** Se o valor muda, todos os IDs mudam e o
   anti-join da carga incremental para de reconhecer o histórico.
3. **Distinga "sair da base" de "sair da análise".** Remover linha tem efeito estrutural (quebra
   sessionização, encurta ciclo de vida); marcar tem efeito só analítico e é reversível.
4. **Nunca excluir em silêncio -- exponha a incerteza como indicador.** Registro que some sem
   rastro produz número errado com cara de certo.
5. **Cadastro em tabela, não hardcode.** Permite o negócio ajustar sem chamado de SQL e mantém a
   decisão auditável num lugar só.
6. **Declarado + inferido + origem visível.** Permite começar sem cadastro completo e migrar sem
   reescrever regra, mantendo rastreável o que é dado real e o que é heurística.
7. **Cálculo auditável = cada termo da fórmula em coluna visível.** Quem audita precisa refazer o
   número na calculadora olhando só pra linha.
8. **Modelo que nunca dá resultado negativo não é modelo, é carimbo.** Valide nos dois extremos.
9. **Classifique outlier por desvio do padrão da própria entidade, não por regra global.** Regra
   global descarta comportamento legítimo de entidade com agenda diferente.
10. **Checkpoint bloqueante antes de avançar de camada.** Os erros mais caros neste tipo de
    projeto não geram erro nenhum -- falham com status de sucesso.
11. **Conhecimento de domínio do usuário precede diagnóstico técnico.** Informação operacional
    pode eliminar hipóteses inteiras.
12. **Consolide artefatos após poucas iterações de patch.** Patch acumulado é dívida de
    navegação e aumenta risco de aplicar correção fora de ordem.

---

## 4. Guia de Decisões Recorrentes

| Decisão | Opção A | Opção B | Critério | Tendência |
|---|---|---|---|---|
| Granularidade dos objetos | Um objeto único no grão de transação | Dois objetos: execução + transação | Precisa medir tempo de parede e viabilizar o Process Explorer? | B quando o log só tem o grão fino mas a análise exige o grão superior |
| Nº de tipos de evento | Um tipo por atividade (dezenas) | Um tipo com nome da atividade em atributo + relabel | Sustentabilidade de manutenção e estabilidade dos IDs | B -- mudar o de-para muda o rótulo sem invalidar ID |
| Composição do ID | Usar valor do de-para (editável) | Usar valor bruto da origem (imutável) | Imutabilidade da chave | B sempre |
| Linhas fora de escopo | Descartar na limpeza | Manter com flag de escopo analítico | Integridade da sessionização/ciclo de vida | B quando remover quebra sessão |
| Onde filtrar por tipo/plataforma de origem | Na limpeza do log | Na camada analítica (perspectiva/KM) | Evitar dependência circular; preservar histórico p/ outros cockpits | B |
| Regra de descarte (ex: fim de semana) | Descartar tudo (regra global) | Descartar só quando não é padrão recorrente da entidade | Evidência nos dados | B quando há entidades com agenda distinta |
| Regra de rateio de investimento | Ponderado por uso/tempo | Dividido igualmente entre entidades | Simplicidade e auditabilidade | Depende -- B se a soma das partes precisa reconstituir o todo por construção |
| Denominador do rateio (N) | Só entidades ativas | Todas as entidades do período, incl. inativas | Fidelidade à realidade do período | B -- entidade hoje inativa contribuiu no período em que operou |
| Versão de entidade (v2, v3...) | Versão = identidade nova | Versão = atributo da mesma entidade | Compatibilidade com a fonte da verdade já definida | Verificar consistência com outras decisões de identidade antes de escolher |
| Como trazer cálculo derivado ao modelo semântico | Recalcular via query a partir dos objetos existentes | Objeto dedicado no grão necessário | Disponibilidade do denominador/dado auditável | B quando o denominador não existe em nenhum objeto atual |
| Relação do objeto de cálculo derivado | Relacionar com todas as fontes | Relacionar só com o necessário, sem fechar ciclo | Evitar ciclo na perspectiva | B |
| Estratégia de criação de KPIs/config em massa | Colar config completa de uma vez | Criar item a item, autocontido | Diagnosticabilidade do erro | B quando A falha sem indicar o que quebrou |

---

## 5. Erros Comuns e Como Evitar

| Erro | Por que acontece | Como evitar | Como identificar |
|---|---|---|---|
| Partição da window function diverge da composição do ID | Escritas em blocos diferentes, evoluem separado | Calcular a chave uma vez, reutilizar nos dois lugares, mesma granularidade | `GROUP BY` do ID com `HAVING COUNT(*)>1`; comparar `COUNT(*)` com `MAX(sequencial)` antes de inserir |
| Valor mutável na composição do ID | Valor derivado parece mais legível | ID só com valores imutáveis da origem; derivado vira atributo | Perguntar: se editarem a tabela de referência, os IDs mudam? |
| Filtrar por negação em campo com >2 valores | Campo parecia binário e ganhou valor novo depois | Sempre filtrar por igualdade explícita | Contar valores distintos do campo |
| Somar durações que se sobrepõem | Assume-se duração do passo quando é tempo acumulado | Validar que soma não excede o tempo de parede da execução | `SUM(duração) > tempo de parede`? Classificar sobreposições |
| Valor monetário decimal como inteiro | Valor parece pequeno o bastante | Todo valor monetário é ponto flutuante | Valor pequeno vira 0 e cálculo derivado zera sem erro |
| Boolean nulável virando dois estados | `CASE WHEN x=1 THEN TRUE ELSE FALSE` mata o NULL | Preservar o terceiro estado quando for significativo | Comparar % de nulo na origem com % de FALSE no destino |
| `LIKE` genérico casando linha errada | Padrão calibrado no rótulo do documento, não no dado real | Declarar escolha em tabela de escopo com valor exato | Contar quantas linhas cada padrão captura |
| Tabela de referência sem valor pra algum período | Cadastro só tem vigência corrente | Carry-forward bidirecional com flag de origem | Período com valor crítico nulo vira zero sem erro |
| Remover linha que quebra sessionização | Regra de exclusão ignora efeito temporal | Manter e marcar fora de escopo | Comparar nº de sessões antes/depois da exclusão |
| Atalho de relação cria ciclo | Criado por conveniência de consulta | Um caminho por par de objetos | Desenhar o grafo e procurar loop fechado |
| Valor derivado recalculado a cada carga | Cálculo na transformation em vez de semeado | Semear na primeira carga, nunca sobrescrever | Recarregar histórico e ver se período antigo mudou |
| Confundir amostra com base completa | Números de referência calibrados na amostra | Recalcular valores esperados quando a base real carregar | Comparar contagem de linhas amostra vs. produção |

---

## 6. Referência Técnica: Celonis / OCPM / PQL / Vertica

### Convenções e nomenclatura
- Tabelas OCPM: `o_` objeto, `e_` evento, `r_` relação, `custom` = conteúdo do usuário (ex:
  `o_custom_BOTExecucao`, `e_custom_BOTAtividade`, `r_e_custom_BOTAtividade__BOTExecucao`).
- IDs: únicos, curtos, separador `::`, usados pelo motor no particionamento. Concatenação com
  `||` retorna NULL se qualquer termo for NULL -- envolver cada termo em `COALESCE`.
- Tipos de atributo OCPM: `String`, `Long integer`, `Datetime`, `Floating point`, `Boolean`.

### Transformations: objetos e eventos
- Relação objeto-objeto: ao declarar na UI, a Celonis cria uma **coluna** na transformation do
  objeto, populada com o ID recriado do objeto de destino -- torna redundante uma tabela `r_`
  separada pra esse vínculo.
- Cada evento tem **um** objeto raiz (coluna no script de `Attributes`). Vínculos adicionais
  exigem script próprio na subpasta `Relationships`.
- **Falha silenciosa crítica:** vínculo adicional colocado como coluna em `Attributes` (em vez de
  em `Relationships`) não popula nada -- a tabela `r_e_custom_*` carrega com 0 linhas e o job
  reporta `Success`. Sempre conferir contagem de linhas depois da carga, não só o status do job.
- Referência a tabela de objeto dentro de uma transformation: usar o nome direto
  (`"o_custom_botexecucao"`), sem prefixo de datasource -- ler direto da tabela de objeto evita
  duplicar lógica de agregação entre transformations.
- Referência a tabela de data pool: `<%=DATASOURCE:NOME_DO_POOL%>."TABELA"`.

### Perspectiva e Knowledge Model
- Uma perspectiva aceita **um único caminho** de relação por par de objetos -- atalho criado por
  conveniência de PQL pode fechar ciclo (a relação continua existindo no modelo, só não entra na
  perspectiva).
- Após salvar a perspectiva: criar uma **versão** do object-centric data model e fazer **deploy**
  antes de o Knowledge Model conseguir referenciá-la.
- Event Log -- `leadObjectId` define o que é um "caso" na análise de processo. Grão fino demais
  dá evento sem fluxo; grão grosso demais colapsa o histórico num traço só.
- Event Log -- `sortingColumn` é obrigatória quando timestamps empatam, senão a ordem vem de
  detalhe de implementação e o grafo mostra variante que não existe.
- Event Log -- `relabel` permite diferenciar atividades por um atributo de texto do evento, sem
  criar um tipo de evento por atividade. Só use atributo de **texto**; atributo numérico gera um
  agrupamento por valor distinto e pode estourar limite.
- Aba "Event Logs" da Perspectiva serve pra eventos indiretamente conectados ao objeto líder.
  Criação de event log ali está sendo descontinuada em favor do Knowledge Model. Event logs
  gerados pelo sistema (prefixo `el_`) não podem ser marcados como default.
- **ID do KPI usado em `KPI(...)` é um slug gerado do Display Name, não o ID digitado ao criar**
  -- minúsculas, não-alfanumérico vira `_`, acento vira `_`, marcador inicial (`#`, `%`) é
  descartado. Renomear o KPI depois de criado muda o ID e quebra toda referência.

### PQL
- `NULLIF` **não é suportado**. Usar `CASE WHEN x = 0 THEN NULL ELSE x END` como guarda de
  divisão por zero.
- Funções úteis observadas: `PU_COUNT`, `PU_COUNT_DISTINCT`, `VARIANT`, `CALC_THROUGHPUT`,
  `REMAP_TIMESTAMPS`, `DAYS_BETWEEN`, `SECONDS_BETWEEN`, `ROUND_MONTH`, `ROUND_DAY`, `TODAY`.

### YAML (Knowledge Model e View)
- Knowledge Model: blocos `records` (com `attributes`), `kpis`, `filters`, `variables`,
  `eventLogsV2`.
- View: `metadata` (key, name, knowledgeModelKey) + `tabs` (cada aba com `grid.elements` +
  `components`) + `filters`. `dataSources[].attributes[]` levam `pql: KPI("...")`, `columnType`,
  `aggregation`, `referencedEntity`.
- Tipos de componente observados: `kpi-list`, `table`, `columns-line-chart`, `columns-chart`,
  `process-explorer`, `variant-explorer`, `text-box`, `filter-dropdown`, `quick-filters`,
  `date-range`, `pie-chart`, `stacked-columns-chart`, `histogram`, `pivot-table`, `case-explorer`,
  `bar-chart`. `kpi-list` e `table` são os mais robustos; charts dependem do encadeamento
  `visuals -> encodings -> field -> dataSources.attributes.id`.
- **Não dá pra criar a View colando YAML direto** -- é preciso criar a View vazia na UI primeiro.
  `metadata.key` precisa bater com a key gerada; `knowledgeModelKey` precisa bater com a key do KM.
- O lint do editor YAML reclama de propriedades que o backend aceita (`isDataModelFromBG`,
  `type: ATTRIBUTE`) -- falso positivo conhecido. Em compensação, **entradas realmente inválidas
  podem ser descartadas silenciosamente ao salvar** -- prefira criar item a item quando uma
  colagem em massa falhar sem diagnóstico claro.

### Vertica (motor SQL das transformations)
- Funções analíticas **não podem ser aninhadas** (erro 3587) -- pré-calcular em CTE/tabela
  temporária e referenciar como coluna comum.
- `CONDITIONAL_TRUE_EVENT(condição) OVER (PARTITION BY ... ORDER BY ...)` -- incrementa contador
  a cada vez que a condição é verdadeira dentro da partição; padrão usado pra sessionização por
  gap temporal.
- `UPDATE` não aceita função analítica direta -- usar tabela temporária com a função +
  `MERGE INTO`.
- Segmentação: `SEGMENTED BY HASH(chave) ALL NODES` pra tabela grande agregada por uma chave;
  `UNSEGMENTED ALL NODES` pra tabela de referência pequena usada em muitos joins (replica em
  todos os nós -- só pra tabela pequena).

---

## 7. Exemplo de Referência (caso genérico)

**Contexto:** organização com um parque de automações RPA distribuído por várias áreas de
negócio. Existe uma tabela bruta de logs de execução dos robôs e planilhas de metadados/custos,
mas nenhuma visão consolidada de (a) o que cada robô faz passo a passo, nem (b) o retorno
financeiro de cada automação.

**Modelo de objetos e eventos:** cinco objetos -- **Metadados** (1 por robô, hierarquia + ciclo de
vida), **Execução** (1 por rodada, derivada por sessionização), **Transação** (1 por linha do
log), **Custo** (1 por ano, dicionário de constantes) e **RoiAno** (1 por robô x ano).
Cardinalidades: Metadados 1:N Execução, Execução 1:N Transação, Custo 1:N Execução, RoiAno N:1
Metadados. O atalho Metadados 1:N Transação existe no modelo de dados mas fica fora da
perspectiva por fechar ciclo. Três tipos de evento: **Atividade** (1 por linha do log, nome da
atividade como atributo + relabel), e dois marcos sintéticos de **Início** e **Fim** de execução.

**Pipeline de transformations (T00 a T08):** setup de tabelas de cadastro -> limpeza (encoding,
identidade canônica, sessionização por gap temporal, classificação rejeitado/fora-de-escopo,
carga incremental por anti-join) -> unificação de cadastro (full outer join, ciclo de vida
semeado e congelado) -> tabela de custo pivotada por ano com carry-forward bidirecional -> modelo
de ROI com cada termo em coluna -> objetos e relações objeto-objeto -> eventos lendo direto das
tabelas de objeto -> relações evento-objeto adicionais em scripts separados -> objeto de ROI.
Ao longo do caminho: LAG pré-calculado em CTE (erro 3587), `COALESCE` em cada termo de
concatenação, coluna de ordenação para desempate de timestamp, e ajuste do campo de timestamp do
evento para um que realmente progride dentro do caso (evita tempo-entre-atividades zerado).

**Perspectiva:** liga Execução, Transação, Metadados e Custo (depois também RoiAno), com a
relação Metadados-Transação fora por fechar ciclo. Versão do modelo + deploy antes do Knowledge
Model conseguir referenciar.

**Knowledge Model + View:** ~28 KPIs organizados em quatro blocos temáticos (operação, processo,
financeiro, qualidade do dado), event log com objeto líder = Execução, coluna de ordenação e
relabel de Atividade. View com quatro abas (Visão Geral, Processo com Process Explorer +
Variant Explorer, ROI, Qualidade), todos os KPIs referenciados pelo identificador real gerado
pela plataforma (não pelo nome digitado).

**Observação estrutural:** o projeto revelou o mesmo tipo de defeito em camadas sucessivas --
sempre a mesma causa raiz (partição divergindo da composição do ID), e sempre descoberta só no
checkpoint da camada seguinte. Isso reforça o Princípio 10 (checkpoint bloqueante antes de
avançar de camada).

---

## Fonte e Evolução

Extraído de retrospectiva de um projeto real via prompt "Estruturador de Retrospectiva de
Projeto - Skill Extraction.md" (v1, projeto AIDataEnginner). Fonte completa -- incluindo os
detalhes específicos do cliente original (nomes de bot, valores financeiros exatos, perguntas
ainda em aberto daquele projeto) -- preservada em `learning/celonis-ocpm-rpa-skill/source.json`
no projeto AIDataEnginner, não incluída aqui de propósito para manter esta skill genérica e
reaplicável. Esta skill deve evoluir conforme novos projetos de RPA/process mining forem
processados -- novas fases, regras, erros e referências técnicas se somam às existentes, não as
substituem, a menos que uma aula/projeto futuro contradiga algo aqui registrado.
