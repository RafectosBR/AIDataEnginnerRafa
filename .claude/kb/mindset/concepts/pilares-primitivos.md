# Pilares Primitivos (Especificar, Delegar, Orquestrar, Verificar)

> **Purpose**: Os quatro pilares que formam a base do trabalho do AI Native Engineer -- o ciclo
> mental que substitui o antigo "escrever, testar, depurar".
> **Confidence**: 0.90 -- conteúdo original do manifesto do curso, sem validação externa (MCP N/A).
> **MCP Validated**: N/A -- ver nota em `../index.md`.

## Overview

Os quatro pilares primitivos são o framework prático do AI Native Engineer para abordar qualquer
problema com IA, do mais simples ao mais complexo: **Especificar → Delegar → Orquestrar →
Verificar**. Dominar esse ciclo é o que diferencia um "AI curious" de um AI Native Engineer, e é
descrito no manifesto como o que torna o profissional "literalmente fora da curva".

## O Padrão

```markdown
## Os 4 Pilares

1. **Especificar** -- definir com clareza o que precisa ser feito: o problema, os objetivos,
   os critérios de sucesso.
2. **Delegar** -- atribuir tarefas específicas a agentes de IA ou ferramentas, confiando a
   execução a eles.
3. **Orquestrar** -- coordenar as tarefas delegadas: sequência lógica, comunicação entre
   agentes, fluxo correto de dados.
4. **Verificar** -- validar os resultados: qualidade, acurácia, aderência à especificação
   inicial.

Este ciclo substitui o antigo "escrever código → testar → depurar" do Software 2.0.
```

## O que é uma "primitiva de primeira classe"?

> **Pergunta do manifesto:** "O que é uma primitiva de primeira classe?"
> **Resposta (exemplificada pelo instrutor):** "Você vai aprender a especificar, você vai
> aprender a delegar, você vai aprender a orquestrar e você vai aprender a verificar. E esses
> quatro pilares vão te tornar, literalmente, fora da curva."

Ou seja: uma primitiva de primeira classe é uma operação mental tratada como bloco de construção
fundamental do trabalho -- assim como variáveis e funções são primitivas de uma linguagem de
programação, especificar/delegar/orquestrar/verificar são as primitivas do pensamento do AI
Native Engineer.

## Por que Importa

Esses pilares são a essência da nova identidade profissional. Fornecem um framework prático e
repetível: ao internalizar esse fluxo, o profissional passa de executor de tarefas manuais a
arquiteto e orquestrador de soluções inteligentes. Permitem construir soluções escaláveis,
robustas e eficientes -- é o "manual de instruções" mental para navegar no Software 3.0.

## Julgamento Humano dentro do Ciclo

Os quatro pilares não são igualmente automatizáveis. **Especificar** e **Verificar** exigem
julgamento humano -- a IA não tem contexto de negócio para definir escopo/critérios de sucesso
sozinha, nem para validar se um resultado realmente atende à intenção original. **Delegar** e
**Orquestrar**, por outro lado, são onde a autonomia da IA deve ser aproveitada -- confiar que
agentes executarão tarefas bem especificadas sem supervisão constante.

> Princípio do manifesto: "O aprendizado do AI Native Engineer deve equilibrar o julgamento
> humano com a autonomia da IA, sabendo quando estar presente e quando se retirar do processo."

## Pensar precede Especificar (aula A5)

A aula `A5 -- O Processo Mental` torna explícito um passo antes de Especificar: **Pensar** --
entender o problema, checar se você precisa de mais grounding ou contexto de negócio, ter clareza
antes de tocar no teclado. "Não é a ferramenta que falha, é a ausência do processo mental." O
pilar Verificar, por sua vez, deixa de ser sempre humano: evolui até um score de confiança
decidir se precisa de você (ver
[Quality Gates e Score de Confiança](../patterns/quality-gates-e-score-confianca.md)).

## Especificar na Prática: PRD/SDD (aula A2)

A aula `A2 -- O Shift De Code-Writer a Code-Orchestrator` concretiza o pilar **Especificar** com
uma ferramenta nomeada: documentos de **PRD** (Product Requirement Document) ou **SDD**
(Spec Driven Development) -- requisitos, restrições (guard rails) e intenção explícitos, escritos
para serem consumidos por agentes de IA. A qualidade dessa especificação determina a qualidade do
código gerado -- é o principal "ponto de alavancagem" do Code-Orchestrator, o mesmo papel do
Orquestrador descrito em [Software 3.0](software-3-0.md).

A aula `A4 -- A Nova Identidade` aprofunda as **técnicas** dessa spec -- Ground Truth (dar o
resultado final para a IA fazer engenharia reversa), **Don'ts > Dos** (LLMs se comportam melhor
com restrições do que com instruções positivas) e o modelo Inputers/Transformers/Outputers.
Tudo detalhado em [Especificação de Alta Qualidade](especificacao-de-alta-qualidade.md).

## Delegar na Prática: "Let Them Cook" (aula A4)

Depois da spec e dos guardrails, o orquestrador **delega e se afasta** -- "você toma um café
enquanto 3, 4, 7, 20 agentes trabalham". É a materialização do pilar Delegar, só possível *após*
Especificar bem. Não é abandono: o par obrigatório é o pilar Verificar (abaixo).

## Trust but Verify: o pilar Verificar nomeado (aula A4)

A aula `A4` batiza o pilar **Verificar** com um princípio de controle: **Trust but Verify**
(atribuído no slide a Addy Osmani / Google). Você delega a execução e confia nos agentes (Trust),
mas mantém a responsabilidade final e revisa **cada decisão, cada commit, cada deploy** (Verify).
Você não sai do processo -- muda de posição: de executor para revisor e juiz final, o
**garantidor final** do sistema.

> "Quanto mais poder você delega, mais responsável você se torna."

Verdade contraintuitiva: delegar não é "se livrar" do trabalho, é assumir um nível mais alto de
responsabilidade sobre o sistema como um todo. Previne a complacência -- o erro de aceitar o
output da IA sem revisão e perder o controle da qualidade.

**A aula A9 nomeia isto o Paradoxo da Autonomia e fecha o raciocínio:** revisar e aprovar um
output com qualidade é **mais difícil** do que escrevê-lo -- exige mais inteligência, não menos.
Delegar não tira você do jogo, muda o jogo de "escrever" para "julgar". A responsabilidade por
falhas é **sempre humana** -- "não foi o Claudinho que errou", foi quem aprovou o processo. A
analogia central é autopilot (a IA mantém rota/altitude) vs. piloto (o humano decide em
emergência e responde por cada vida). Ver o detalhamento completo, incluindo os **4 Pilares do
Julgamento** (Porquê/Quando/O quê/Como -- não confundir com estes 4 Pilares Primitivos), em
[Julgamento e Responsabilidade](julgamento-e-responsabilidade.md).

## Common Mistakes

### Wrong

Subestimar a importância do julgamento humano no ciclo -- seja por confiança excessiva na IA
(delegar decisões críticas sem verificação, correndo risco de erro), seja por desconfiança
exagerada (microgerenciar cada passo do agente, perdendo toda a eficiência ganha ao delegar --
aula A3 batiza esse traço de **"Control Freak"**, mais comum em profissionais seniores, e nota
que ele trava a pessoa no Estágio 2 do framework de [Níveis de IA](niveis-de-ia.md)).

- **Erro específico de Delegar** (aula A2): achar que revisar/ajustar o código gerado pela IA é
  "trabalho em dobro" -- na prática, revisar substitui escrever do zero, não soma a ele.
- **Erro específico de Especificar** (aula A2): pular guard rails e restrições na especificação,
  tratando a IA como "gerador de código" sem contexto -- resulta em código que não atende ao
  negócio ou tem falhas de arquitetura/segurança (mesmo princípio dos pilares Day One, ver
  [Governança e Pilares de Produção](governanca-e-pilares-producao.md)).

### Correct

Reservar o julgamento humano para **especificar** (definir escopo e critérios) e **verificar**
(validar resultado contra a especificação); confiar na IA para executar **delegar** e
**orquestrar** dentro dos limites definidos.

## Related

- [Software 3.0 e o Orquestrador](software-3-0.md)
- [AI Native Engineer](ai-native-engineer.md)
- [Especificação de Alta Qualidade](especificacao-de-alta-qualidade.md)
- [Framework dos 4 Pilares](../patterns/framework-4-pilares.md)
