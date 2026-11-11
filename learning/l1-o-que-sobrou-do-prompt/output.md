# l1-o-que-sobrou-do-prompt — Output

> Registro de proveniência para `learning/l1-o-que-sobrou-do-prompt/`. Ver fluxo completo
> em [`../../LEARNING_CHARTER.md`](../../LEARNING_CHARTER.md).

## Identificação

- **Arquivo fonte:** `D:\Formacao AI DataEnginner\LAYER 1 FOUNDATIONS\De Prompt Enginnering a Context Enginnering\A1  O Que Sobrou do Prompt Estrutura e Tags.json`
- **Título inferido:** "O Que Sobrou do Prompt Engineering: Estruturas de Tags, XML e Anti-Patterns
  em Modelos de Reasoning (2026)"
- **Layer:** Layer 1 (Foundations) -- módulo "De Prompt Engineering a Context Engineering". Aula A1.
- **`dominio_principal` (do JSON):** "Engenharia de Prompt / AI Engineering / Arquitetura de
  Sistemas com LLMs"
- **Nível:** intermediário a avançado
- **Sétimo JSON com `classificacao_rag`** (mesmo critério das aulas anteriores do curso) -- não
  usado na extração de KB.

## Por Que Importa

A A0 havia adiado explicitamente "estruturas e tags de instrução" para a "próxima aula" -- esta
é literalmente essa aula. Resolve o gap de forma completa (3 tags canônicas + suporte por
provedor) e, de bônus, aprofunda o componente 5 do framework (Schema de Saída).

## Classificação (conforme `LEARNING_CHARTER.md`)

**Extensão do domínio existente** -- `.claude/kb/context-engineering/` -- não domínio novo. A
aula continua dentro do mesmo módulo e do mesmo framework de 5 componentes já estabelecido pela
A0.

**Cross-referência feita antes de escrever** (protocolo do charter) -- verifiquei 4 overlaps
antes de criar qualquer arquivo:
1. **Output forçado / schema** -- `prompt-engineering/concepts/output-formatting.md` já cobre o
   MECANISMO (JSON mode, Pydantic, retry, 99% schema adherence). A A1 contribui o PORQUÊ/QUANDO
   (contrato obrigatório em pipelines encadeados/subagentes), não duplicado.
2. **Chain of Thought obsoleto** -- `llm-internals/concepts/reasoning-models-e-chain-of-thought.md`
   já dizia que CoT "tornou-se embedada" (redundante). A A1 adiciona uma nuance mais forte: não é
   só redundante, **adiciona ruído**. Estendido o arquivo existente em vez de duplicar.
3. **"When NOT to Use CoT"** -- `prompt-engineering/concepts/chain-of-thought.md` já tinha essa
   seção (lookups simples, latência crítica), sem menção a reasoning models. Adicionado um bullet
   cross-referenciando os dois domínios.
4. **Needle in a Haystack / tamanho de contexto** -- já detalhado em
   `llm-internals/concepts/janela-de-contexto-e-rag-tokens.md`. A A1 contribui a REGRA DE DECISÃO
   (256 tokens bem geridos > 2M mal geridos), não a mecânica -- estendido `context-rot.md` (mesmo
   domínio, ângulo de arquitetura em vez de sintoma).

## O que foi Gerado

**2 concepts novos** em `.claude/kb/context-engineering/concepts/`:
- `estrutura-xml-e-anti-patterns-de-instrucao.md` (confidence 0.90) -- as 3 tags canônicas,
  tabela de suporte por provedor, e os 2 anti-patterns (all caps = sinal de risco/refusal;
  CoT manual em reasoning models = ruído). Resolve o gap "estruturas e tags" da A0.
- `output-forcado-como-contrato.md` (confidence 0.90) -- "force JSON, não peça JSON": schema
  como contrato obrigatório em sistemas encadeados/subagentes.

**Estendido** (cross-reference, sem duplicar mecanismo):
- `concepts/context-rot.md` -- nova seção "Tamanho de Contexto vs. Qualidade de Retrieval"
  (regra de decisão de needle in a haystack); seção Progressive Disclosure atualizada para
  "Gap Confirmado Após A1" (a aula reforça a importância, ainda não detalha a mecânica).
- `concepts/cinco-componentes-da-engenharia-de-contexto.md` -- linhas 1 (Instruções) e 5 (Schema
  de Saída) da tabela de componentes agora apontam para os 2 novos concepts.
- `../../llm-internals/concepts/reasoning-models-e-chain-of-thought.md` -- adicionado parágrafo
  "Não é só redundante -- adiciona ruído", cross-referenciando o novo concept.
- `../../prompt-engineering/concepts/chain-of-thought.md` -- bullet novo em "When NOT to Use CoT"
  sobre reasoning models com thinking mode nativo.
- `index.md`, `quick-reference.md`, `patterns/estrutura-modulo-prompt-a-context.md` -- navegação,
  key concepts, decision matrix, pitfalls e tabela de cobertura/gaps atualizados; gap
  "estruturas e tags" removido da lista de gaps (resolvido).

**Manifesto** (`.claude/kb/_index.yaml`) -- 2 novos concepts registrados no domínio
`context-engineering`, nova entrada de `sources` (A1), changelog detalhado, `status` continua
`in_progress` (ainda faltam Progressive Disclosure, LLMS OS, prompt injection, padronizações).
Validado com `python3 -c "import yaml; ..."`.

**Mapa mental** -- novo ramo (nós 30-37) em `mapa-mental/data/context-engineering.json` para a
A1; nó 53 (gap "estruturas e tags") removido -- resolvido. `principal.json`: label do nó 7
atualizado de "só A0" para "A0-A1". Validado por estrutura: 33 nós no submapa (era 26), 1 raiz,
0 duplicados, 0 órfãos; 7 nós no `principal.json`, mesma validação -- sem screenshots, conforme
protocolo de token economy.

## Suposições / [REVISAR]

- **Não criei arquivo separado para "disciplina"/"4 pilares"**: a aula menciona "quatro pilares"
  sem enumerá-los formalmente como tal (ver `perguntas_que_ficam_abertas` do JSON fonte) -- optei
  por representar isso como um nó-resumo (⭐ id 37) no mapa mental em vez de um concept próprio,
  já que o conteúdo substantivo (os 4 itens) já está nos 2 concepts novos + llm-internals. Se uma
  aula futura formalizar os "4 pilares" como framework nomeado, criar o concept então.
- **"AI Native Engineer / A-shaped"** -- conteúdo sobre carreira/perfil profissional já existe em
  `mindset/` (manifesto); não dupliquei aqui, só não criei nenhum arquivo novo para esse ângulo.
- Nenhum arquivo do ShopAgent foi tocado.
