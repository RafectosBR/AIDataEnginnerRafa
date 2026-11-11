# Context Engineering Knowledge Base

> **Purpose**: A disciplina que sucede Prompt Engineering -- montar o "bubble wrap" de cinco
> componentes (instruções, retrieval, memória, ferramentas, schema de saída) em volta do LLM,
> em vez de buscar a frase mágica. Fonte: módulo "De Prompt Engineering a Context Engineering",
> Layer 1 da Formação AI Data Engineer (Módulo 2 do curso, pós-GNI Fundamentals).
> **MCP Validated**: N/A -- conteúdo de curso (mental models sobre arquitetura de LLM já
> publicada/consolidada), não documentação de tecnologia externa validada nesta passada.
> **Scope**: `portable` -- conhecimento técnico geral sobre engenharia de contexto, reaplicável
> em qualquer projeto, não amarrado ao ShopAgent.
> **Status**: 🚧 Em construção -- aulas A0-A5 processadas.

## Relação com outros domínios de KB

| Domínio | Diferença |
|---------|-----------|
| `llm-internals/` | **Mecânica interna** do LLM (tokens, atenção, geração) -- o "o que acontece por dentro". Este domínio assume isso como dado e foca em "como construir o sistema em volta". |
| `prompt-engineering/` | Técnicas de **prompt** (CoT, few-shot, formatação) -- um dos 5 componentes deste domínio (Instruções), não o todo. |
| `genai/` | Padrões de **arquitetura de aplicação** (RAG pipeline, tool calling, multi-agent) -- a implementação de produção de componentes como Retrieval e Ferramentas. |
| `context-engineering/` (este) | O **framework de 5 componentes** que organiza os outros três domínios num sistema coerente em volta do LLM. |

## Quick Navigation

### Concepts (< 150 lines each)

| File | Purpose |
|------|---------|
| [concepts/ilusao-da-instrucao-perfeita.md](concepts/ilusao-da-instrucao-perfeita.md) | Por que Prompt Engineering virou skill (2026), não profissão (2023) |
| [concepts/cinco-componentes-da-engenharia-de-contexto.md](concepts/cinco-componentes-da-engenharia-de-contexto.md) | O framework: instruções, retrieval, memória, ferramentas, schema de saída |
| [concepts/context-rot.md](concepts/context-rot.md) | Degradação de qualidade por stuffing (~39%), distinta de Lost in the Middle; + decisão de tamanho de contexto (A1) |
| [concepts/estrutura-xml-e-anti-patterns-de-instrucao.md](concepts/estrutura-xml-e-anti-patterns-de-instrucao.md) | 3 tags canônicas (contexto/instrução/output) + anti-patterns: all caps, CoT em reasoning models |
| [concepts/output-forcado-como-contrato.md](concepts/output-forcado-como-contrato.md) | "Force JSON, não peça" -- schema como contrato obrigatório em pipelines encadeados |
| [concepts/playground-e-controles-de-raciocinio.md](concepts/playground-e-controles-de-raciocinio.md) | Modelo, Thinking, Effort (High > Max), System vs User, ler Thinking como log, meta prompting (A2) |
| [concepts/agents-md-fonte-unica-de-contexto.md](concepts/agents-md-fonte-unica-de-contexto.md) | Padrão Agents.md: fim da fragmentação, fonte única, compatibilidade com Claude Code (A4); camadas por escopo e ordem da sessão (A5) |
| [concepts/llm-como-sistema-operacional.md](concepts/llm-como-sistema-operacional.md) | LLM = CPU, context window = RAM, dados = disco, tools/MCP = IO; prompt engineer → OS engineer (A3) |
| [concepts/progressive-disclosure-de-contexto.md](concepts/progressive-disclosure-de-contexto.md) | "Traga só o necessário no momento necessário" -- regra + mecânica de 5 passos (A3) |
| [concepts/run-vs-rag-arquitetura-hibrida.md](concepts/run-vs-rag-arquitetura-hibrida.md) | RAM vs disco, triângulo de decisão, arquitetura híbrida, gravar ≠ armazenar ≠ recuperar (A3) |

### Patterns (< 200 lines each)

| File | Purpose |
|------|---------|
| [patterns/extracao-estruturada-com-teste-ab.md](patterns/extracao-estruturada-com-teste-ab.md) | Template contexto/instrução/output + regra null + protocolo A/B (328 → ~101 tokens) (A2) |
| [patterns/anatomia-agents-md.md](patterns/anatomia-agents-md.md) | 5 blocos, 100-200 linhas, o que não entra, sub-agente mantenedor + auditoria do CLAUDE.md deste repo (A4) |
| [patterns/seis-blocos-de-context-engineering.md](patterns/seis-blocos-de-context-engineering.md) | Input, estruturação, compressão, sequenciamento, ferramentas, memória -- checklist de processo (A3) |
| [patterns/estrutura-modulo-prompt-a-context.md](patterns/estrutura-modulo-prompt-a-context.md) | Roteiro de proveniência do módulo + gaps explícitos |

---

## Quick Reference

- [quick-reference.md](quick-reference.md) - Fast lookup tables

---

## Key Concepts

| Concept | Description |
|---------|-------------|
| **A frase mágica era sintoma, não técnica** | funcionava só porque o resto do contexto estava errado (sem retrieval/memória/tools/schema) |
| **Prompt Engineering: profissão (2023) → skill (2026)** | necessária, mas insuficiente isoladamente -- um dos 5 componentes, não o sistema todo |
| **Os 5 Componentes** | Instruções, Retrieval, Memória, Ferramentas, Schema de Saída -- o "bubble wrap" em volta do LLM cru |
| **Context Rot ≈ Context Rotten** | mesmo fenômeno (saturação por stuffing), dois nomes de módulos diferentes do curso -- aqui quantificado em ~39% de queda em 100 tokens |
| **Context Rot ≠ Lost in the Middle** | um é sobre volume acumulado na sessão, o outro é sobre posição dentro da janela -- frequentemente coexistem, exigem mitigações diferentes |
| **256 tokens bem geridos > 2M tokens mal geridos** | tamanho de contexto só ajuda se a qualidade do *needle in a haystack* acompanha -- senão, contexto gigante só gera mais ruído |
| **3 tags canônicas: contexto / instrução / output** | regra mínima de estruturação, mesmo sem XML completo -- Anthropic trata como canônico, Gemini documenta no Vertex AI |
| **All caps dispara refusal, não obediência** | linguagem imperativa agressiva é lida como sinal de risco pelo modelo -- declarativo com motivação funciona melhor |
| **"Think step by step" em reasoning models adiciona ruído** | não é só obsoleto -- o CoT externo poluiu o *thinking mode* nativo que já aloca tokens de raciocínio internamente |
| **"Force JSON", não "peça JSON"** | schema de saída é um contrato de tipos obrigatórios, não uma preferência de formatação -- obrigatório em pipelines encadeados/subagentes |
| **Estrutura mensurável** | mesmo pedido: 328 → ~101 output tokens, ~3x mais rápido só com contexto/instrução/output (A2) |
| **Effort High, não Max** | Max queima mais tokens por ~10-15% de ganho (estimativa do instrutor); leia o Thinking como log |
| **LLM como OS (Karpathy)** | o modelo é a CPU, não o sistema -- o profissional projeta RAM, disco, IO, rede, scheduling e telemetria |
| **Progressive Disclosure** | não pré-carregar a RAM; trazer só o necessário no momento necessário -- a cola dos 6 blocos |
| **Arquitetura híbrida vence em 2026** | context window para o turno + RAG para histórico; "não existe certo e errado, existe o caso justo" |
| **Agents.md = fonte única** | um Markdown na raiz que todo agente lê; derivados (CLAUDE.md etc.) por sync/symlink/@import -- "não quebre o seu Agents.md" |
| **Camadas por escopo, não duplicação** | rules da ferramenta / pessoal / time / universal -- cada uma só com o que é dela; contexto fixo carrega antes do Progressive Disclosure (A5) |
| **Lint/format fora do contexto** | regra que uma ferramenta garante vai para hook/CI/sub-agente, não para a RAM de toda sessão |
| **5 componentes (o quê) vs 6 blocos (como)** | estrutura do sistema vs processo de montar o contexto a cada turno -- complementares |

---

## Learning Path

| Level | Files |
|-------|-------|
| **Beginner** | concepts/ilusao-da-instrucao-perfeita.md |
| **Intermediate** | concepts/cinco-componentes-da-engenharia-de-contexto.md, concepts/context-rot.md, concepts/estrutura-xml-e-anti-patterns-de-instrucao.md, concepts/output-forcado-como-contrato.md, concepts/playground-e-controles-de-raciocinio.md, patterns/extracao-estruturada-com-teste-ab.md, patterns/estrutura-modulo-prompt-a-context.md |
| **Advanced** | concepts/llm-como-sistema-operacional.md, concepts/progressive-disclosure-de-contexto.md, concepts/run-vs-rag-arquitetura-hibrida.md, patterns/seis-blocos-de-context-engineering.md, concepts/agents-md-fonte-unica-de-contexto.md, patterns/anatomia-agents-md.md |

---

## Agent Usage

| Agent | Primary Files | Use Case |
|-------|---------------|----------|
| genai-architect | concepts/cinco-componentes-da-engenharia-de-contexto.md | Fazer o checklist de 5 componentes ao desenhar uma nova aplicação de LLM |
| ai-prompt-specialist | concepts/ilusao-da-instrucao-perfeita.md | Explicar a um profissional por que reescrever o prompt não resolve um problema de sistema |
| ai-prompt-specialist | concepts/estrutura-xml-e-anti-patterns-de-instrucao.md | Revisar um prompt em produção contra os anti-patterns (all caps, CoT em reasoning model) |
| llm-specialist | concepts/context-rot.md | Diagnosticar se uma degradação de qualidade é por volume (Context Rot) ou por posição (Lost in the Middle) |
| llm-specialist | concepts/output-forcado-como-contrato.md | Decidir se um pipeline encadeado/multiagente precisa de schema forçado |
| ai-prompt-specialist | patterns/extracao-estruturada-com-teste-ab.md | Montar prompt de extração e provar o ganho com A/B |
| genai-architect | patterns/anatomia-agents-md.md | Criar ou auditar o Agents.md / CLAUDE.md de um repo |
| genai-architect | concepts/run-vs-rag-arquitetura-hibrida.md | Decidir o que fica na context window vs no disco (RAG/ledger) |
| genai-architect | patterns/seis-blocos-de-context-engineering.md | Revisar o contexto de um agente bloco a bloco |

---

## Gaps / Open Questions (do material original)

Resolvidos: "estruturas e tags" (A1), "LLMS OS" e "Progressive Disclosure (mecânica)" (A3),
"Agents.md" e "padronizações entre ferramentas" (A4).
Continuam adiados para aulas futuras **deste módulo** -- não inventar profundidade antes:

- Técnicas de compressão / sumarização de turno e calibração de Top K / re-ranking
- *Como* implementar telemetria desde o dia 1 (mecanismo de ferramenta já em KB `langfuse`)
- Como configurar tecnicamente o sub-agente mantenedor do Agents.md e o sync com CLAUDE.md?
- Precedência entre camadas de contexto (pessoal × time × universal) e como linká-las
- Quais são as técnicas de prompt injection (direta e indireta) e como resolvê-las?
- Como implementar Episodic/Semantic Memory na prática neste contexto? (definição em
  `llm-internals`; a A3 adicionou gravar ≠ armazenar ≠ recuperar, sem a implementação)

Quando as aulas correspondentes forem processadas, resolver o gap no arquivo relevante e
atualizar `patterns/estrutura-modulo-prompt-a-context.md`.
