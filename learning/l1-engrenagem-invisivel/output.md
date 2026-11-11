# l1-engrenagem-invisivel — Output

> Registro de proveniência para `learning/l1-engrenagem-invisivel/`. Ver fluxo completo em
> [`../../LEARNING_CHARTER.md`](../../LEARNING_CHARTER.md).

## 🆕 Marco: primeira aula do Layer 1

- **Arquivo fonte:** `D:\Formacao AI DataEnginner\LAYER 1 FOUNDATIONS\Fundamentos de GenAI\A0  A Engrenagem Invisível.json`
- **Título inferido:** "GNI Fundamentals: A Engrenagem Invisível dos LLMs — Da Tokenização a
  Agentes Autônomos"
- **Layer:** Layer 1 (Foundations) — **primeira aula processada de todo o Layer 1**. Módulo
  "Fundamentos de GenAI" (GNI Fundamentals), aula A0 (overview).
- **`dominio_principal` (do JSON):** "Engenharia de Sistemas Agênticos e LLMs (AI Native
  Engineering)"
- **Nível:** iniciante a intermediário
- **Slides:** não verificados (arquivo `.json` lido diretamente; pasta não explorada para `.png`).

## Classificação (conforme `LEARNING_CHARTER.md`)

**Domínio de KB NOVO** — `.claude/kb/llm-internals/` — em vez de estender `mindset` (Layer 0)
ou `genai` (padrões de arquitetura já existente, ShopAgent dias 3-4).

**Por que domínio novo, não extensão:**
- `mindset/` documenta identidade e processo mental (o "como pensar"); esta aula é mecânica
  técnica interna do LLM (o "o que acontece por dentro"). Categoricamente diferente, mesmo
  citando o mesmo mindset AI Native como pano de fundo.
- `genai/` documenta padrões de **arquitetura de aplicação** (RAG pipeline, multi-agent,
  chatbot), MCP-validado contra doc externa, com foco no ShopAgent. Esta aula é **mecânica
  interna** (tokenização, embeddings, atenção, context window) que **explica por que** os
  padrões de `genai/` funcionam ou falham — uma camada abaixo, não a mesma coisa.
- `prompt-engineering/` documenta técnicas de prompt (CoT, few-shot); esta aula explica o
  mecanismo por trás de por que essas técnicas funcionam.

Nota de relação entre os 4 domínios registrada em `llm-internals/index.md`.

## O que foi Gerado

**Domínio novo completo:**
```
.claude/kb/llm-internals/
  index.md                                        # navegação, key concepts, relação com outros
                                                    # domínios, gaps extensos (L1-L10 não processadas)
  quick-reference.md                               # 8 estágios, decision matrix, pitfalls
  concepts/
    engrenagem-invisivel-8-estagios.md             # o modelo mental central (confidence 0.85)
    tokenizacao-e-economia-de-tokens.md            # PT vs EN 3x custo (confidence 0.85)
  patterns/
    estrutura-modulo-gni-fundamentals.md           # os 3 chunks do módulo + roteiro L1-L10
```

**`concepts/engrenagem-invisivel-8-estagios.md`** — os 8 estágios (texto humano → tokenização →
embeddings → atenção → context window → geração/config → produtização → agentes autônomos); a
virada de mindset "caixa preta/oráculo → sistema de engenharia"; tabela cruzando cada estágio com
a aula futura (L1-L10) que vai aprofundá-lo.

**`concepts/tokenizacao-e-economia-de-tokens.md`** — o fato concreto (português gasta ~3x mais
tokens que inglês), a recomendação prática (promptar em inglês em produção), "tokens como moeda".

**`patterns/estrutura-modulo-gni-fundamentals.md`** — como o módulo se organiza (modular +
narrativa sequencial + mão na massa) e o roteiro completo L1-L10, servindo de checklist de
proveniência para quando cada aula futura for processada.

**Manifesto** (`.claude/kb/_index.yaml`) — novo domínio `llm-internals` registrado
(`scope: portable`, `status: in_progress` — deliberadamente não `complete`, pois só 1 de ~11
aulas do módulo foi processada), `last_domain_added: llm-internals`, changelog detalhado.

**Mapa mental** — novo submapa `mapa-mental/data/llm-internals.json` (32 nós: 4 ramos de
conteúdo + 1 ramo de gaps com 9 perguntas em aberto, todas em vermelho). Registrado em
`mapa-mental/data/manifest.json`. `mapa-mental/data/principal.json`: o nó "Layer 1" ganhou
`linkTo: "llm-internals"` (deixou de ser placeholder). Validado por estrutura: **32 nós**, 1
raiz, 0 duplicados, 0 órfãos — sem screenshots, conforme protocolo.

## Suposições / [REVISAR]

- **Nome do domínio `llm-internals`** — escolhido para deixar explícita a diferença de `genai`
  (arquitetura) sem colidir nominalmente. Se o módulo completo (L1-L10) revelar um nome mais
  natural em português consistente com o resto do KB, considerar rename antes que o domínio
  cresça muito (agora é o momento mais barato para isso, com só 2 concepts).
- **`status: in_progress`** — primeira vez que uso esse valor no `_index.yaml` (os outros
  domínios são `complete`). Deliberado: sinaliza que faltam ~10 aulas antes deste domínio poder
  ser considerado fechado, do mesmo jeito que `mindset` só virou "completo" na A11.
- **`mcp_validated: null`** — mesmo critério de `mindset`: conteúdo de curso sobre arquitetura de
  LLM já publicada (Transformer et al.), não documentação externa validada nesta passada. Pode
  valer a pena validar via Context7/Exa quando as aulas técnicas (L4 embeddings, L6 atenção)
  chegarem, já que ali o conteúdo vira mais "documentação de tecnologia" (arquitetura Transformer
  real) do que "opinião/mindset do curso".
- Nenhum arquivo do ShopAgent foi tocado.

## Nota técnica

Nesta sessão, o drive `D:` esteve temporariamente inacessível ao shell durante o processamento
da aula anterior (A11 do Layer 0) e voltou a ficar acessível para esta aula — `cp` funcionou
normalmente, sem precisar do workaround de reescrever o conteúdo via `Write`.
