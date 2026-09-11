# Estrutura da Formação (4 Camadas + Processo de 3 Fases)

> **Purpose**: Estrutura de progressão da formação AI Native Engineer -- 4 camadas
> (Mindset → Fundamentos → Workshops → Bootcamps) e o processo de 3 fases dentro delas
> (Aprender → Dominar → Construir), com o princípio de não pular etapas.
> **MCP Validated**: N/A -- estrutura do curso, não de uma tecnologia externa.

## When to Use

- Ao planejar por onde começar a jornada de aprendizado da formação AI Native Engineer
- Ao decidir se é seguro pular direto para um workshop/bootcamp sem passar pelo mindset
- Ao sentir dificuldade num projeto avançado e precisar diagnosticar qual camada revisitar
- Como template geral para estruturar *qualquer* jornada de aprendizado técnico progressivo
  (portável -- não é exclusivo desta formação)

## Implementation

### As 4 Camadas (progressão obrigatória, em ordem)

```markdown
Camada 1 -- Mindset
  Ação: Assistir ao Módulo de Manifesto.
  Resultado esperado: Internalizar o mindset correto, entender a mudança de paradigma
  (Software 2.0 → 3.0) e a nova identidade de AI Native Engineer.

Camada 2 -- Fundamentos
  Ação: Estudar a teoria e os conceitos comuns a todas as áreas de IA -- tokens, agentes,
  multiagentes, ferramentas.
  Resultado esperado: Base conceitual compartilhada, independente da área de atuação.

Camada 3 -- Workshops
  Ação: Aplicar os fundamentos na prática, com exercícios guiados e as tecnologias principais,
  em ambiente preparado, com código disponível (open source).
  Resultado esperado: Proficiência técnica aplicada, capacidade de usar as ferramentas em
  situações guiadas.

Camada 4 -- Bootcamps
  Ação: Construir soluções completas de forma autônoma, orquestrando múltiplas tecnologias,
  fim a fim.
  Resultado esperado: Domínio do processo completo -- projetos prontos para produção.
```

### Duração e Numeração Oficial das Camadas

Confirmado por slide oficial do curso ("As 4 Layers", diagrama de círculos concêntricos com
Mindset no centro -- fonte: print enviado pelo usuário, complementando `transcript.json`, que só
mencionava "mais de 70 horas" no total sem detalhar por camada):

| Camada | Nome no slide | Layer # | Duração aprox. |
|--------|---------------|---------|------------------|
| Mindset | MindSet | (centro -- corresponde ao `l0` de `learning/README.md`) | ~1h |
| Fundamentos | Foundations | Layer 1 | ~20h |
| Workshops | Workshops | Layer 2 | ~25h |
| Bootcamps | Bootcamps | Layer 3 -- termina em "Deploy em Produção" | ~20h |

Isso confirma a numeração `l0`/`l1`/`l2`/`l3` já usada em `learning/README.md` para as pastas de
proveniência das aulas. **Não confundir com os "4 Estágios de Níveis de IA"** (ver
[Níveis de IA](../concepts/niveis-de-ia.md)) -- são dois frameworks distintos da aula: um descreve
a estrutura da formação (estas camadas), o outro descreve a proficiência que o aluno atinge
(níveis 1-4), que continua sem detalhamento na fonte.

### Estrutura Narrativa Interna do Módulo Mindset (Os 4 Atos)

Confirmado por slide oficial do curso ("A Estrutura Narrativa -- Os 4 Atos do Manifesto"). Isso é
um terceiro framework, diferente dos dois acima -- descreve como as aulas *dentro* da camada
Mindset (Layer 0/`l0`) estão organizadas, numeradas `AL-0` a `AL-11`:

| Ato | Nome | Foco | Aulas |
|-----|------|------|-------|
| Ato 1 | O Chamado | Cenário, urgência e o mapa da jornada | AL-0 a AL-3 |
| Ato 2 | A Nova Identidade | Quem é o AI-Native e como ele pensa | AL-4 a AL-5 |
| Ato 3 | Os Modelos Mentais | Frameworks de análise e decisão | AL-6 a AL-9 |
| Ato 4 | A Ativação | Meta-skills, setup e primeiro passo | AL-10 a AL-11 |

A aula processada nesta pasta ("Overview do Módulo") corresponde a `AL-0`, dentro do **Ato 1 --
O Chamado** -- condiz com seu conteúdo (cenário/urgência do Software 3.0 + mapa da jornada de 4
camadas). O Ato 3 confirma a *posição* da "aula de modelos mentais" mencionada no
`transcript.json` original ("aula seis a nove") -- o *conteúdo* específico dela continua em aberto
(ver `index.md` > Gaps).

**Não confundir os três frameworks "de 4" desta formação:**
1. **4 Layers** (acima nesta página) -- estrutura macro de toda a formação (Mindset → Fundamentos → Workshops → Bootcamps)
2. **4 Atos do Manifesto** (esta seção) -- estrutura narrativa interna só da camada Mindset (AL-0 a AL-11)
3. **4 Estágios de Níveis de IA** (ver [Níveis de IA](../concepts/niveis-de-ia.md)) -- proficiência do aluno, ainda `[REVISAR]`

### O Processo de 3 Fases (aplicado dentro/através das camadas)

```markdown
Fase 1 -- Aprender
  Consumir o conteúdo do manifesto e dos fundamentos para adquirir base teórica/conceitual.
  Resultado: entendimento dos conceitos, teoria e mindset correto.

Fase 2 -- Dominar
  Prática guiada nos workshops, exercitando tecnologias específicas em ambiente controlado.
  Resultado: proficiência técnica, capacidade de aplicar conceitos em situações guiadas.

Fase 3 -- Construir
  Nos bootcamps, construir soluções reais de forma autônoma, aplicando todo o conhecimento
  em projetos de ponta a ponta.
  Resultado: capacidade de "construir qualquer solução, de qualquer tecnologia, de qualquer
  forma", com projetos prontos para produção.
```

> **Observação do instrutor:** "a parte de aprender, dominar e construir, ela é uma evolução
> progressiva de camadas que você precisa passar. Então, não escape nenhuma aula."

**Nome oficial confirmado pela aula A10: Framework ADC** (Aprender-Dominar-Construir). A10 conta
os "layers" a partir dos Fundamentos (Layer 1 = Fundamentos, Layer 2 = Workshops, Layer 3 =
Bootcamp) -- sem numerar o Mindset, que é o que este KB chama de Camada 1 / Layer Zero e precede
o ADC. Ver [Meta-Skills](../concepts/meta-skills-carreira.md) para o contexto completo da A10.

## A Analogia das Camadas

O instrutor compara a estrutura a um edifício de quatro camadas: assim como não se constrói um
prédio pelo telhado, não se deve pular o mindset para ir direto a workshops/bootcamps. Cada
camada é construída sobre a anterior -- o mindset é a fundação que sustenta o peso das camadas
superiores. A especialização (bootcamps) só é eficaz se sustentada por fundamentos e mentalidade
sólidos.

## Decisão: Por Onde Começar

| Opção | Descrição | Recomendação do instrutor |
|-------|-----------|----------------------------|
| Começar pelos Workshops/Bootcamps | Aprender fazendo, praticando ferramentas e linguagens direto | Não recomendado -- ensina "o processo", mas não "a forma de ver a IA" |
| Começar pelo Mindset (manifesto) | Absorver a filosofia, a forma de pensar e os modelos mentais antes de colocar a mão na massa | **Recomendado** -- "isso vai mudar a forma como você aproveita todo o resto do conteúdo" |

## Example Usage

**Situação 1 -- aluno curioso sem direção clara:** o módulo de manifesto oferece um mindset novo
e um mapa de navegação (Mindset → Fundamentos → Workshops → Bootcamps) do estado de curiosidade
até a proficiência como AI Native Engineer, capaz de construir soluções enterprise.

**Situação 2 -- engenheiro sentindo que vai ficar obsoleto:** a formação é apresentada como
jornada completa e progressiva, com roteiro claro do "AI curious" ao domínio, cobrindo desde o
mindset até a construção de soluções em produção.

**Escala prometida:** mais de 70 horas de conteúdo, mais de 10 projetos levados a produção fim a
fim ao longo da jornada, incluindo um "agente de acompanhamento" personalizado para o aluno
durante todo o processo.

## Common Pitfalls

| Don't | Do |
|-------|-----|
| Pular direto para Workshops/Bootcamps achando que teoria é dispensável | Passar pelo Mindset primeiro -- ele é a fundação, não um "extra" |
| Achar que entender a teoria (Mindset + Fundamentos) dispensa a prática guiada | Completar Workshops antes de tentar projetos autônomos em Bootcamps -- por arrogância intelectual ou pressa, pular etapas deixa a solução final frágil e não escalável |
| Tentar "forçar a barra" num bootcamp sem base | Revisitar Workshops/Fundamentos para preencher lacunas quando sentir dificuldade |
| Aplicar esta estrutura fora de ordem em qualquer projeto de aprendizado | Tratar o princípio "camadas não pulam etapas" como reaplicável a qualquer jornada técnica progressiva |

## See Also

- [Níveis de IA](../concepts/niveis-de-ia.md)
- [Mindset, Meta-skills e Modelos Mentais](../concepts/mindset-meta-skills.md)
- [Framework dos 4 Pilares](framework-4-pilares.md)
