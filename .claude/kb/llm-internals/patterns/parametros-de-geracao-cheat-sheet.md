# Parâmetros de Geração: Cheat Sheet

> **Purpose**: Valores recomendados e critério de escolha para os parâmetros de geração de um
> LLM (temperatura, Top-P, Max Tokens, penalties, reasoning effort) e para o modo de saída
> (streaming, batch, JSON mode, freeform) -- o "painel de controle" para sair do default e
> ajustar ao caso de uso, incluindo os gotchas de combinação e de portabilidade entre vendors.
> **Fonte**: aulas A7 ("O Painel de Controle") e A8 ("Caos vs Ordem: Sua Cheat Sheet de
> Parâmetros") -- onde as duas divergem, ambas estão registradas (ver tabela abaixo).
> **MCP Validated**: N/A -- aula de curso, não documentação de uma tecnologia externa.

## When to Use

- Ao configurar qualquer chamada de API de LLM que não seja um chat exploratório simples
- Ao decidir entre previsibilidade (extração, SQL, classificação) e criatividade (copy,
  brainstorming, narrativa) para um caso de uso específico
- Ao integrar a saída do LLM com um pipeline downstream (ETL, agentes encadeados, sistemas)

## Implementation

### Temperatura e Top-P por caso de uso

⚠️ **As aulas A7 e A8 dão recomendações diferentes para os mesmos casos de uso** (mesmo
instrutor, aulas consecutivas). Ambas estão registradas abaixo -- a própria A8 dá a regra para
resolver isso: **testar e calibrar por modelo**, porque não há valor universal.

| Caso de uso | Temperatura (A7) | Temperatura (A8) | Top-P (A7) | Top-P (A8) |
|---|---|---|---|---|
| Extração de SQL / código | 0,5 | 0 a 0,7 | 0,9 | 1 |
| Classificação / rotulagem | 0,0 -- 0,5 | "um pouco acima de 0,7" | 0,9 | 1 |
| Uso geral / chat | 0,7 (padrão OpenAI) | 0,7 ("sweet spot") | 0,9 | -- |
| Copy criativa / brainstorming | 1,3 -- 1,4 | 0,7 a 1 | 0,9 -- 1,0 | 0,9 |
| Output estruturado (pipeline) | -- | 0 (+ JSON Mode) | -- | -- |

Onde elas **concordam**: 0,7 é o sweet spot default; tarefas de precisão (SQL/código/output
estruturado) pedem temperatura baixa; tarefas criativas pedem temperatura mais alta e Top-P um
pouco menor que 1.

Onde **divergem**: a A8 recomenda temperatura *mais alta* para classificação (acima de 0,7, para
permitir "um reasoning mínimo em cima dos tokens") e *mais baixa* para copy criativa (0,7-1 em
vez de 1,3-1,4). Para decidir: começar pelo valor mais conservador, medir, e subir só se a saída
estiver robótica demais (criativo) ou rasa demais (classificação).

**Sobre Top-K**: use apenas quando precisar de um número fixo e previsível de candidatos (ex:
sempre 3 opções) -- Top-P é superior na maioria dos casos porque se adapta à forma da curva de
probabilidade (ver
[Não-Determinismo e Amostragem](../concepts/nao-determinismo-e-amostragem.md)).

**Nota técnica sobre "Top-P = 1"**: a aula A8 chama Top-P = 1 de "determinístico". Tecnicamente,
Top-P = 1 significa **nenhum truncamento** -- todos os tokens continuam elegíveis. A
previsibilidade nesses casos de uso vem da **temperatura baixa**, não do Top-P = 1; o que o
Top-P = 1 faz é não interferir na curva. Na prática a recomendação funciona (temp baixa + Top-P
sem truncamento = saída estável), mas vale entender o mecanismo real.

### Max Tokens -- Sempre Configurar

Teto de tokens de saída. **Obrigatório em qualquer solução customizada**: sem ele, dependendo da
temperatura/Top-P, a resposta pode sair muito mais longa (e cara) do que o esperado.

### Frequency Penalty vs Presence Penalty

| Parâmetro | O que faz | Mnemônico |
|---|---|---|
| Frequency Penalty | Penaliza tokens proporcionalmente a quantas vezes já apareceram | "Pare de repetir a mesma palavra" |
| Presence Penalty | Penaliza um token só por ter aparecido uma vez | "Mude de assunto" |

Exemplo: Frequency Penalty 0,8 transforma "dados, dados, dados" em "dados, registros e
informações". Presence Penalty força que 5 ideias de produto pedidas num só prompt não repitam
o mesmo tópico.

### Modo de Saída

| Modo | Quando usar |
|---|---|
| **Streaming** | Chat em tempo real -- tokens chegam conforme são gerados, UX responsiva |
| **Batch** (`stream=false`) | ETL, scoring, pipelines assíncronos -- espera a resposta completa |
| **JSON Mode** | Pipelines de dados e agentes encadeados -- saída sempre parseável, mais rápida e mais barata (menos tokens "soltos") |
| **Freeform** | Chat normal, sem necessidade de parsear a saída |

> "Sempre recomendo JSON mode para pipelines de dados -- é mais rápido, mais eficiente e mais
> barato porque você está fazendo um constraining das informações."

### Reasoning Effort -- e um Gotcha Real

`reasoning_effort` controla quanto o modelo "pensa" antes de responder. Em `high`, o tempo de
thinking cresce muito -- vale para tarefas que exigem decomposição em etapas, não para tarefas
simples (onde só adiciona latência e custo).

⚠️ **Gotcha observado na aula A8**: com `reasoning_effort: high` **combinado com JSON Mode**, o
modelo gastou muito mais tempo no reasoning e **não conseguiu entregar a saída no formato JSON**
-- o instrutor teve que desligar o JSON Mode para obter o resultado. Testar essa combinação
antes de levar para produção; se precisar das duas coisas, considerar separar em duas chamadas
(uma para raciocinar, outra para formatar).

### ⚠️ Configurações NÃO são portáveis entre vendors

> "As mesmas configurações não vão querer dizer mesmos resultados. Isso é uma coisa que você vai
> fazer de LLM por LLM."

O mesmo valor de temperatura produz comportamentos diferentes em modelos de fornecedores
diferentes -- a aula A8 estima que **Claude (Anthropic) é ~30% mais conservador que o ChatGPT
(OpenAI) na mesma temperatura**. Consequência prática: nunca copiar a tabela de configurações de
um modelo para outro sem recalibrar. Usar um playground (console do GROK, playground da OpenAI)
para testar empiricamente antes de fixar os valores em produção.

## Por que Importa

Esses parâmetros são o "painel de controle" entre usar o default de um provedor (que otimiza
para chat geral) e configurar a geração para o seu caso de uso real. Ignorá-los custa dinheiro
(Max Tokens), previsibilidade (Temperatura/Top-P) ou integração quebrada (modo de saída errado).

## Common Mistakes

### Wrong

Usar a configuração default do provedor para tudo (extração estruturada E copy criativa com a
mesma temperatura); não configurar Max Tokens; integrar um pipeline de dados com saída
`freeform` em vez de JSON mode; **copiar a tabela de configurações de um vendor para outro sem
recalibrar**; ligar `reasoning_effort: high` junto com JSON Mode sem testar.

### Correct

Escolher temperatura/Top-P pelo caso de uso (baixa para extração, mais alta para criatividade);
sempre configurar Max Tokens; usar JSON mode para qualquer saída que alimenta um sistema
downstream; **testar e calibrar os valores modelo por modelo num playground** antes de fixar em
produção.

## See Also

- [Não-Determinismo e Amostragem](../concepts/nao-determinismo-e-amostragem.md) -- a mecânica
  por trás destes parâmetros (os 3 fatores de não-determinismo, a curva de probabilidade)
- [Engrenagem Invisível: os 8 Estágios](../concepts/engrenagem-invisivel-8-estagios.md) --
  Geração/Configuração de Saída é o estágio 6
- [Gestão de Contexto: as 5 Regras Práticas](gestao-de-contexto-5-regras.md) -- Token Budget e
  Streaming, do lado do estágio 5 (Context Window)
- KB `prompt-engineering`: [System Prompts](../../prompt-engineering/concepts/system-prompts.md)
  -- a estrutura system/user/role que acompanha estes parâmetros em qualquer chamada de API
- KB `prompt-engineering`: [Output Formatting](../../prompt-engineering/concepts/output-formatting.md)
  -- como reforçar o JSON Mode com schema + validação Pydantic
