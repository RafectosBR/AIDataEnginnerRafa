# IA Falha por Dados, Não por Modelos

> **Purpose**: Princípio central que redireciona o esforço de engenharia -- da escolha do modelo
> LLM mais avançado para a qualidade, preparação e governança dos dados.
> **Confidence**: 0.90 -- conteúdo original da aula "2026 é Ano de Mudança de Paradigma", sem
> validação externa (MCP N/A).
> **MCP Validated**: N/A -- ver nota em `../index.md`.

## Overview

As limitações e falhas em sistemas de IA geralmente não vêm do modelo em si (a escolha do LLM),
mas da qualidade, preparação, governança e contexto dos dados fornecidos a ele. Modelos são
gerais; dados precisam ser preparados e "massageados" para o contexto específico de cada
aplicação. Este princípio reorienta o foco de desenvolvimento: em vez de procurar o modelo mais
avançado, o esforço principal deve ir para engenharia de dados -- limpeza, validação, qualidade,
governança, linhagem e observabilidade.

## O Padrão

```markdown
## Decisão: Modelo mais avançado vs. Engenharia de dados

Opção A -- Focar na escolha do modelo LLM mais recente e poderoso.
Opção B -- Focar em engenharia de dados, governança e qualidade dos dados. [RECOMENDADA]

Critério de escolha: "IA falha por dados, não por modelos." Se os dados forem de baixa
qualidade, mal preparados e sem governança, até o modelo mais avançado falhará.

Alocação de esforço recomendada:
- 80-90% do tempo -> engenharia de dados (limpeza, validação, "massageamento", qualidade,
  governança, linhagem, observabilidade)
- 10-20% do tempo -> seleção e teste do modelo LLM
```

## Por que Importa

Este princípio evita o erro mais comum e mais caro em projetos de IA: gastar o orçamento e o
tempo do time testando modelos diferentes enquanto os dados permanecem desorganizados e não
validados. Um modelo de ponta com dados ruins produz resultados inconsistentes e difíceis de
depurar -- e a causa raiz raramente é o modelo. Investir em dados primeiro resolve a maioria dos
problemas de qualidade antes mesmo de a escolha do modelo entrar em jogo.

## Citação Central

> "IA falha por dados. Não por modelos. Cara isso é tão verdade."

## Common Mistakes

### Wrong

Gastar muito tempo e esforço escolhendo o modelo LLM mais avançado, negligenciando a preparação e
governança dos dados. Isso acontece porque mídia e marketing destacam novos modelos como "a
solução para tudo", e porque engenharia de dados é vista como tarefa menos glamorosa. Sintomas:
maior parte do orçamento em experimentos com novos modelos enquanto os dados seguem
desorganizados; desempenho inconsistente mesmo com modelo de ponta; dificuldade em rastrear a
origem de erros ou vieses.

### Correct

Investir pesadamente em um pipeline de dados robusto -- qualidade, governança, linhagem,
observabilidade -- e só então escolher o modelo com base nos dados já preparados, nunca o
contrário.

## Exemplos de Aplicação

- Ao construir um sistema de recomendação, priorizar a limpeza e enriquecimento do histórico do
  usuário em vez de testar o modelo LLM mais recente.
- Ao desenvolver um assistente de diagnóstico médico, garantir que os prontuários estejam
  padronizados, completos e com consentimento de uso antes de alimentar o modelo.

## Related

- [Mudança de Paradigma (2026)](mudanca-paradigma-2026.md)
- [Governança e Pilares de Produção](governanca-e-pilares-producao.md)
- [Priorização Dados-Primeiro](../patterns/priorizacao-dados-primeiro.md)
