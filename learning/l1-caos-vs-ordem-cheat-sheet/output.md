# l1-caos-vs-ordem-cheat-sheet — Output

> Registro de proveniência para `learning/l1-caos-vs-ordem-cheat-sheet/`. Ver fluxo completo em
> [`../../LEARNING_CHARTER.md`](../../LEARNING_CHARTER.md).

## Aula processada

- **Arquivo fonte:** `D:\Formacao AI DataEnginner\LAYER 1 FOUNDATIONS\Fundamentos de GenAI\A8  Caos vs Ordem Sua Cheat Sheet de Parâmetros.json`
- **Título inferido:** "Caos vs Ordem: Sua Cheat Sheet de Parâmetros de LLMs — Temperatura,
  Top-P, Reasoning, JSON Mode e Output Estruturado"
- **Layer:** Layer 1 (Foundations) -- módulo "Fundamentos de GenAI", aula A8. É a aula **L8** do
  roteiro ("cheat sheets e configurações") propriamente dita.
- **`dominio_principal` (do JSON):** "Engenharia de Prompt e Configuração de LLMs"
- **Nível:** intermediário
- **Formato:** aula prática -- demo ao vivo no console/playground do GROK.
- **Slides:** não fornecidos/verificados. Segundo JSON com `classificacao_rag` (ver nota na
  proveniência da A7).

## Classificação (conforme `LEARNING_CHARTER.md`)

**Extensão de pattern existente -- nenhum arquivo novo criado.** A nota de proveniência da A7 já
havia previsto exatamente este caso: *"se a aula A8 trouxer um cheat sheet ainda mais detalhado,
o pattern `parametros-de-geracao-cheat-sheet.md` deve ser ESTENDIDO, não duplicado"*. Foi o que
aconteceu.

**Não duplicado**: `system prompt` / `user prompt` / `role` (estrutura básica de API) já vivem
em KB `prompt-engineering` (`concepts/system-prompts.md`) -- apenas cross-referenciados.

## ⚠️ Conflito entre as aulas A7 e A8 (registrado, não resolvido por mim)

A A7 e a A8, do **mesmo instrutor** e consecutivas, recomendam valores **diferentes** de
temperatura/Top-P para os mesmos casos de uso:

| Caso de uso | A7 | A8 |
|---|---|---|
| Extração de SQL / código | temp 0,5 / Top-P 0,9 | temp 0 -- 0,7 / Top-P 1 |
| Classificação / rotulagem | temp 0,0 -- 0,5 / Top-P 0,9 | temp **acima de 0,7** / Top-P 1 |
| Copy criativa | temp **1,3 -- 1,4** / Top-P 0,9-1,0 | temp **0,7 -- 1** / Top-P 0,9 |

Note que para classificação a A8 recomenda temperatura MAIS ALTA que a A7, e para copy criativa
recomenda MAIS BAIXA -- as duas divergências vão em direções opostas, então não é só "a A8
refinou a A7".

**Decisão**: registrei as duas colunas lado a lado em
`patterns/parametros-de-geracao-cheat-sheet.md`, explicitando onde concordam (0,7 como sweet
spot; precisão → temp baixa; criativo → temp mais alta + Top-P < 1) e onde divergem, e usei a
**regra da própria A8 como critério de desempate**: "as mesmas configurações não vão querer
dizer mesmos resultados, é um trabalho de LLM por LLM" -- ou seja, calibrar empiricamente. Não
escolhi uma das duas como verdade.

## O que foi Gerado

**Estendido** (nenhum arquivo novo):
```
.claude/kb/llm-internals/patterns/parametros-de-geracao-cheat-sheet.md   # 86 -> 135 linhas
  # + tabela A7-vs-A8 lado a lado com análise de concordância/divergência
  # + parâmetro reasoning_effort (não existia na A7)
  # + GOTCHA: reasoning high + JSON Mode -> modelo não entrega o JSON
  # + seção "Configurações NÃO são portáveis entre vendors" (Claude ~30% mais conservador)
  # + nota técnica corrigindo "Top-P = 1 é determinístico"
  # + cross-refs para prompt-engineering (system-prompts, output-formatting)

.claude/kb/llm-internals/quick-reference-parametros.md   # tabela A7-vs-A8 + "Gotchas de
  # Configuração"; compactado de 102 -> 97 linhas pra respeitar o limite de 100
```

**Também atualizados**: `index.md` (status A2-A8, 2 key concepts novos), `_index.yaml` (source
com nota do conflito, changelog, `last_updated`, status), `mapa-mental/data/llm-internals.json`
(6 nós novos no ramo da geração, 3 deles em laranja `#f59e0b` sinalizando os gotchas e o
conflito A7-vs-A8; 101 nós, validado: 1 raiz, sem duplicados, sem órfãos).

## Suposições / [REVISAR]

- **Correção técnica aplicada**: a aula afirma que "Top-P = 1 é determinístico". Isso é
  impreciso -- Top-P = 1 significa **nenhum truncamento** (todos os tokens permanecem
  elegíveis); a previsibilidade nesses casos vem da **temperatura baixa**, não do Top-P. Preservei
  a recomendação prática da aula (que funciona na prática: temp baixa + Top-P sem truncamento =
  saída estável) mas corrigi o mecanismo no KB, com nota explícita, em vez de propagar a
  imprecisão como fato técnico.
- **Dado "Claude 30% mais conservador que ChatGPT"**: é uma estimativa do instrutor, sem fonte
  ou metodologia citada. Registrado como afirmação da aula ("a aula A8 estima"), não como fato
  medido.
- **Valor exato para classificação não especificado**: a aula diz "um pouquinho maior" / "acima
  de 0,7" sem cravar um número -- registrado como o intervalo vago que é, sem inventar precisão.
- Ruído de transcrição interpretado pelo contexto: "depotente" (provavelmente "potente"),
  "GIF" (provavelmente "GPT" ou uma ferramenta de workflow), "senão brasileiro" (= "sênior
  brasileiro"). Não usei nenhum desses como termo técnico no KB.
- Nenhum arquivo do ShopAgent foi tocado.
