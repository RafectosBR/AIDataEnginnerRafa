# Quality Gates e Score de Confiança (evolução da revisão)

> **Purpose**: Processo de maturidade para a etapa **Revisar / Verificar** -- de "humano revisa
> tudo" a "score de confiança decide se precisa de humano". Resolve parcialmente as perguntas em
> aberto das aulas A3/A4 sobre quality gates e evals.
> **MCP Validated**: N/A -- framework do manifesto do curso (aula A5).

## When to Use

- Quando a revisão de código/output vira gargalo (muitos PRs pequenos e repetitivos)
- Ao desenhar o pilar **Verificar** de um sistema agêntico que precisa escalar
- Para decidir *quando* o humano precisa estar no loop e quando não precisa
- Quando o time já tem histórico suficiente para confiar em partes do processo

Não usar quando: o código é de sensibilidade extrema (qualquer erro tem custo altíssimo), a
revisão automatizada ainda não é confiável no domínio, ou o time não tem maturidade para definir
e confiar nos scores.

## Implementation

Processo mental/organizacional -- uma escada. Cada degrau só é seguro depois que o anterior
provou confiança.

```markdown
## Degrau 1 -- Revisão 100% humana
Você revisa todos os PRs. Seguro, lento, não escala.

## Degrau 2 -- Um agente revisa
Um agente (Claude Code, CodeRabbit) faz a revisão inicial; humano ainda supervisiona.

## Degrau 3 -- Dual review
Dois agentes revisam em paralelo (ex: CodeRabbit + Claude Code). Aumenta cobertura e
confiabilidade -- os dois raramente erram no mesmo ponto.

## Degrau 4 -- Quality gates + score de confiança
Além do dual review: split checks, quality gates de teste, e um SCORE de confiança
calculado a partir de tudo que passou. O humano aprova e o histórico alimenta o score.

## Degrau 5 -- Delegação da decisão pelo score
Regra explícita: "se o score de confiança > 90%, deixa passar. Se for menor, para."
Tickets P0 (mudanças de poucas linhas, já feitas muitas vezes, agentes já entenderam o
padrão) passam sozinhos. O humano só revisa os casos de baixa confiança.
```

## O Ponto-Chave: o Score É a Prova de que os Gates Rodaram

> "Você não está simplesmente falando 'ah, tá fazendo tudo'. Você adicionou quality gates,
> adicionou scores em inteligência."

O score não é um palpite -- ele resume "este PR passou por cada quality gate". Por isso pode ser
usado como critério de decisão automática: um score alto significa que dual review, testes e
checks concordaram.

## Regra de Decisão

| Score de confiança | Ação |
|--------------------|------|
| > 90% **e** mudança de baixo risco (P0) | Aprova automaticamente -- humano fora do loop |
| Abaixo do limiar | Para -- revisão humana obrigatória |
| Qualquer mudança crítica/arquitetural | Humano no loop independentemente do score |

O limiar (90% no exemplo da aula) é uma escolha do time, calibrada pela tolerância a risco e pelo
histórico acumulado.

## Evals São Mentalidade, Não Ferramenta (aula A9)

> "Evals não são ferramentas, são mentalidade... sem eles, você está deployando no escuro."

A A9 reforça o princípio por trás desta escada: nenhuma saída de IA vai para produção sem
validação sistêmica -- "são todos os testes do mundo para IA". A escada acima é justamente essa
mentalidade materializada em processo. Ver
[Julgamento e Responsabilidade](../concepts/julgamento-e-responsabilidade.md) para o raciocínio
completo (o "Porquê" e o "Quando" do julgamento humano por trás de cada gate).

## Por que Importa

Materializa a promessa do Estágio 4 / Transcender ([Níveis de IA](../concepts/niveis-de-ia.md)):
o humano se remove das tarefas repetitivas de baixo risco sem abrir mão da responsabilidade --
porque a decisão de "precisa de mim?" também é automatizada, com base em evidência (o score), não
em fé. É o par prático do princípio **Trust but Verify** (ver
[Pilares Primitivos](../concepts/pilares-primitivos.md)): a verificação continua acontecendo, só
que a maior parte dela é feita por gates e agentes.

## Resolve (parcialmente) perguntas em aberto

- **Aula A4** -- "como implementar um quality gate / pre-flash": é o Degrau 4 (checks + score).
- **Aula A4** -- "quais evals adicionar para embrulhar a solução": split checks, quality gates de
  teste, dual review -- os componentes que alimentam o score.
- **Aula A3** -- os "scores de confiança" mencionados de passagem: aqui ganham um processo.

Continua em aberto: **como o score é calculado** (fórmula, pesos, o que cada gate contribui) --
a aula dá o conceito e o uso, não o cálculo.

## See Also

- [Pilares Primitivos](../concepts/pilares-primitivos.md) -- Trust but Verify, o pilar Verificar
- [Framework dos 4 Pilares](framework-4-pilares.md) -- a etapa Revisar dentro do processo mental
- [Níveis de IA](../concepts/niveis-de-ia.md) -- Estágio 4 (sair do loop)
- [Automação Overnight](automacao-overnight.md) -- outro processo do Estágio 4
