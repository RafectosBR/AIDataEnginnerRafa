# Ritual de Ativação (o Checklist Prático que Fecha o Layer 0)

> **Purpose**: O processo prático que sintetiza todo o Layer 0 (Mindset) num checklist acionável
> -- sair de "curioso em IA" para praticar AI-Native de fato. Última aula do manifesto (Ato 4 /
> AL-11), ponte para o Layer 1.
> **MCP Validated**: N/A -- framework do manifesto do curso (aula A11).

## When to Use

- Ao terminar o Layer 0 (Mindset) e antes de começar o Layer 1 (Fundamentos)
- Como autoavaliação: "estou realmente pensando AI-Native ou só usando a ferramenta?"
- Ao configurar um novo ambiente de trabalho com um agente de código (Claude Code, Codex, Cursor)
- Como onboarding de alguém novo no time, para verificar se o setup mínimo está pronto

## Implementation

### Passo 1 -- Teste o antes e o depois (sinta a diferença na pele)

```markdown
SEM Spec-Driven Development ("Prompt Copy-Paste"):
  Abre um prompt, escreve algo, copia-cola a resposta. Sem spec, sem envelops, sem plano.
  Usa a IA em ~30-40% da capacidade real dela.

COM Spec-Driven Development:
  Pensa antes de promptar -> escreve um spec pequeno -> planeja -> quebra a tarefa -> implementa.
  Ver Nível 3 em vibe-coding-ao-spec-driven.md.
```

O ponto não é ler sobre a diferença -- é **rodar os dois** na mesma tarefa pequena e comparar o
resultado. "Prompt Copy-Paste" é, na prática, o mesmo que o Nível 1 (Vibe Coding Reativo) de
[Do Vibe Coding ao Spec-Driven](../concepts/vibe-coding-ao-spec-driven.md) -- a A11 só quantifica
o custo: 60-70% da capacidade do modelo fica na mesa.

### Passo 2 -- Configure memória, identidade e preferências

> "Por padrão, sistemas agênticos são efêmeros -- não têm memória entre sessões."

Sem configuração explícita, todo contexto se perde a cada sessão nova. O mecanismo é um arquivo
tipo **CLAUDE.md** dentro do projeto, carregado a cada sessão, guardando:

| Elemento | O que registra |
|----------|------------------|
| Identidade | quem o agente é, seu papel, como deve se comportar |
| Memória | o que já foi decidido/aprendido em sessões anteriores |
| Preferências | estilo de resposta, formato, nível de detalhe, ferramentas preferidas |

Isto é o mecanismo concreto por trás do pilar "Memória" já documentado em
[Governança e Pilares de Produção](../concepts/governanca-e-pilares-producao.md).

### Passo 3 -- Pesquise por conta própria (não é dado pronto)

A aula lista conceitos que o aluno deve **pesquisar ativamente**, não espera explicação
completa: **Envelops** (estruturas de contexto/restrição que envolvem a interação com o agente --
guardrails + regras de negócio + validações delimitando o escopo), PRD, orquestração de agentes,
arquiteturas agênticas, design patterns em camadas. Mesma meta-skill de
[postura ativa de exploração](../concepts/meta-skills-carreira.md) que a A10 acabou de ensinar --
aplicada aqui, de imediato.

### Passo 4 -- Checklist de Autoavaliação

```markdown
[ ] Entendo o cenário de 2026 (o paradigma real, a mudança em curso)?
[ ] Sei em qual dos 4 estágios de maturidade eu estou?
[ ] Penso antes de promptar (Spec-Driven, não Vibe Coding)?
[ ] Verifico antes de aceitar (Trust but Verify)?
[ ] Assumo a responsabilidade pelo output?
```

Cada item aponta para um arquivo já documentado neste domínio: cenário 2026 →
[Mudança de Paradigma](../concepts/mudanca-paradigma-2026.md); estágio →
[Níveis de IA](../concepts/niveis-de-ia.md); pensar antes de promptar →
[Do Vibe Coding ao Spec-Driven](../concepts/vibe-coding-ao-spec-driven.md); verificar e
responsabilidade → [Julgamento e Responsabilidade](../concepts/julgamento-e-responsabilidade.md).

### Passo 5 -- Prepare o ambiente técnico para o Layer 1

```markdown
[ ] Agente de código instalado (Claude Code de preferência; Codex/Cursor aceitos)
[ ] CLAUDE.md configurado com boas práticas
[ ] Memória habilitada
[ ] Primeiro projeto Spec-Driven feito (simples, mas que funcione)
[ ] GitHub pronto
```

## O Mercado Não Elimina Roles, Faz "Unfolding" Deles

> "Muitas, muitas roles e posições vão entrar uma dentro da outra e vão compartilhar -- mas você
> precisa de pessoas pra fazer isso."

Reforça [Julgamento e Responsabilidade](../concepts/julgamento-e-responsabilidade.md): o
julgamento humano não sai do loop -- CEO, engenheiro de dados, front-end, back-end continuam
necessários, só que os limites entre esses papéis se sobrepõem cada vez mais.

## Gap Explícito: Envelops

A própria aula não detalha "envelops" além da definição de uma frase -- é item de pesquisa
independente. Não inventar profundidade aqui; ver `../index.md` para o gap registrado.

## Por que Importa

Este é o pattern que fecha o Layer 0: transforma 11 aulas de mindset em 5 passos que cabem numa
tarde. Sem executá-lo, o conteúdo do manifesto fica teórico -- é a diferença entre entender AI
Native e praticar AI Native.

## See Also

- [Do Vibe Coding ao Spec-Driven](../concepts/vibe-coding-ao-spec-driven.md)
- [Julgamento e Responsabilidade](../concepts/julgamento-e-responsabilidade.md)
- [Governança e Pilares de Produção](../concepts/governanca-e-pilares-producao.md) -- pilar Memória
- [Meta-Skills: O Que Dura Uma Carreira Inteira](../concepts/meta-skills-carreira.md) -- postura ativa
- [Estrutura da Formação](estrutura-formacao.md) -- o que vem a seguir, Layer 1
