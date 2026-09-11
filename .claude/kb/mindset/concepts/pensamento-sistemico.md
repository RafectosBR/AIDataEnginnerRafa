# Pensamento Sistêmico (Tarefa → Sistema)

> **Purpose**: O modelo mental que troca a unidade de análise -- de "que tarefa eu executo" para
> "que sistema eu preciso entender". Primeiro dos modelos mentais do Ato 3 do manifesto (AL-6).
> **Confidence**: 0.88 -- extração fiel da aula A6 (`Pensamento Sistêmico: Como Analisar Qualquer Projeto`).
> **MCP Validated**: N/A -- ver nota em `../index.md`.

## Overview

A aula A6 abre o **Ato 3 (Os Modelos Mentais)**. O primeiro modelo mental é o pensamento
sistêmico: a mudança de olhar de **tarefa** para **sistema**.

> "Em vez de você pensar 'o que eu preciso construir', o que você tem que pensar na cabeça AI
> Native é 'qual é o sistema que eu preciso entender'."

No modo tarefa (Software 2.0), ao ouvir um problema a mente técnica já pula para a implementação:
"como faço o parsing do CSV? chamo com function ou não? qual input?". No modo sistema (Software
3.0), você primeiro entende o todo de longo prazo -- arquitetura, fluxo de dados, limites -- e
**depois** delega a execução das tarefas a agentes. É o que tira o engenheiro do "operacional
mental" e o coloca num nível estratégico. Ver também [Software 3.0](software-3-0.md).

## O Movimento: Zoom Out

> Analogia da aula: parar de olhar a imagem pixel a pixel e **dar um zoom out** para ver a
> imagem inteira.

A técnica não é aprender algo novo -- o conhecimento já está no engenheiro. É mudar o **nível de
abstração** da análise. Júnior pergunta "como eu escrevo isso?"; sênior pergunta "eu devo
escrever isso ou não?". Pensamento sistêmico é a versão AI Native disso: o valor está em avaliar
contexto, restrições e implicações **antes** de executar -- não na sintaxe.

## As Camadas de um Pipeline de Dados (o "zoom out" na prática)

Todo pipeline de dados, em qualquer tecnologia, tem as mesmas camadas:

```text
Fontes → Ingestão → Processamento → Armazenamento → Serving → Visualização
        (resumido pela aula como: inputers → transformers → storage → outputers)
```

Enxergar essas camadas primeiro (em vez de "como parseio o CSV") é o primeiro passo da análise
sistêmica em projetos de dados. Conecta-se ao modelo Inputers/Transformers/Outputers em
[Especificação de Alta Qualidade](especificacao-de-alta-qualidade.md).

## A Tecnologia Não é o Ponto de Partida

> "Você não decide mais pela tecnologia. Você é AI Native. Não importa mais. At all."

A arquitetura sai das **restrições** (budget, escala, compliance), não de uma ferramenta
escolhida antes. A tecnologia é uma caixa preta, consequência da análise -- e por isso a
arquitetura e os contratos devem ser independentes dela. O framework aplicado dessa análise está
em [Análise Sistêmica: 3 Perguntas](../patterns/analise-sistemica-3-perguntas.md).

## Por que Importa

Pensamento sistêmico é o pré-requisito da automação com agentes: só depois de entender o sistema
(restrições, interfaces, falhas) você consegue gerar a documentação estruturada que um agente
consome para analisar, validar ou desenhar o projeto no seu lugar -- "se tirando do loop". É
também a base de uma [engenharia de contexto](context-engineering.md) eficaz: o contexto certo é
o do sistema, não o da tarefa.

## Common Mistakes

### Wrong

Ouvir um stakeholder e já ir montando a solução técnica na cabeça ("como vou fazer o parsing?")
em vez de escutar as ramificações do caso de uso -- restrições, interfaces, pontos de falha.

### Correct

Ouvir para mapear o sistema. A primeira pergunta nunca é "qual tecnologia" -- é "qual o sistema
que eu preciso entender, e o que o limita".

## Related

- [Análise Sistêmica: 3 Perguntas](../patterns/analise-sistemica-3-perguntas.md) -- o framework aplicado
- [Software 3.0 e o Orquestrador](software-3-0.md) -- a virada 2.0→3.0 no eixo da atividade
- [Mindset, Meta-skills e Modelos Mentais](mindset-meta-skills.md) -- Ato 3
- [Context Engineering](context-engineering.md)
- [Especificação de Alta Qualidade](especificacao-de-alta-qualidade.md) -- Inputers/Transformers/Outputers
