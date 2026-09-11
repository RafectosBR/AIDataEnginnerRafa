# Transição de Projeto de IA: Da Experimentação à Produção

> **Purpose**: Processo de 5 passos para levar um projeto de IA do estágio de POC/laboratório até
> a operação em produção, 24/7, com governança e monitoramento.
> **MCP Validated**: N/A -- framework da aula "2026 é Ano de Mudança de Paradigma", não de uma
> tecnologia externa.

## When to Use

- Quando um produto ou solução de IA já provou seu valor em POC/experimentação e precisa ser
  integrado ao negócio principal, operando em escala e com alta confiabilidade
- Quando a liderança reconhece que um projeto de IA "lateral" se tornou core business
- Ao planejar a saída do estágio de notebook/laboratório para um sistema com SLA real
- **Não aplicar** quando o objetivo ainda é validar rapidamente uma ideia/conceito em ambiente
  isolado -- nesse estágio, experimentação em lab/notebook continua sendo o correto

## Implementation

Processo mental/organizacional de 5 passos -- não é código, é uma sequência de decisões e
mudanças de mindset que precedem qualquer escalonamento técnico.

```markdown
## Passo 1 -- Experimentação inicial
Ação: validar a ideia e o potencial da IA em POC, laboratório, notebooks.
Resultado esperado: um MVP funcional ou um conceito provado.

## Passo 2 -- Reconhecimento de core business
Ação: reconhecer que a IA se tornou componente central do negócio, não mais projeto lateral.
Resultado esperado: mudança de prioridade e investimento da empresa para a solução de IA.

## Passo 3 -- Mudança de mindset (o passo mais crítico)
Ação: adotar a mentalidade "AI Native" -- focar em produção, escalabilidade e governança em vez
de apenas experimentação.
Resultado esperado: adoção de princípios de engenharia de software e dados mais rigorosos.

## Passo 4 -- Implementação dos pilares "Day One"
Ação: implementar observabilidade, guardrails, memória, engenharia de contexto e governança de
dados robusta.
Resultado esperado: sistema preparado para produção, com monitoramento e controles de segurança
desde o início.

## Passo 5 -- Escalonamento para operação 24/7
Ação: escalar a solução para operação contínua, com equipes dedicadas, SLAs e monitoramento
contínuo.
Resultado esperado: sistema de IA em produção, entregando valor ao negócio com alta
confiabilidade.
```

O passo 3 é o mais crítico -- representa a mudança de paradigma em si. Os passos 4 e 5 ficam
muito mais fáceis se governança e pilares Day One forem implementados desde o início, em vez de
retrofitados depois.

## Configuration

| Setting | Default | Description |
|---------|---------|-------------|
| Ordem dos passos | Sequencial (1→5) | Não pular o Passo 3 (mudança de mindset) -- é o que garante que os Passos 4-5 sejam bem-sucedidos |
| Momento de aplicar | Após POC provado | Não aplicar a projetos ainda em fase de exploração/descoberta pura |

## Example Usage

**Situação:** uma empresa desenvolve um produto com IA focado em experimentação e testes locais,
sem considerar escalabilidade, governança ou monitoramento para produção.

**Aplicação do processo:** mudança de mentalidade para AI Native Engineering -- em vez de só
testar, pensar em como escalar para operação completa (times/"fleets de agents"), implementar
monitoramento, circuit breakers e SLAs desde o início (Day One), e focar em governança e
qualidade de dados em vez de apenas no modelo.

## See Also

- [Priorização Dados-Primeiro](priorizacao-dados-primeiro.md)
- [Mudança de Paradigma (2026)](../concepts/mudanca-paradigma-2026.md)
- [Governança e Pilares de Produção](../concepts/governanca-e-pilares-producao.md)
- [Framework dos 4 Pilares](framework-4-pilares.md)
