# Framework dos 4 Pilares (Especificar → Delegar → Orquestrar → Verificar)

> **Purpose**: Processo aplicável para abordar qualquer tarefa/projeto de engenharia com IA,
> aplicando a Regra 80-20 (orquestração vs código) em vez do ciclo tradicional
> "escrever → testar → depurar".
> **MCP Validated**: N/A -- framework do manifesto do curso, não de uma tecnologia externa.

## When to Use

- Ao iniciar qualquer tarefa, feature ou projeto onde IA/agentes vão executar parte do trabalho
- Ao desenhar um sistema multiagente (ex: um crew de agentes especializados)
- Ao decidir onde investir seu tempo num projeto: escrever mais código vs. orquestrar melhor
- Ao revisar por que uma tarefa "delegada" à IA não saiu como esperado (auditoria do ciclo)
- Como critério de decisão entre a abordagem do Software 2.0 (código-primeiro) e a do Software
  3.0 (orquestração-primeiro)

## Implementation

Este não é um framework de código -- é um processo mental/organizacional de 4 passos, aplicado
antes, durante e depois de delegar trabalho a agentes de IA.

```markdown
## Passo 1 -- Especificar
Ação: Definir com clareza o problema, os objetivos e os critérios de sucesso; identificar quais
partes do trabalho podem ser delegadas a agentes de IA.
Resultado esperado: Uma especificação clara, traduzível em um workflow para agentes.
Quem decide: Humano (julgamento de negócio/contexto -- a IA não tem esse contexto sozinha).

## Passo 2 -- Delegar
Ação: Atribuir tarefas específicas a agentes de IA ou ferramentas, confiando a execução a eles.
Resultado esperado: Cada tarefa tem um responsável claro (agente/subagente/ferramenta).
Quem decide: Humano define o "quê"; o agente executa o "como".

## Passo 3 -- Orquestrar
Ação: Coordenar os agentes/subagentes/ferramentas -- definir o fluxo de trabalho, a sequência
lógica, a comunicação entre eles e como os dados fluem.
Resultado esperado: Sistema orquestrado onde a IA executa a maior parte do trabalho pesado,
coordenado pelo engenheiro. É aqui que a maior parte do tempo (80%) deve ser investida.
Quem decide: Humano desenha o fluxo; agentes executam dentro dele.

## Passo 4 -- Verificar
Ação: Validar os resultados gerados pelos agentes -- qualidade, acurácia, aderência à
especificação inicial do Passo 1.
Resultado esperado: Resultados validados, prontos para entrega ou integração.
Quem decide: Humano (mesmo motivo do Passo 1 -- julgamento não é delegável).
```

## Regra 80-20

| Atividade | Software 2.0 | Software 3.0 (este framework) |
|-----------|---------------|-------------------------------|
| Orquestrar (Passos 1, 3, 4) | 20% do tempo | 80% do tempo |
| Escrever código (parte do Passo 3, integração/glue) | 80% do tempo | 20% do tempo |

O código que ainda é escrito no Software 3.0 serve majoritariamente à **lógica de orquestração**
(Passo 3) -- não à implementação manual de cada funcionalidade de negócio.

## Pirâmide Invertida 80/15/5 (aula A4)

A aula `A4 -- A Nova Identidade` refina a Regra 80-20 numa divisão de **três** faixas, mapeada
diretamente sobre os 4 pilares:

| Faixa | % do tempo | Pilares | Atividade |
|-------|-----------|---------|-----------|
| Análise + Especificação | **80%** | Especificar (+ "Passo 0" entender o negócio) | Business alignment, coleta de requisitos, ROI, e a spec detalhada (Ground Truth, Don'ts) |
| Orquestração | **15%** | Delegar + Orquestrar | Escolher o paradigma de execução, definir guardrails, montar quality gates |
| Execução + Verificação | **5%** | Verificar (execução é delegada) | Revisar commits/deploys; a codificação bruta é feita pelos agentes |

Inverte a pirâmide tradicional (80% codificando/depurando, 20% planejando). Analogia do
instrutor: **"a gente sai de pedreiro para arquiteto"** -- o pedreiro assenta tijolo por tijolo
(codificação manual); o arquiteto projeta, especifica e orquestra sem pôr a mão na massa.

> "80% do seu dia realmente é antes de abrir o terminal."

Erro comum (aula A4): pular a faixa dos 80% -- foco excessivo em tecnologia/execução, sintoma é
resolver o problema errado ou não conseguir justificar o ROI. Correção: forçar-se a não abrir o
terminal até a visão de negócio estar clara.

## O Ecossistema de Execução (aula A4, aprofundado na A8)

Ao **delegar** e **orquestrar**, o AI Native Engineer escolhe entre paradigmas de interface --
cada um com um agente/ferramenta de referência. O humano no centro é o **garantidor final**
("cada commit, cada deploy, cada decisão -- a responsabilidade é sua"). A aula A8 detalha os 4
paradigmas (IDE First, Terminal First, Cloud First, Messaging First), força/limitação de cada um
e o critério de escolha ("não é qual é o melhor, é qual o caso de uso") -- ver
[Paradigmas de Interface com AI Code Agents](paradigmas-de-interface-ai.md). Isto **resolve por
completo** a pergunta que ficara parcial desde a aula A2 ("quais agentes usar e como escolher").

## "Let Them Cook" -- o momento de se retirar (aula A4)

Depois de uma spec de alta qualidade e dos guardrails definidos, o orquestrador **delega e se
afasta**: "você toma um café enquanto 3, 4, 7, 20 agentes trabalham". Não é abandono -- é a
materialização do pilar Delegar, só possível *após* Especificar bem. O par obrigatório é
**Trust but Verify** (ver [Pilares Primitivos](../concepts/pilares-primitivos.md)): delega a
execução, mas revisa cada resultado.

## Example Usage

**Decisão real do manifesto -- código vs. orquestração:**

- **Opção A (Software 2.0):** o engenheiro escreve 80% do código manualmente e gasta 20%
  orquestrando.
- **Opção B (Software 3.0 -- recomendada):** o engenheiro gasta 80% do tempo orquestrando
  agentes e processos, e 20% escrevendo código (geralmente lógica de orquestração).
- **Critério de escolha:** a mudança de paradigma do mercado -- "tudo mudou nesse último ano",
  segundo o instrutor, numa "revolução gigantesca de software 3.0".

**Aplicação concreta sugerida pelo manifesto:**

1. Antes de construir um sistema multiagente, refletir sobre o papel que a IA terá, quais
   tarefas serão delegadas e quais exigem julgamento humano (Passo 1).
2. Desenhar o fluxo de trabalho com agentes, definir quais dados cada agente processa e como se
   comunicam, **antes** de escrever qualquer código de orquestração (Passos 1→3).
3. Gastar tempo especificando objetivos e resultados esperados para os agentes, e menos tempo
   microgerenciando ou reescrevendo o código que eles geram (Passo 2, evitar erro comum).
4. Verificar se a saída da IA está correta e alinhada às expectativas antes de aceitar o
   resultado como final (Passo 4).

## Versão Estendida: Fluxo do Code-Orchestrator (aula A2)

A aula `A2 -- O Shift De Code-Writer a Code-Orchestrator` detalha os mesmos 4 pilares como um
fluxo de 5 passos concretos, adicionando um passo antes (entender o negócio) e um depois (deploy):

```markdown
Passo 0 -- Entender o negócio (novo, precede Especificar)
Ação: coletar informações e alinhar com o negócio antes de qualquer especificação.
Resultado esperado: compreensão clara do objetivo e da necessidade do cliente.

Passo 1 -- Especificar (concretiza o pilar Especificar)
Ação: escrever um documento PRD ou SDD (Spec Driven Development) -- requisitos, guard rails,
intenção explícita -- que os agentes de IA vão consumir.
Resultado esperado: especificação detalhada, pronta para ser delegada.

Passo 2 -- Delegar (concretiza o pilar Delegar)
Ação: atribuir a implementação a uma frota de agentes especializados (ex.: Cloud Code, Cursor,
Codex).
Resultado esperado: código gerado com base na especificação.

Passo 3 -- Revisar e Iterar (concretiza o pilar Verificar)
Ação: revisar o código gerado, fazer ajustes e refinar com os agentes. O instrutor destaca que
este é o passo mais negligenciado.
Resultado esperado: código final alinhado à especificação.

Passo 5 -- Deploy Automatizado (novo, depois de Verificar)
Ação: deployar via CLIs/APIs/CI/CD, sem passo manual.
Resultado esperado: solução em produção, ciclo completo do Code-Orchestrator.
```

## O Processo Mental: Pensar → Especificar → Delegar → Revisar (aula A5)

A aula `A5 -- O Processo Mental: Pensar Antes de Construir` apresenta o mesmo ciclo com a etapa
de **grounding tornada explícita como Passo 1** (era o "Passo 0" opcional da A2) e a etapa final
enquadrada como um quality gate que evolui:

```markdown
1. PENSAR     -- entender o problema ANTES de tocar no teclado. Verificar se você entende o
                 processo, se precisa de mais grounding, de contexto de negócio ou de pessoas.
                 Muita gente faz isso em notas (Notion/Notes) antes de qualquer prompt.
2. ESPECIFICAR-- escrever o Spec. Ou, num nível de desacoplamento maior: fazer só o brainstorm
                 e pedir para a IA escrever o Spec sobre um template que você já tem.
3. DELEGAR    -- entregar para uma frota de agentes hiperespecializados (base de conhecimento +
                 inteligência específica para aquilo).
4. REVISAR    -- você é o dono, o gatekeeper, o quality gate. Esta etapa NÃO precisa ser sempre
                 humana: evolui de "humano revisa tudo" até "score de confiança decide" -- ver
                 patterns/quality-gates-e-score-confianca.md.
```

> "Se tirar do processo não é sair completamente -- é pensar quais fases a IA pode fazer e em
> quais eu preciso entrar no loop de fato."

O ciclo é iterativo: a cada volta você padroniza e automatiza mais uma fase, saindo do loop onde
já provou confiança. A escolha de *como* abordar cada tarefa dentro desse processo tem três
níveis de maturidade -- ver [Do Vibe Coding ao Spec-Driven](../concepts/vibe-coding-ao-spec-driven.md).

## Common Pitfalls (do ciclo)

| Pilar | Erro Comum | Como Evitar |
|-------|------------|-------------|
| Especificar | Pular direto para "fazer" sem definir critérios de sucesso | Escrever a especificação antes de delegar qualquer tarefa |
| Delegar | Não confiar no agente e reescrever tudo manualmente | Delegar tarefas bem especificadas e confiar na execução |
| Orquestrar | Tratar cada agente isoladamente, sem desenhar o fluxo entre eles | Desenhar explicitamente sequência, comunicação e fluxo de dados |
| Verificar | Aceitar resultado sem checar contra a especificação original | Sempre validar o output contra os critérios definidos no Passo 1 |

## See Also

- [Pilares Primitivos](../concepts/pilares-primitivos.md)
- [Software 3.0 e o Orquestrador](../concepts/software-3-0.md)
- [AI Native Engineer](../concepts/ai-native-engineer.md)
