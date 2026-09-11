# Automação Overnight (Estágio 4 -- Transcender)

> **Purpose**: Fluxo concreto de 7 passos que automatiza o processo mental (análise de reunião,
> priorização, codificação) para operar sem intervenção humana durante a noite, entregando
> Pull Requests prontos para revisão na manhã seguinte.
> **MCP Validated**: N/A -- exemplo do instrutor na aula A3, não de uma tecnologia externa.

## When to Use

- Quando você já está no Estágio 3 (Automação) do framework de [Níveis de IA](../concepts/niveis-de-ia.md)
  e quer avançar para o Estágio 4 (Transcender)
- Ao ter um backlog de reuniões/decisões que geram trabalho repetitivo de análise + codificação
- Quando o gargalo de entrega é o tempo humano disponível, não a capacidade dos agentes
- **Não usar** para decisões estratégicas ou criativas não-repetitivas -- automação de processo
  mental é para tarefas repetitivas, com supervisão humana na revisão final, não para substituir
  julgamento estratégico

## Implementation

Processo de 7 passos -- não é código, é a arquitetura de um pipeline de agentes que roda enquanto
o humano está fora do loop operacional.

```markdown
Passo 1 -- Gravar e transcrever a reunião (ex: Firefly, Crispy)
Resultado esperado: arquivo de transcrição.

Passo 2 -- Enviar a transcrição para um repositório via MCP (conectado por tags)
Resultado esperado: transcrição armazenada, aciona uma trigger.

Passo 3 -- Trigger ativa um sub-agente que destrincha a conversa
Resultado esperado: lista de atividades categorizadas por prioridade (P0, P1, P2, P3 -- da mais
crítica à mais fácil).

Passo 4 -- À meia-noite, um sistema aciona um agente para trabalho overnight
Resultado esperado: agente inicia o processo de forma autônoma, sem supervisão.

Passo 5 -- O agente entende o contexto do backlog e os change logs do codebase
Resultado esperado: compreensão do estado atual do projeto antes de agir.

Passo 6 -- O agente aciona agentes específicos para as mudanças (ex: só P0 e P1)
Resultado esperado: agentes especializados executam as tarefas de desenvolvimento.

Passo 7 -- Pela manhã, o profissional encontra de 3 a 5 PRs prontos para revisão
Resultado esperado: entregas prontas, humano volta ao loop só para revisar/aprovar.
```

O humano se remove da **execução**, mas permanece na **supervisão e decisão estratégica** (a
revisão dos PRs) -- "transcender" não é abandono, é sair de dentro do processo pra trabalhar
sobre ele.

## Configuration

| Setting | Default | Description |
|---------|---------|-------------|
| Priorização | P0-P3 | Classificação de criticidade que decide quais tarefas o agente overnight ataca primeiro |
| Horário de disparo | Meia-noite | Momento em que o sistema aciona o agente para o ciclo overnight |
| Escopo por ciclo | Só P0 e P1 (no exemplo) | Limitar o escopo automatizado reduz risco -- não processar tudo de uma vez |

## Example Usage

**Situação do instrutor:** uma reunião de planejamento gera uma lista de decisões e tarefas que,
manualmente, levariam o dia seguinte inteiro para virar código. Em vez disso: a reunião é gravada,
transcrita, priorizada automaticamente (P0-P3), e processada por agentes à noite. O profissional
"acorda com 3 a 5 PRs prontos para revisão" -- o trabalho de análise e codificação já aconteceu.

## See Also

- [Níveis de IA (4 estágios)](../concepts/niveis-de-ia.md) -- este pattern é o exemplo concreto do Estágio 4
- [Framework dos 4 Pilares](framework-4-pilares.md) -- mesma lógica de Delegar/Orquestrar, aplicada a um ciclo autônomo noturno
- [AI Native Engineer](../concepts/ai-native-engineer.md)
