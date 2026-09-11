# Especificação de Alta Qualidade

> **Purpose**: Concretiza o pilar **Especificar** -- as técnicas que transformam um LLM
> não-determinístico num executor confiável: Ground Truth, Don'ts > Dos, e o foco em input/output.
> **Confidence**: 0.90 -- conteúdo original do manifesto do curso (aula A4), sem validação externa (MCP N/A).
> **MCP Validated**: N/A -- ver nota em `../index.md`.

## Overview

A aula `A4 -- A Nova Identidade` estabelece a especificação como o **coração** do trabalho com IA:
"a qualidade do output é a qualidade do spec". Uma spec vaga produz resultado ruim
independentemente da ferramenta ou do modelo. Especificar bem não é escrever um comando -- é
montar um contrato detalhado: resultado final esperado, regras de negócio, fontes de dados,
tratamentos, restrições e saídas. É a principal alavanca para tornar um processo não-determinístico
mais determinístico. Isto ocupa a maior fatia do tempo do AI Native Engineer -- os 80% da
Pirâmide Invertida (ver [Framework dos 4 Pilares](../patterns/framework-4-pilares.md)).

## O Padrão

```markdown
## Anatomia de uma spec de alta qualidade

1. GROUND TRUTH   -- o resultado final, inequívoco ("a equação tem que dar 10")
2. DOs            -- o que fazer: fontes, formato, transformações, destino, otimizações
3. DON'Ts         -- o que NÃO fazer: restrições, tabelas proibidas, libs vetadas
4. REGRAS         -- regras de negócio e critérios de aceite
5. GUARDRAILS     -- limites de segurança e escopo da execução
```

### Exemplo -- comando vago vs. spec detalhada (pipeline Spark)

```text
VAGO:      "cria um pipeline de spark"

SPEC:      "cria um pipeline de spark que lê Parquet do S3 particionado por data,
            deduplica por id, grava em Delta Lake com z-order por <coluna>;
            NÃO altere tabelas de produção; use Claude Code no terminal com o MCP do Databricks"
```

O segundo transmite formato, partição, deduplicação, destino, otimização, restrição e paradigma
de execução -- e por isso gera código utilizável na primeira iteração.

## Ground Truth (dar o destino, a IA faz engenharia reversa)

> "Inputs iguais geram resultados iguais? Não necessariamente. Mas se eu tenho um resultado igual
> -- ex: 10 -- eu posso pedir para construir o caminho para chegar lá."

Você raramente controla *como* o LLM chega a um resultado. Mas se define com clareza o **resultado
final** e dá detalhes suficientes, o modelo trabalha "de trás para frente" para construir o
pipeline/solução que produz exatamente aquele resultado. Isso troca uma busca aberta por uma
otimização para um alvo conhecido.

## Don'ts > Dos

> Princípio do instrutor: "as LLMs se comportam ainda melhor com os don'ts do que com os dos."

Restrições explícitas ("NÃO altere tabelas de produção", "NÃO use a biblioteca XYZ") funcionam
como filtro: reduzem a superfície de erro guiando o modelo para longe de caminhos perigosos.
Definir um perímetro seguro é mais eficaz do que só listar opções. Os don'ts são a forma mais
barata de adicionar guardrail à especificação.

> Aula A6: "os 'don'ts' vão fazer com que você coloque inteligência em cima do seu processo."
> Os don'ts da spec saem do **Passo Zero** -- o levantamento de restrições (budget, escala,
> compliance) da [Análise Sistêmica de 3 perguntas](../patterns/analise-sistemica-3-perguntas.md).
>
> Aula A7: parte do "detalhe > genérico" é usar o **vocabulário preciso** -- nomear o padrão
> (`routing`, `reflection`, `CQRS`) faz o narrowing no modelo. Ver
> [A Linguagem dos Padrões](linguagem-dos-padroes.md).

## Inputers / Transformers / Outputers

Modelo mental para separar o que importa ao negócio do que é detalhe de implementação:

| Camada | O que é | Importa para o C-level? |
|--------|---------|--------------------------|
| **Inputer** | As entradas de dados | Sim -- precisa estar bem definido |
| **Transformer** | O processamento no meio (a lógica) | Não -- é "black magic"; a tecnologia usada (Rust, Python, Snowflake, Databricks) é secundária |
| **Outputer** | A saída entregue ao usuário/liderança | Sim -- é onde o valor aparece (ROI, velocidade, informação ao alcance) |

> "O que importa pro seu C-level, se você escreveu em Go, Rust, Python? Importa o quanto de
> economia você traz, o quão rápido e eficiente você é."

Para o AI Native Engineer isso reforça: gaste o esforço definindo bem o **input** e alinhando o
**output** ao negócio -- o transformer (que a IA vai executar) é o que menos precisa da sua atenção.

## A Lei do Input = Output (aula A5)

A aula `A5 -- O Processo Mental` enuncia a mesma ideia na forma mais crua:

> "A qualidade do input está literalmente 100% vinculada à qualidade do output."

E retoma o mito da imprevisibilidade:

> "LLM é imprevisível? Sim -- porque **você** é imprevisível."

Se não há processo, guardrails, constraints, validações e evals na entrada, não há como esperar
determinismo na saída. A imprevisibilidade não é uma propriedade do modelo -- é o reflexo de um
input e de um processo mental ausentes. Corolário prático: no modo reativo, o resultado passa a
depender do seu humor e do seu cansaço do dia. A spec é o que remove o "mood" da equação. Ver
[Do Vibe Coding ao Spec-Driven](vibe-coding-ao-spec-driven.md) para os três níveis de
intencionalidade e o exemplo do mesmo bug resolvido em cada um.

## Por que Importa

Sem especificação de alta qualidade, os passos seguintes do ciclo (delegar, orquestrar,
verificar) herdam a ambiguidade e produzem retrabalho. Com ela, a execução vira commodity: os
agentes entregam código alinhado ao negócio na primeira tentativa, e o tempo de verificação cai.
É a diferença entre a IA ser uma ferramenta imprevisível e ser um executor confiável.

## Common Mistakes

### Wrong

Escrever specs vagas ("cria um pipeline", "faz um relatório") por falta de disciplina ou por
acreditar que a IA "adivinha" a intenção. Sintoma: o código funciona mas não atende ao negócio,
tem falhas de lógica/segurança, ou exige muitas iterações manuais de ajuste fino.

### Correct

Tratar a spec como o artefato mais importante do processo -- um contrato com Ground Truth, Dos,
Don'ts, regras e guardrails explícitos. O tempo investido aqui retorna multiplicado na qualidade
do output e na redução de iterações.

## Related

- [Pilares Primitivos](pilares-primitivos.md) -- o pilar Especificar
- [AI Native Engineer](ai-native-engineer.md)
- [Governança e Pilares de Produção](governanca-e-pilares-producao.md) -- guardrails Day One
- [Framework dos 4 Pilares](../patterns/framework-4-pilares.md) -- a Pirâmide Invertida 80/15/5
