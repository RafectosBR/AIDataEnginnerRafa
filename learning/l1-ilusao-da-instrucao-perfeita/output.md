# l1-ilusao-da-instrucao-perfeita — Output

> Registro de proveniência para `learning/l1-ilusao-da-instrucao-perfeita/`. Ver fluxo completo
> em [`../../LEARNING_CHARTER.md`](../../LEARNING_CHARTER.md).

## 🆕 Marco: primeira aula de um módulo novo

- **Arquivo fonte:** `D:\Formacao AI DataEnginner\LAYER 1 FOUNDATIONS\De Prompt Enginnering a Context Enginnering\A0  A Ilusão da Instrução Perfeita.json`
- **Título inferido:** "A Ilusão da Instrução Perfeita: Da Engenharia de Prompt à Engenharia de
  Contexto em 2026"
- **Layer:** Layer 1 (Foundations) -- **novo módulo**: "De Prompt Engineering a Context
  Engineering" (pasta própria, distinta de "Fundamentos de GenAI"). Aula A0 (abertura).
- **`dominio_principal` (do JSON):** "Engenharia de Contexto / LLMs / Arquitetura de Sistemas
  com IA"
- **Nível:** intermediário
- **Sexto JSON com `classificacao_rag`** (mesmo critério das aulas anteriores do curso) -- não
  usado na extração de KB.

## Por que isso é um marco

A aula A11 do módulo anterior (GNI Fundamentals) já havia revelado o roteiro pós-fundamentos:
Módulo 2 = Context Engineering, Módulo 4 = RAG, Módulo 6 = Agentes, Módulo 9 = Specs, Módulo 11
= Evals. Esta aula é literalmente esse Módulo 2 começando. Além disso, o domínio `mindset`
(Layer 0) já tinha um concept -- `context-engineering.md` (aula A5 do manifesto) -- que previa
explicitamente: *"quando o Layer 1 cobrir o tema, provavelmente nasce um domínio próprio"*.

## Classificação (conforme `LEARNING_CHARTER.md`)

**Domínio de KB NOVO** -- `.claude/kb/context-engineering/` -- seguindo a mesma lógica usada
para criar `llm-internals/` a partir da A0 de "Fundamentos de GenAI".

**Por que domínio novo, não extensão de `llm-internals/`**: `llm-internals/` documenta a
**mecânica interna** do LLM (tokens, atenção, geração) -- este módulo documenta **como montar o
sistema em volta** do LLM (instruções, retrieval, memória, ferramentas, schema). É a mesma
distinção de camada que já separa `llm-internals/` de `genai/` (arquitetura de aplicação),
registrada no `index.md` de ambos.

**Cross-referência feita antes de escrever** (protocolo do charter) -- verifiquei 2 overlaps
antes de criar qualquer arquivo:
1. **Lost in the Middle** já estava em `llm-internals/concepts/janela-de-contexto-e-rag-tokens.md`
   (aula A6 do módulo anterior) -- não duplicado; só cross-referenciado.
2. **"Context Rotten"** (mesmo arquivo, aula A2) é o MESMO fenômeno que "Context Rot" desta
   aula -- descoberta feita durante a escrita, documentada nos dois sentidos (ver abaixo).

## O que foi Gerado

**Domínio novo completo:**
```
.claude/kb/context-engineering/
  index.md                                          # navegação, key concepts, relação com
                                                      # outros domínios, gaps
  quick-reference.md                                 # 5 componentes, Context Rot vs Lost in
                                                      # the Middle, decision matrix, pitfalls
  concepts/
    ilusao-da-instrucao-perfeita.md                  # confidence 0.90 -- a crença de 2023,
                                                      # por que funcionava, 2023->2026
    cinco-componentes-da-engenharia-de-contexto.md   # confidence 0.90 -- o framework "bubble
                                                      # wrap", com tabela de cross-reference
                                                      # pra não duplicar mecanismo de nenhum
                                                      # componente
    context-rot.md                                   # confidence 0.90 -- degradação ~39%,
                                                      # distinção explícita de Lost in the
                                                      # Middle, descoberta "Rot" = "Rotten"
  patterns/
    estrutura-modulo-prompt-a-context.md             # roteiro de gaps da própria A0
```

**Manifesto** (`.claude/kb/_index.yaml`) -- novo domínio `context-engineering` registrado
(`scope: portable`, `status: in_progress`, `mcp_validated: null` -- mesmo critério de `mindset`
e `llm-internals`), `last_domain_added` atualizado, changelog detalhado, campo `related_kb`
apontando para `mindset/concepts/context-engineering.md`.

**Estendido** (cross-reference bidirecional, sem duplicar):
`llm-internals/concepts/janela-de-contexto-e-rag-tokens.md` ganhou um ponteiro para
`context-rot.md` na seção "Context Rotten", documentando que são o mesmo fenômeno.
`mindset/concepts/context-engineering.md` reescrito -- de "gap explícito, aguardando Layer 1"
para "o Layer 1 chegou, aqui estão os pointers" -- mapeando os "3 eixos" da A5 para os 5
componentes mais granulares deste domínio.

**Mapa mental** -- novo submapa `mapa-mental/data/context-engineering.json` (26 nós: 3 ramos de
conteúdo + 1 ramo de gaps com 6 perguntas em aberto). Registrado em `manifest.json`.
`mapa-mental/data/principal.json`: o nó "Layer 1" (id 3) deixou de ter `linkTo` direto (já que
agora tem 2 módulos) e ganhou 2 filhos novos (id 6 e 7), um por módulo, cada um com seu próprio
`linkTo`. Validado por estrutura: 26 nós no submapa novo, 1 raiz, 0 duplicados, 0 órfãos; 7 nós
no `principal.json`, mesma validação -- sem screenshots, conforme protocolo de token economy.

## Suposições / [REVISAR]

- **Nome do domínio** `context-engineering` -- escolhido para bater exatamente com o nome do
  módulo do curso e com o nome já usado (como previsão) em `mindset/concepts/context-engineering.md`.
  Nenhuma ambiguidade a resolver aqui.
- **Restruturação do `principal.json`**: decisão de transformar o nó "Layer 1" de um link direto
  para um nó-categoria com 2 filhos foi necessária porque o mapa mental só suporta `linkTo`
  em nível de nó inteiro, não por sub-seção (gap de ferramenta já registrado na memória
  `mapa-mental-testing-protocol`). Se uma Layer ganhar um 3º módulo, repetir o mesmo padrão
  (nó-categoria + filhos com linkTo).
- Nenhum arquivo do ShopAgent foi tocado.
