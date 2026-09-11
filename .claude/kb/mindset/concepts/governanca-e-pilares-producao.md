# Governança de Dados e os Pilares de Produção (Day One)

> **Purpose**: Por que governança de dados deixou de ser opcional, e quais pilares (observabilidade,
> guardrails, memória, engenharia de contexto) precisam existir desde o primeiro dia de um sistema
> de IA em produção.
> **Confidence**: 0.90 -- conteúdo original da aula "2026 é Ano de Mudança de Paradigma", sem
> validação externa (MCP N/A).
> **MCP Validated**: N/A -- ver nota em `../index.md`.

## Overview

Governança de dados é o conjunto de práticas, políticas e processos que garantem qualidade,
segurança, conformidade, transparência e linhagem dos dados usados por um sistema de IA. Na era
da produção (ver [Mudança de Paradigma (2026)](mudanca-paradigma-2026.md)), ela se torna a
**espinha dorsal** que sustenta sistemas confiáveis -- não é mais opcional. Junto dela, quatro
pilares (observabilidade, guardrails, memória, engenharia de contexto) precisam ser implementados
desde o "Day One" do desenvolvimento, não adicionados depois que o sistema já está no ar.

## O Padrão

```markdown
## Por que Governança é a Espinha Dorsal

Permite: detectar vieses nos modelos; garantir transparência sobre decisões; rastrear a
linhagem dos dados; obter consentimento de uso (conformidade LGPD); aplicar regras de
segurança e controle de acesso.

## Os Pilares "Day One" (implementar desde o início, não depois)

1. Observabilidade -- logs e métricas detalhadas de cada decisão/ação do sistema
2. Guardrails    -- barreiras de proteção que limitam ações do agente
3. Memória        -- memória de longo prazo do sistema/agente
4. Engenharia de Contexto -- gestão do contexto fornecido ao modelo
```

## Decisão: Day One vs. Adicionar Depois

| Opção | Descrição | Risco |
|-------|-----------|-------|
| A -- Day One (recomendada) | Implementar governança, observabilidade, guardrails, memória e engenharia de contexto desde o primeiro dia de desenvolvimento | Mais investimento inicial, mas base sólida |
| B -- Adicionar depois | Focar só na funcionalidade principal e adiar esses pilares para fases posteriores | Falhas catastróficas, vieses não detectados, violações de dados, falta de conformidade, retrabalho caro |

**Critério de escolha do instrutor:** a criticidade do sistema e o risco de falhas em produção.
Adicionar esses pilares depois que o sistema já está em produção é mais caro, mais arriscado e
mais sujeito a falhas do que construí-los desde a base.

## O Mecanismo Concreto do Pilar Memória (aula A11)

> "Por padrão, sistemas agênticos são efêmeros -- não têm memória entre sessões."

A A11 (fechamento do Layer 0) dá o mecanismo prático para o pilar Memória: um arquivo tipo
**CLAUDE.md** dentro do projeto, carregado a cada sessão, guardando identidade (quem o agente é),
memória (o que já foi decidido) e preferências (estilo de resposta, formato). Sem isso, todo
contexto se perde e o usuário reconstrói tudo do zero a cada sessão. Ver o passo a passo em
[Ritual de Ativação](../patterns/ritual-de-ativacao.md).

## Guardrails Não São Desconfiança da IA (aula A9)

> "Guard Rails dão boundaries: você vai até aqui, eu aprovo aqui, você faz isso, eu faço aqui."

Reframe importante da A9: guardrail não existe para limitar a IA por desconfiança -- existe para
**definir a fronteira** entre onde a autocorreção/execução pode agir sozinha e onde exige
aprovação humana. Sem essa fronteira desenhada, ou você trava a IA em tudo (perde o ganho de
delegar) ou ela age livre demais numa área crítica (perde a segurança). Ver
[Julgamento e Responsabilidade](julgamento-e-responsabilidade.md) para o raciocínio completo por
trás de onde traçar essa linha.

## Por que Importa

Governança e os pilares Day One são o que separa um sistema de IA que "funciona no notebook" de
um sistema que sobrevive em produção com confiabilidade. Sem eles, o sistema fica exposto a
vieses não detectados, violações de privacidade, falta de rastreabilidade de decisões e
não-conformidade legal (ex: LGPD) -- riscos que só aparecem quando já é tarde e caro para corrigir.

## Citação Central

> "Graças a Deus, governança virou algo não opcional."

## Common Mistakes

### Wrong

Tratar observabilidade, guardrails, memória e engenharia de contexto como funcionalidades extras
a serem adicionadas "quando der tempo", depois que o núcleo funcional já estiver pronto.

### Correct

Planejar e implementar logs detalhados, limites de ação, memória de longo prazo e gestão de
contexto já na primeira versão do sistema -- como parte do design inicial, não como remendo
posterior. Exemplo: ao projetar um agente de atendimento ao cliente, incluir logs (observabilidade)
e limites de ação (guardrails) desde a v1.

## Related

- [Mudança de Paradigma (2026)](mudanca-paradigma-2026.md)
- [IA Falha por Dados, Não por Modelos](dados-nao-modelos.md)
- [AI Native Engineer](ai-native-engineer.md)
- [Transição POC → Produção](../patterns/transicao-poc-producao.md)
