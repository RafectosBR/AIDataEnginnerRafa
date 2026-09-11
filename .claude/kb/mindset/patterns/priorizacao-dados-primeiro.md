# Priorização em Projetos de IA (Dados-Primeiro)

> **Purpose**: Processo de 4 passos que ordena onde investir esforço num projeto de IA -- dados e
> governança antes do modelo -- aplicando a regra de que 80-90% do tempo deve ir para engenharia
> de dados.
> **MCP Validated**: N/A -- framework da aula "2026 é Ano de Mudança de Paradigma", não de uma
> tecnologia externa.

## When to Use

- Ao iniciar qualquer projeto de IA e decidir por onde começar
- Ao perceber que o time está gastando mais tempo testando modelos do que preparando dados
- Como critério de priorização de backlog entre "experimentar modelo novo" e "arrumar o dado"
- Ao revisar por que um sistema com modelo de ponta ainda performa mal (auditoria de causa raiz)

## Implementation

Processo mental/organizacional de 4 passos -- reflete o princípio
[IA Falha por Dados, Não por Modelos](../concepts/dados-nao-modelos.md).

```markdown
## Passo 1 -- Preparar os dados
Ação: identificar e priorizar coleta, limpeza, validação e "massageamento" dos dados.
Resultado esperado: um conjunto de dados de alta qualidade, pronto para uso.

## Passo 2 -- Estabelecer governança
Ação: estabelecer governança sobre os dados -- linhagem, transparência, conformidade,
consentimento.
Resultado esperado: controle e rastreabilidade total sobre os dados utilizados.

## Passo 3 -- Selecionar e testar o modelo
Ação: selecionar e testar modelos LLM com base nos dados já preparados e governados.
Resultado esperado: modelo que performa bem porque os dados sustentam o resultado.

## Passo 4 -- Construir a aplicação
Ação: construir a aplicação e a lógica de negócio em torno do modelo e dos dados.
Resultado esperado: sistema funcional e confiável.
```

Este processo reflete o princípio "IA falha por dados, não por modelos" -- a maior parte do
esforço (80-90%) deve ser direcionada aos Passos 1 e 2, não ao Passo 3.

## Configuration

| Setting | Default | Description |
|---------|---------|-------------|
| Alocação de esforço | 80-90% dados (Passos 1-2) / 10-20% modelo (Passo 3) | Não inverter esta proporção -- é o erro mais comum e mais caro em projetos de IA |
| Ordem dos passos | Sequencial (1→4) | Selecionar o modelo (Passo 3) antes de preparar os dados leva a resultados inconsistentes e difíceis de depurar |

## Example Usage

**Decisão real do princípio-fonte:**

- **Opção A:** focar na escolha do modelo LLM mais recente e poderoso.
- **Opção B (recomendada):** focar em engenharia de dados, governança e qualidade dos dados,
  investindo 80-90% do tempo do projeto aqui.
- **Critério de escolha:** "IA falha por dados, não por modelos" -- dados de baixa qualidade
  derrotam até o modelo mais avançado.

**Aplicação concreta:**

1. Antes de testar qualquer modelo novo, auditar a qualidade dos dados de entrada (Passo 1).
2. Documentar linhagem e conformidade (ex: LGPD) antes de liberar os dados para o pipeline de IA
   (Passo 2).
3. Só então comparar modelos LLM, usando os dados já preparados como base do teste (Passo 3).
4. Construir a lógica de aplicação por cima do par modelo+dados validado (Passo 4).

## See Also

- [Transição POC → Produção](transicao-poc-producao.md)
- [IA Falha por Dados, Não por Modelos](../concepts/dados-nao-modelos.md)
- [Governança e Pilares de Produção](../concepts/governanca-e-pilares-producao.md)
