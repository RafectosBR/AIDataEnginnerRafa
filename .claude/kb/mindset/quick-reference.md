# Mindset Quick Reference

> Fast lookup tables. For full explanations, see linked files.
> **MCP Validated:** N/A -- conteúdo do curso, não de uma tecnologia externa.
> **Modelos mentais (Ato 3) e ferramentas de raciocínio (A5-A7):** ver
> [quick-reference-modelos-mentais.md](quick-reference-modelos-mentais.md).

## As 4 Camadas da Formação

| Camada | Foco | Resultado Esperado | Duração confirmada (slide "As 4 Layers") |
|--------|------|---------------------|-------------------------------------------|
| 1. Mindset | Approach, identidade, modelos mentais | Pensar diferente antes de tocar em ferramenta | ~1h -- camada central ("você está aqui") |
| 2. Fundamentos | Teoria comum (tokens, agentes, multiagentes, ferramentas) | Base conceitual sólida | Layer 1 -- ~20h |
| 3. Workshops | Prática guiada com tecnologias principais | Proficiência técnica aplicada | Layer 2 -- ~25h |
| 4. Bootcamps | Construção autônoma, projetos fim a fim | Soluções enterprise em produção | Layer 3 -- ~20h -- termina em Deploy em Produção |

## Os 4 Pilares Primitivos

| Pilar | Pergunta que Responde |
|-------|------------------------|
| Especificar | O que precisa ser feito? Quais os critérios de sucesso? |
| Delegar | Que agente/ferramenta executa esta tarefa? |
| Orquestrar | Em que ordem, com que comunicação entre agentes? |
| Verificar | O resultado atende à especificação? |

## Pirâmide Invertida 80/15/5 (aula A4) e Ecossistema de Execução

| Faixa (% tempo) | Pilares | Atividade |
|-----------------|---------|-----------|
| 80% Análise + Especificação | Especificar | Business alignment, ROI, spec detalhada (Ground Truth + Don'ts) |
| 15% Orquestração | Delegar + Orquestrar | Paradigma de execução, guardrails, quality gates |
| 5% Execução + Verificação | Verificar | Revisar commits/deploys (execução é delegada) |

Analogia "pedreiro → arquiteto". Spec de alta qualidade = Ground Truth (a IA faz engenharia reversa) + **Don'ts > Dos**. Modo de execução: Terminal (Claude Code) · IDE (Cursor) · Cloud (Codex) · CI/CD (Pipeline) · Quality Gates (Eval).

## Software 2.0 vs Software 3.0 (aula A2: Code-Writer vs Code-Orchestrator)

| Dimensão | Software 2.0 | Software 3.0 |
|----------|--------------|---------------|
| Tempo escrevendo código | 80% | 20% |
| Tempo orquestrando | 20% | 80% |
| Papel do engenheiro | Executor de código (Code-Writer) | Orquestrador de agentes (Code-Orchestrator) |

No Software 3.0, **vocabulário/patterns > sintaxe de linguagem** (aula A7).

## Antes de 2026 vs. A Partir de 2026

| Dimensão | Antes de 2026 (Experimentação) | A partir de 2026 (Produção) |
|----------|----------------------------------|-------------------------------|
| Ambiente | Lab, notebook, POC | Sistema 24/7, missão crítica |
| SLA / Uptime | Não importa | Crítico, monitorado |
| Papel da IA | Projeto lateral | Core business, espinha dorsal |
| Modelo LLM | Visto como "júnior" | Visto como "pleno/PhD level" |

## Os 4 Pilares "Day One" (produção)

| Pilar | O que garante |
|-------|----------------|
| Observabilidade | Logs e métricas de cada decisão/ação |
| Guardrails | Limites de ação do agente |
| Memória | Continuidade de longo prazo |
| Engenharia de Contexto | Gestão do contexto fornecido ao modelo |

## Decision Matrix

| Use Case | Choose |
|----------|--------|
| Começando a formação do zero | Comece pelo Mindset (manifesto), não pelo Workshop/Bootcamp |
| Decidir onde investir tempo num projeto de IA | Pirâmide 80/15/5: 80% análise+spec, 15% orquestração, 5% execução+verificação |
| Escrever a spec para a IA | Ground Truth + Dos + Don'ts explícitos -- "qualidade do output = qualidade da spec" |
| Sentindo dificuldade num bootcamp/projeto avançado | Revisite Fundamentos/Workshops -- não force a barra |
| Avaliando se a IA pode decidir sozinha | Julgamento humano em especificar e verificar; autonomia em delegar/orquestrar |
| Quer só aprender uma ferramenta pontual | Workshop/tutorial focado é suficiente -- formação completa é para quem quer a jornada inteira |

## Common Pitfalls

| Don't | Do |
|-------|-----|
| Pular o Mindset e ir direto para Workshops/Bootcamps | Comece pelo manifesto -- ele muda como você absorve o resto |
| Achar que o objetivo é escrever mais/melhor código | Meça sucesso por orquestração eficaz de agentes (regra 80-20) |
| Microgerenciar cada passo do agente | Confie na delegação; intervenha em especificar e verificar |
| Delegar decisões críticas sem verificação | Julgamento humano em especificar e verificar; "Trust but Verify" -- você é o garantidor final |
| Achar que "Let them cook" = sair do processo e não ter responsabilidade | Delegar aumenta a responsabilidade, não a reduz |
| Escrever spec vaga ("cria um pipeline") | Contrato detalhado: Ground Truth, fontes, formato, transformações, don'ts |
| Pular etapas por confiar só na teoria | Percorra Mindset → Fundamentos → Workshops → Bootcamps em ordem |
| Escolher o modelo mais avançado antes de arrumar os dados | Invista 80-90% do tempo em dados/governança primeiro |
| Adicionar observabilidade/guardrails só depois de ir a produção | Implemente os 4 pilares "Day One" desde a v1 |

## Frases-Chave do Manifesto

| Frase | Conceito |
|-------|----------|
| "Não é quem usa, é quem pensa com IA." | AI Native Engineer |
| "Ter o bisturi não te faz cirurgião." | AI Native Engineer (A4) -- ferramenta ≠ identidade |
| "80% do seu dia é antes de abrir o terminal." | Pirâmide Invertida 80/15/5 (A4) |
| "Quanto mais poder você delega, mais responsável você se torna." | Trust but Verify (A4) |
| "80% orquestrando, 20% escrevendo." | Software 3.0 / Regra 80-20 |
| "O mindset correto ... é literalmente a parte mais difícil." | Mindset |
| "IA falha por dados. Não por modelos." | IA Falha por Dados, Não por Modelos |
| "Graças a Deus, governança virou algo não opcional." | Governança de Dados |
| "Você não vai perder seu emprego para IA. Vai perder para quem orquestra com IA." | Code-Writer vs Code-Orchestrator |

## Related Documentation

Navegação completa: [`index.md`](index.md) · modelos mentais A5-A7: [quick-reference-modelos-mentais.md](quick-reference-modelos-mentais.md).
