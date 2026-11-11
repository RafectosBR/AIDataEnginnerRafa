# Não-Determinismo e Amostragem

> **Purpose**: O estágio 6 da [Engrenagem Invisível](engrenagem-invisivel-8-estagios.md) --
> por que a mesma entrada não garante a mesma saída, os três fatores que causam isso, e os dials
> (temperatura, Top-K, Top-P) que controlam a curva de probabilidade na geração de cada token.
> **Confidence**: 0.90 -- aula A7 "O Painel de Controle: Dominando a Geração".
> **MCP Validated**: N/A -- ver nota em `../index.md`.

## LLMs Não São Determinísticos -- Por Design

> "Isso não é bug, é feature."

A mesma entrada (mesmo prompt, mesmo modelo, mesmos parâmetros) não garante a mesma saída. A
geração é estatística: a cada token, o modelo roda um "sorteio" probabilístico condicionado a
todos os tokens anteriores. Três fatores independentes causam essa variação:

```markdown
1. AMOSTRAGEM (SAMPLING) -- o modelo escolhe o próximo token por SORTEIO probabilístico, não
   pelo mais provável. Se as probabilidades são azul=60%, claro=20%, lindo=12%, cinco sorteios
   da mesma curva produzem cinco saídas diferentes.

2. PARALELISMO EM GPU -- soma de floats em GPU não é associativa: (A+B)+C != A+(B+C). A ordem
   de soma depende de como o dado entra na GPU e não é sempre a mesma -- o arredondamento
   cascateia. Isso é imutável a nível de hardware; nem seed fixa resolve.

3. DYNAMIC BATCHING -- OpenAI e Anthropic agrupam requests em lote conforme chegam. A mesma
   pergunta pode ser processada junto de outras sete, em ordem de compute diferente a cada
   chamada -- fora do controle do desenvolvedor.
```

## Temperatura: o Dial Mais Importante

Rechapa a curva de distribuição de probabilidade -- mais "achatada" (mais opções competitivas) à
medida que sobe.

| Temperatura | Efeito | Exemplo ("a capital do Brasil é...") |
|---|---|---|
| 0 | Determinístico | "A capital do Brasil é Brasília." |
| 0,5 | Pouca variação | "...Brasília, fundada em 1960." |
| 0,7 (padrão OpenAI) | Variação moderada | -- |
| 1,0 | Criativo | "...Brasília, projetada por Niemeyer, símbolo modernista." |
| 1,5-2,0 | Caos criativo | "...o manifesto de concreto rasgando o cerrado." |

## Top-K vs Top-P: Como Limitar as Opções

| | Top-K | Top-P (Nucleus Sampling) |
|---|---|---|
| Mecanismo | Corte por ranking -- sempre mantém os K tokens mais prováveis | Mantém tokens até somar P% de probabilidade total |
| Reage à forma da curva | Não -- ignora se é pontiaguda ou chata | Sim -- 1 token se há vencedor claro, vários se a curva é chata |
| Padrão da indústria | Menos usado isoladamente | **Sim** -- OpenAI e Anthropic usam Top-P 0,9 como default |

> "Saber por que o Top-P ganha em curvas chatadas te coloca acima da maioria dos desenvolvedores."

## Determinismo é Aspiração, Não Garantia

Guardrails, regras, evals, test-driven/spec-driven development aproximam o resultado do
esperado -- mas não eliminam a variação de base. **Implicação prática para testes**: comparar
saídas byte-a-byte ou com match de string literal vai gerar falsos positivos em evals.
Projetar **tolerância semântica**, não exatidão sintática.

## Common Mistakes

### Wrong

Assumir que LLM é uma função matemática pura (mesma entrada = mesma saída); escrever testes que
comparam a saída do modelo byte-a-byte ou por igualdade de string.

### Correct

Tratar variabilidade como característica de sistema (não bug); testar com avaliação semântica
(evals, LLM-as-judge, regras de validação de schema) em vez de comparação exata.

## Related

- [Engrenagem Invisível: os 8 Estágios](engrenagem-invisivel-8-estagios.md) -- este é o
  estágio 6 (Geração / Configuração de Saída)
- [Parâmetros de Geração: Cheat Sheet](../patterns/parametros-de-geracao-cheat-sheet.md) --
  valores recomendados por caso de uso, Max Tokens, penalties e modos de saída
- [Self-Attention e Multi-Head Attention](self-attention-e-multi-head.md) -- o estágio 4, cujo
  paralelismo em GPU é a mesma razão da não-associatividade de floats citada aqui
