#AIDataEnginner
### Prompt para extrair metodologia + conhecimento técnico + lições aprendidas de uma
### conversa técnica com uma LLM, antes do fim do contexto, visando construir depois:
### Skill portátil + domínio de KB + enriquecimento de agente.

> **Agnóstico a tema.** A própria LLM detecta o domínio, as ferramentas e o tipo de trabalho a
> partir da conversa — você não precisa configurar nada antes de colar.
>
> **Uso:** cole este prompt na conversa que está perto do limite de contexto (a que já tem todo o
> problema discutido). A saída é um JSON que você guarda e traz de volta pra sessão principal do
> AIDataEnginner. Lá eu sigo a lógica de classificação do `LEARNING_CHARTER.md`:
> `candidatos_a_skill_portatil` → `.claude/skills/<nome>/SKILL.md`;
> `candidatos_a_kb_dominio` → `.claude/kb/<nome>/`;
> `candidatos_a_enriquecimento_de_agente` → regras no system prompt de `.claude/agents/<...>.md`;
> `licoes_aprendidas_feedback_usuario` → regras explícitas dentro do `SKILL.md` **e** memórias
> tipo `feedback`; `exemplo_completo_worked_example` → caso de validação.
>
> **Escopo:** feito para sessões de trabalho técnico com uma LLM (troubleshooting, design,
> implementação, debugging, migração). Não é para atas de reunião entre pessoas — para isso use o
> agente `meeting-analyst` / skill `core:meeting`.

```
Revise TODA esta conversa, do início ao fim, e gere um único JSON estruturado que capture o
trabalho técnico discutido aqui, para que ele possa depois virar (1) uma Skill portátil
(metodologia reaplicável em qualquer projeto do mesmo tipo, não amarrada a uma ferramenta
específica), (2) um domínio de KB (conhecimento técnico específico de uma ferramenta/tecnologia) e
(3) regras de enriquecimento para um agente do mesmo domínio.

PRIMEIRO PASSO — detecção automática. Antes de preencher o resto, infira a partir da própria
conversa: qual o domínio principal, quais ferramentas/tecnologias/versões apareceram, que tipo de
trabalho foi este (troubleshooting pontual, design de arquitetura, implementação de feature,
debugging, migração, etc.) e o nível. Se a conversa NÃO for uma sessão de trabalho técnico,
diga isso e pare.

NÃO invente nada que não foi discutido nesta conversa -- se algo ficou implícito ou não foi
decidido, marque como [REVISAR] em vez de assumir. Se uma seção não tiver conteúdo real para esta
conversa, devolva-a como lista vazia -- não preencha com texto genérico só para não deixar vazio.

ANONIMIZAÇÃO -- em QUALQUER seção: troque nome de cliente/empresa, credenciais, connection
strings, endpoints privados, tokens e dados pessoais por uma descrição genérica (ex: "banco de
dados de produção do cliente", "API interna de faturamento"). Isto vale inclusive dentro de
trechos de código, logs e mensagens de erro.

IMPORTANTE -- isto não é um resumo do resultado final. Percorra a conversa **virada por virada**,
do primeiro ao último turno, procurando especificamente por todo momento em que eu (o usuário)
corrigi, redirecionei, pedi pra refazer, ou confirmei explicitamente que uma abordagem sua estava
certa. Essas lições de colaboração são tão importantes quanto o resultado técnico -- muitas vezes
mais, porque são elas que evitam repetir erro em projetos futuros. Preste atenção tanto em
correções (fáceis de notar, tipo "não, faça assim") quanto em confirmações (mais discretas, tipo
aceitar uma escolha não-óbvia sem questionar, ou dizer "isso, exatamente assim"). Preencha a
seção "licoes_aprendidas_feedback_usuario" abaixo com TODAS essas ocorrências que encontrar, não
só as mais óbvias -- é melhor ter entradas redundantes do que deixar passar uma lição real.

Preencha exatamente este schema:

{
  "deteccao_automatica": {
    "tipo_de_fonte": "sessão de trabalho técnico com LLM",
    "dominio_principal": "inferido da conversa (ex: 'process mining', 'pipelines de dados', 'infra Kubernetes')",
    "subdominio": "",
    "ferramentas_e_tecnologias": ["com versão quando mencionada"],
    "tipo_de_trabalho": "troubleshooting pontual | design de arquitetura | implementação de feature | debugging | migração | outro",
    "nivel": "introdutório | intermediário | avançado",
    "confianca_da_deteccao": "alta | média | baixa -- se baixa, explique o que ficou ambíguo"
  },

  "proveniencia": {
    "data_aproximada": "se identificável na conversa",
    "llm_utilizada": "se identificável",
    "problema_em_uma_frase": "",
    "titulo_sugerido_para_a_thread": "pra você reencontrar isto depois",
    "palavras_chave": [],
    "status_final": "resolvido | resolvido parcialmente | sem solução | abandonado"
  },

  "metadados": {
    "titulo": "",
    "objetivo": "",
    "resultado_entregue": "o que concretamente saiu daqui -- código, decisão, diagnóstico, config, comando"
  },

  "classificacao": {
    "candidatos_a_skill_portatil": [
      "cada parte do processo reaplicável em QUALQUER projeto do mesmo tipo, independente da
       ferramenta -- ex: 'análise de amostra para cardinalidade e dedup antes de modelar'"
    ],
    "candidatos_a_kb_dominio": [
      "cada parte que é conhecimento técnico ESPECÍFICO de uma ferramenta/tecnologia -- nomeie a
       ferramenta em cada item -- ex: 'Celonis: sintaxe de transformation para relação Object x
       Object', 'DuckDB: comportamento de read_parquet com glob'"
    ],
    "candidatos_a_enriquecimento_de_agente": [
      "regras de comportamento, persona, princípios de operação e gotchas que deveriam entrar no
       system prompt de um agente desse domínio -- normalmente derivados de
       licoes_aprendidas_feedback_usuario + principios_e_regras_gerais, formulados como instrução
       direta ('sempre X antes de Y', 'nunca proponha Z sem antes checar W')"
    ]
  },

  "metodologia_fluxo_processo": [
    {
      "ordem": 1,
      "fase": "nome da fase (ex: Análise de amostra de dados)",
      "objetivo": "",
      "acoes": ["passo a passo do que foi feito nesta fase"],
      "decisoes_e_criterios": "como se decidiu o que incluir/excluir, qual abordagem, etc.",
      "heuristicas_reaplicaveis": "regra prática que valeria pra outro projeto, não só este",
      "ferramentas_tecnicas_usadas": "",
      "erros_comuns_ou_armadilhas_nesta_fase": "",
      "pre_requisitos": "o que precisa estar pronto antes de começar esta fase",
      "resultado_esperado": ""
    }
  ],

  "conhecimento_tecnico_especifico": [
    {
      "ferramenta_ou_tecnologia": "",
      "conceito": "",
      "definicao": "",
      "sintaxe_ou_padrao_usado": "trecho real de código/config/query/YAML, se houver",
      "quando_usar": "",
      "gotchas_ou_limitacoes": "",
      "versao_se_relevante": ""
    }
  ],

  "licoes_aprendidas_feedback_usuario": [
    {
      "licao": "o que foi corrigido ou confirmado, em uma frase",
      "tipo": "correcao | confirmacao",
      "gatilho": "o que a IA tinha feito, proposto ou sugerido que gerou a correção/confirmação",
      "instrucao_para_projetos_futuros": "como isso deve mudar (ou reforçar) o comportamento
                                           padrão em projetos parecidos daqui pra frente",
      "porque": "a razão dada pelo usuário, se houver -- incidente anterior, preferência,
                 restrição técnica/de negócio, política do cliente etc.",
      "momento_da_conversa": "referência aproximada de quando isso aconteceu (ex: 'durante a
                               modelagem', 'ao revisar o primeiro trecho de código')"
    }
  ],

  "decisoes_e_tradeoffs": [
    {
      "decisao": "",
      "opcao_a": "",
      "opcao_b": "",
      "criterio_de_escolha": "",
      "o_que_foi_escolhido_e_por_que": ""
    }
  ],

  "erros_comuns_e_armadilhas_gerais": [
    {
      "erro": "",
      "por_que_acontece": "",
      "como_evitar": "",
      "como_identificar": "",
      "sintoma_ou_mensagem_de_erro": "texto literal do erro, se houve -- ajuda a reencontrar depois"
    }
  ],

  "principios_e_regras_gerais": [
    {
      "principio": "regra que valeria como princípio de engenharia, além deste projeto",
      "justificativa": "",
      "exemplos_de_aplicacao": []
    }
  ],

  "exemplo_completo_worked_example": {
    "contexto": "cenário técnico/de negócio deste caso (anonimize cliente e dados sensíveis --
                  troque por descrição genérica do setor)",
    "ponto_de_partida": "estado inicial: erro, requisito, dados de entrada, código quebrado",
    "artefatos_produzidos": "código, configs, queries, schemas, diagramas gerados -- com trecho
                              real quando possível",
    "passo_a_passo_da_solucao": "sequência do que foi feito até chegar no resultado",
    "resultado_final": "estado final verificado (como se soube que funcionou)",
    "observacao": ""
  },

  "perguntas_que_ficam_abertas": [
    "o que ficou sem resposta definitiva nesta conversa -- não inventar solução"
  ],

  "resumo_denso": "um parágrafo único cobrindo o trabalho inteiro, do problema/objetivo ao
                    resultado final entregue",

  "avaliacao_de_qualidade": {
    "_instrucao": "Avalie a CONVERSA como fonte de aprendizado -- não a qualidade da sua escrita.
                    Seja duro. Um score baixo é uma saída válida e útil: significa 'não use isto pra
                    mexer em agente ainda'. Não infle para agradar.",
    "dimensoes": {
      "riqueza_de_feedback": {
        "nota_0_5": 0,
        "evidencia": "quantos momentos REAIS de correção/confirmação do usuário foram encontrados,
                       cada um rastreável a um turno específico. 0 = nenhum; 5 = vários, explícitos,
                       com o 'porquê' declarado pelo usuário"
      },
      "profundidade_tecnica": {
        "nota_0_5": 0,
        "evidencia": "os trechos de código/config/query são reproduzíveis por outra pessoa sem a
                       conversa? 0 = só menção vaga; 5 = trechos completos com contexto de uso"
      },
      "reaplicabilidade": {
        "nota_0_5": 0,
        "evidencia": "as heurísticas e princípios valem fora deste caso específico? 0 = tudo
                       amarrado a este projeto; 5 = regras claras que valem pra outros projetos"
      },
      "completude_do_worked_example": {
        "nota_0_5": 0,
        "evidencia": "dá pra reconstruir o caso do ponto de partida ao resultado só com o que está
                       no JSON? 0 = buracos grandes; 5 = reconstruível ponta a ponta"
      },
      "fidelidade": {
        "nota_0_5": 0,
        "evidencia": "quanto precisou ser marcado [REVISAR] ou jogado em perguntas_abertas.
                       5 = quase nada incerto; 0 = mais suposição do que fato"
      }
    },
    "score_confianca_global_0_100": 0,
    "calculo": "média das 5 notas normalizada para 0-100, ajustada pra baixo se riqueza_de_feedback
                 for <= 1 (sem feedback do usuário, o material não serve pra comportamento de agente)",
    "recomendacao": "criar_ou_atualizar_agente | usar_somente_para_kb_tecnico | arquivar_contexto_insuficiente | revisar_manualmente_antes",
    "justificativa_da_recomendacao": "",
    "o_que_elevaria_o_score": "o que faltou nesta conversa que, se estivesse aqui, tornaria o
                                 material forte o suficiente pra mexer num agente"
  }
}

Regras de preenchimento:
- Fidelidade total ao que foi conversado -- nada de completar lacunas com suposição.
- Separe SEMPRE metodologia (agnóstica de ferramenta) de conhecimento técnico específico de
  ferramenta -- é essa separação que decide se um item vira Skill ou domínio de KB depois.
- Preserve o caso concreto por completo em "exemplo_completo_worked_example" -- ele serve pra
  validar a Skill reconstruindo este caso depois.
- Se algo aparecer mencionado mas sem detalhe suficiente pra reproduzir, liste em
  "perguntas_que_ficam_abertas" em vez de inventar o detalhe.
- "licoes_aprendidas_feedback_usuario" NÃO é opcional nem cosmético -- é a seção mais importante
  pra transformar isto numa Skill/agente que realmente evita os mesmos erros de novo. Releia a
  conversa quantas vezes for preciso procurando por: pedidos de correção/refação, mudanças de
  direção, instruções tipo "não faça X", "sempre faça Y antes de Z", "prefiro que...", e também
  aprovações silenciosas de escolhas não-óbvias (quando o usuário seguiu em frente sem questionar
  uma decisão que poderia ter sido diferente). Se a conversa for longa, é aceitável (e esperado)
  que esta lista tenha muitos itens.
- Se esta conversa foi curta (ex: um troubleshooting pontual), várias seções vão ficar vazias --
  tudo bem. Devolva-as vazias em vez de inflar.
- "avaliacao_de_qualidade" é um filtro honesto, não um selo. Se a conversa não teve feedback real
  do usuário, diga isso e recomende "usar_somente_para_kb_tecnico" ou "arquivar" -- não force um
  score alto. Score baixo bem justificado vale mais que score alto otimista.
```

### O que fazer com o resultado

1. Salve o JSON gerado (peça pra IA te dar como arquivo/bloco de código, ou copie a resposta).
2. Leve esse JSON pra sessão principal do AIDataEnginner e diga algo como "aqui está a
   retrospectiva desta conversa sobre `<tema>`, quero transformar em Skill + KB + regras de agente".
3. Lá, sigo a mesma lógica do `LEARNING_CHARTER.md`:
   - `candidatos_a_skill_portatil` → `.claude/skills/<nome>/SKILL.md`
   - `candidatos_a_kb_dominio` → domínio novo em `.claude/kb/<nome>/`
   - `candidatos_a_enriquecimento_de_agente` → regras no system prompt de `.claude/agents/<...>.md`
     (agente existente do domínio, ou um novo)
   - `exemplo_completo_worked_example` → caso de validação
   - cada item de `licoes_aprendidas_feedback_usuario` → uma regra explícita dentro do próprio
     `SKILL.md`/agente (não só uma nota solta) **e** candidato a memória tipo `feedback`
4. Registre a proveniência: o bloco `proveniencia` do JSON diz de qual conversa isto nasceu,
   pra rastreabilidade (mesma ideia do `learning/` para aulas).

### Portão de qualidade (bloco `avaliacao_de_qualidade`)

Use o `score_confianca_global_0_100` + a `recomendacao` pra decidir o que fazer com o insumo:

| Recomendação / score | O que fazer |
|---|---|
| `criar_ou_atualizar_agente` — score ≥ 70 **e** `riqueza_de_feedback` ≥ 3 | material forte: pode virar regra em `.claude/agents/` + Skill |
| `usar_somente_para_kb_tecnico` — score 40–69, ou feedback fraco | vira só `.claude/kb/` (conceito/padrão técnico), **não** mexe em agente |
| `revisar_manualmente_antes` | você lê a conversa original antes de eu aplicar qualquer coisa |
| `arquivar_contexto_insuficiente` — score < 40 | guarda o JSON em `learning/` pela proveniência e segue a vida; não gera artefato |

Regra de ouro: **conhecimento técnico** (gotcha de PQL, sintaxe de transformation) entra em KB
mesmo com score médio — é fato verificável. **Comportamento de agente** ("sempre faça X antes de
Y") só entra com feedback real do usuário na origem, porque é isso que distingue uma regra vivida
de uma opinião inventada.
