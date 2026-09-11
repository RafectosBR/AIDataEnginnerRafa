# Quick Reference -- Modelos Mentais, Raciocínio e Carreira (A5-A10)

> Lookup rápido das ferramentas de "como pensar / como abordar o trabalho / como durar na
> carreira" das aulas A5 em diante. Fundamentos do manifesto (identidade, paradigma, 4 pilares,
> Day One): ver [quick-reference.md](quick-reference.md). Explicações completas: ver [`index.md`](index.md).
> **Ato 3 (Modelos Mentais) COMPLETO:** AL-6 a AL-9. **Ato 4 (A Ativação) COMPLETO:** AL-10 e
> AL-11 abaixo. 🎯 **Layer 0 (Mindset) inteiro documentado (A0-A11).**

## Os 3 Níveis de Intencionalidade (aula A5) -- abordagem de UMA tarefa

| Nível | Nome | O que falta | Resultado |
|-------|------|-------------|-----------|
| 1 | Vibe Coding (reativo) | tudo -- contexto, spec, constraints | "depende da sorte"; depende do seu mood |
| 2 | Structured Vibe (intencional) | disciplina -- a spec está na cabeça, não no papel | previsível, mas manual |
| 3 | Spec-Driven (arquitetural) | -- | spec→plano→tasks→impl; determinístico, production-ready |

Não confundir com os 4 Estágios de maturidade da pessoa/empresa (Exploração→Otimização→Automação→Transcender).

**Escada da revisão (A5):** humano revisa tudo → 1 agente → dual review → + quality gates → score de confiança decide (P0 com score >90% passa sozinho).

## Análise Sistêmica -- 3 Perguntas (aula A6) -- método da etapa Pensar

| Pergunta | O que levantar |
|----------|----------------|
| 1. Restrições -- "o que me limita?" | budget/prazo · escala/latência/throughput · segurança/compliance (PII, LGPD, multi-cloud) |
| 2. Interfaces -- "como se conectam?" | quem produz/consome; cada seta = 1 contrato (API versionada, schema Avro/Protobuf) |
| 3. Falhas -- "o que quebra?" | dados inválidos, schema drift, latência, downtime → fallback, smoke tests, observabilidade |

Zoom out primeiro (inputers → transformers → storage → outputers). Tecnologia é **consequência** das restrições, não ponto de partida.

## AI Agent Patterns (aula A7) -- workflow vs agêntico

| | Workflow | Agêntico |
|---|---|---|
| Topologia / controle | linear · humano · previsível | grafo · autônomo · adaptativo |
| Padrões | prompt chaining · routing · paralelização (split-merge) · orchestrator | reflection · tools (MCP) · planning · multiagentes |

Pareto: ~80% dos casos = workflow; os ~20% agênticos trazem ~80% do resultado. Sistemas combinam 2-3+ padrões. "O agente é bom? Depende do que você **embrulha** ele" (tools + reflection + prompt + contexto + guardrails).

**3 pilares AI Native (A7):** Diagnosticar (achar padrões reutilizáveis) · Comunicar (vocabulário preciso, adaptado ao interlocutor) · Decidir (arquitetura certa pro contexto).

## Paradigmas de Interface com AI Code Agents (aula A8)

| Paradigma | Exemplo | Use quando |
|-----------|---------|-------------|
| IDE First | Cursor, IndySurf | velocidade, feedback visual, inspecionar código |
| Terminal First | Claude Code | profundidade, customização, dash commands |
| Cloud First | Codex | em movimento, paralelismo, agente 24h |
| Messaging First | OpenClaw (Slack/Teams/WhatsApp) | delegar p/ não-técnico, automação de workflow |

"Não é qual é o melhor, é qual o caso de uso." Paradigmas se combinam (ex: Claude Code via plugin dentro do Cursor).

## Julgamento e Responsabilidade (aula A9) -- fecha o Ato 3

**Paradoxo da Autonomia:** mais delegação = mais responsabilidade + mais inteligência (revisar > escrever em dificuldade).

| 4 Pilares do Julgamento (≠ 4 Pilares Primitivos!) | Pergunta |
|---|---|
| Porquê | qual problema estamos resolvendo? |
| Quando | guardrails -- quando implementar, quais proteções? |
| O quê | quais possibilidades e best practices existem? |
| Como | domínio dos fundamentos de engenharia |

Autopilot (IA: rota/altitude/monitoramento) vs. Piloto (humano: decisão crítica, emergência, **responsabilidade final**). "O julgamento é o que separa demo de produção." Evals = mentalidade, não ferramenta -- "sem eles você deploya no escuro". Responsabilidade por falha é sempre humana -- nunca "foi o Claudinho".

## As 7 Meta-Skills (aula A10) -- "ferramentas mudam, skills permanecem"

| Meta-skill | Em uma frase |
|---|---|
| Escrita diária | qualidade do output = qualidade do input/spec |
| Don'ts / YAGNI | saber o que NÃO quer é tão importante quanto saber o que quer |
| Taste | "funciona, mas está feio" -- discernimento além do funcional |
| Aprendizado contínuo | modo de operação permanente, não evento (framework ADC) |
| Ensinar p/ aprender | teaching loop -- "não é mais good to have, é must to have" |
| Comunicação por jargões | falar a língua de cada audiência |
| Gestão de energia | QUANDO fazer cada tipo de trabalho, não só quanto tempo |

## Ritual de Ativação (aula A11) -- checklist que fecha o Layer 0

`[ ]` Entendo o cenário de 2026 · `[ ]` Sei meu estágio (Níveis de IA) · `[ ]` Penso antes de promptar · `[ ]` Verifico antes de aceitar · `[ ]` Assumo responsabilidade pelo output.

Setup técnico p/ Layer 1: agente instalado · CLAUDE.md (identidade+memória+preferências) · memória habilitada · 1º projeto SDD · GitHub pronto. "Prompt Copy-Paste" (Nível 1) usa só 30-40% da capacidade do modelo.

## Common Pitfalls (modelos mentais)

| Don't | Do |
|-------|-----|
| Abrir o terminal e promptar sem pensar ("fix the bug") -- Nível 1 | Pensar → especificar → delegar → revisar; escreva a spec antes de codar |
| Culpar o modelo pela imprevisibilidade | Adicione processo, constraints, evals -- o determinismo vem do input |
| Começar o projeto por "vamos usar [tecnologia X]" | Comece por "quais são as restrições?" -- a tech é consequência (A6) |
| Testar só o happy path com dados perfeitos | Análise de falhas obrigatória: schema drift, picos, downtime, fallback (A6) |
| Interagir com a IA em linguagem genérica | Nomeie o padrão (routing, reflection, CQRS) -- narrowing no modelo (A7) |
| Ficar preso a um único paradigma de interface | Escolha por caso de uso: velocidade→IDE, profundidade→terminal, mobilidade→cloud, delegação→messaging (A8) |
| Culpar a IA por uma falha em produção | A responsabilidade é de quem aprovou o processo, sempre (A9) |
| Se afastar completamente após delegar | Revise cada output; defina onde a autocorreção pode agir sozinha (A9) |
| Construir identidade em cima de uma ferramenta específica | Invista em meta-skills -- sobrevivem à próxima troca de ferramenta (A10) |

## Frases-Chave (A5-A7)

| Frase | Conceito |
|-------|----------|
| "A qualidade do input está 100% vinculada à qualidade do output." / "LLM é imprevisível? Sim -- porque você é imprevisível." | Lei do Input=Output (A5) |
| "Não é a ferramenta que falha, é a ausência do processo mental." | Processo Mental (A5) |
| "A grande parada do game se chama Context Engineering." | Context Engineering (A5) |
| "Pense 'qual é o sistema que eu preciso entender', não 'o que eu preciso construir'." | Pensamento Sistêmico (A6) |
| "Você não decide mais pela tecnologia. Não importa mais. At all." | Análise por restrições (A6) |
| "Antecipar a falha é muito mais valioso do que corrigir." | Análise de Falhas (A6) |
| "Coisas genéricas geram outputs bons; coisas específicas geram mais inteligência, foco e menos alucinação." | Linguagem dos Padrões (A7) |
| "Sem vocabulário forte, você não consegue fazer o narrowing correto." | Linguagem dos Padrões (A7) |
| "O agente é bom ou não? Depende do que você embrulha ele." | AI Agent Patterns (A7) |
| "A pergunta não é qual é o melhor paradigma, mas para que você precisa utilizar." | Paradigmas de Interface (A8) |
| "Boris Cherny usa 70-80% do pipeline dele em Cloud First." | Paradigmas de Interface (A8) |
| "Quanto mais você delegar para a IA, mais responsável e mais inteligente você se torna." | Paradoxo da Autonomia (A9) |
| "Evals não são ferramentas, são mentalidade... sem eles, você está deployando no escuro." | Julgamento e Responsabilidade (A9) |
| "O piloto responde por cada vida. O avião voa sozinho do outro lado." | Autopilot vs Piloto (A9) |
| "Ferramentas mudam. E skills permanecem." | Meta-Skills (A10) |
| "A qualidade do output está 100% ligada à qualidade do input." | Leitura obsessiva / Meta-Skills (A10) |
| "Trust but Verify. Confie, mas verifique." | Ritual de Ativação (A11) |
| "Sistemas agênticos são efêmeros por padrão." | CLAUDE.md / Memória (A11) |
