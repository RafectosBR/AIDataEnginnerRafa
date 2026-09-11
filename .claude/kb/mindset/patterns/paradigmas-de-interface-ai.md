# Paradigmas de Interface com AI Code Agents

> **Purpose**: Os 4 paradigmas de interface para interagir com um AI code agent -- IDE First,
> Terminal First, Cloud First, Messaging First -- e o critério para escolher entre eles.
> Aprofunda o "Ecossistema de Execução" esboçado em [Framework dos 4 Pilares](framework-4-pilares.md)
> (aula A4) com a aula A8 (Ato 3 / AL-8), resolvendo por completo a pergunta em aberto desde a A2
> ("quais agentes usar e como escolher").
> **MCP Validated**: N/A -- framework do manifesto do curso.

## O Princípio

> "A pergunta não é qual é o melhor paradigma, mas para que você precisa utilizar e qual é o
> caso de uso."

Não existe **um** AI code agent -- existem paradigmas de interface, e o mesmo agente (ex: Claude
Code) pode viver em mais de um. Aprender o **conceito AI Native** por trás dos 4 -- não decorar
uma ferramenta -- é o que permite trocar de paradigma conforme a necessidade muda.

## Os 4 Paradigmas

| Paradigma | Exemplo | Força | Limitação | Use quando... |
|-----------|---------|-------|-----------|----------------|
| **IDE First** | Cursor, IndySurf | feedback visual interativo, multi-arquivo, contexto visual, vê exatamente onde a IA trabalha | tem "alguém no meio" -- lentidão, limitação de token, throttling | prioridade é **velocidade**; inspecionar/investigar código específico; múltiplos contextos em abas |
| **Terminal First** | Claude Code | customização extrema, **dash commands** não disponíveis em plugin, abordagem de engenheiro | menos rico visualmente | prioridade é **profundidade e controle**; tarefa de engenharia que exige comando específico |
| **Cloud First** | Codex, Claude Code (cloud) | container seguro na nuvem, trabalho remoto (celular, viagem), paralelismo, "agente virtual 24h" | precisa de conexão; menos controle fino em tempo real | você está **em movimento**; precisa rodar tarefas em paralelo enquanto faz outra coisa |
| **Messaging First** | OpenClaw (Slack, Teams, WhatsApp, Telegram) | acessibilidade -- não precisa saber código; democratiza delegação; workflows de automação | menos controle fino de código; superfície de segurança maior | delegar para alguém **sem conhecimento técnico**; automatizar fluxo (conteúdo, review, crawler) via mensagem |

## Combinando Paradigmas: o Plugin

> "O Cloud vive no terminal. Mas você pode adicionar um plugin dele dentro do Cursor/VS Code --
> tem o melhor dos dois mundos. Só que tem várias limitações nesse plugin."

Ex: instrutor usa Cursor como IDE, mas roda o Claude Code **dentro** dele via plugin (não usa a
IA nativa do Cursor). Ganha o look-and-feel visual do IDE First -- mas os **dash commands** do
Terminal First continuam só no terminal nativo, forçando alternar entre os dois quando precisa
deles. Combinar paradigmas é comum; escolher **um só** raramente é a resposta certa.

## Prova de Campo

> "Boris Cherny [criador do Claude Code] fala que 70-80% do pipeline dele usa Cloud First."

Mesmo quem constrói a ferramenta Terminal First usa majoritariamente Cloud First no dia a dia --
reforça que a escolha é por **caso de uso**, não por hierarquia de qualidade entre paradigmas.

## Isto Não Fica Parado

> "Há 6 meses as LLMs eram 'undergraduate'; 3 meses depois, júnior; mais 3 meses, sênior
> customizado; agora, PhD. Se extrapolarmos, o que acontece em 3-5 anos?" (Amodei)

Os 4 paradigmas de hoje "podem mudar com o tempo" -- o que não muda é a mentalidade AI Native de
escolher pelo caso de uso. Ver [Mudança de Paradigma (2026)](../concepts/mudanca-paradigma-2026.md)
e [Níveis de IA](../concepts/niveis-de-ia.md) para a curva de capacidade/maturidade por trás disso.

## O que Isto NÃO Cobre

Os 4 paradigmas são sobre **interface** (como você interage com o agente). A A4 também nomeava
"Deploy Autônomo" (CI/CD) e "Quality Gates" (Eval) como modos satélite do ecossistema -- esses
são etapas de **pipeline/validação**, não paradigmas de interface, e continuam documentados em
[Quality Gates e Score de Confiança](quality-gates-e-score-confianca.md) e
[Governança e Pilares de Produção](../concepts/governanca-e-pilares-producao.md).

## See Also

- [Framework dos 4 Pilares](framework-4-pilares.md) -- onde isto entra (Delegar/Orquestrar)
- [AI Native Engineer](../concepts/ai-native-engineer.md) -- "não é a ferramenta, é o approach"
- [Software 3.0 e o Orquestrador](../concepts/software-3-0.md)
