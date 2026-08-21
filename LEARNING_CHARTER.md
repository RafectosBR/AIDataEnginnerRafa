# Contrato de Aprendizado — AIDataEnginner

> Este documento define por que este projeto existe e como ele deve ser usado em toda sessão futura.
> Qualquer agente (ou eu, Claude) trabalhando aqui deve ler isto antes de decidir "onde" um novo
> conteúdo de aula vai morar.

---

## Propósito Duplo

**1. Canvas de prática** — este repositório é onde o conteúdo dos 26 módulos da Formação AI Data
Engineer (Layer 1 Foundations, Layer 2 Application, Layer 3 Integration) vira código, KB e templates
que eu de fato uso, não só anotações passivas.

**2. Fábrica de templates portáteis** — tudo que for *metodologia reaplicável* (ex: Spec-Driven
Development, um padrão de avaliação, um workflow de agente) deve nascer aqui já pronto para ser
copiado para outros projetos no trabalho, sem precisar reexplicar o contexto da formação.

Todo artefato criado aqui deve responder: **"isso é conhecimento específico do ShopAgent, ou é
reaplicável em qualquer projeto meu?"** Essa resposta decide onde ele vai (ver [Regras de
Classificação](#regras-de-classificação) abaixo).

---

## Fluxo de Ingestão de Aulas

```
1. CAPTURA        → você assiste a aula e roda a transcrição pelo prompt
                     "Estruturador de Transcrições - Deepseek.md" (gera JSON estruturado)
                   → você me envia o JSON (+ imagens de slides, se relevante)

2. CLASSIFICAÇÃO  → eu leio o campo `dominio_principal` e `metadados` do JSON e decido:
                     KB (conceito/padrão técnico) vs. Template Portátil (metodologia/processo)
                     — ou ambos, quando a aula tiver as duas coisas

3. CONSTRUÇÃO     → Regra atual (decidida em 2026-08-20): **todo `dominio_principal` vira um
                     domínio de KB** em `.claude/kb/<dominio>/` (index.md, quick-reference.md,
                     concepts/, patterns/), seguindo o padrão já existente no projeto (17
                     domínios do ShopAgent são o exemplo vivo). Extração de Skill/template
                     portátil (`.claude/skills/<nome>/SKILL.md` ou `spec/<nome>/01-brainstorm.md
                     → 05-ship.md`) só acontece depois, como passo explícito — não é decisão
                     automática por aula. Ver [Regras de Classificação](#regras-de-classificação).

4. VALIDAÇÃO       → aplicamos o novo conceito/template em algo concreto deste projeto
                     (ex: a aula de SDD gera um template, e testamos o template reconstruindo
                     uma feature pequena do ShopAgent com ele)

5. PROMOÇÃO        → se validado e for do tipo "reaplicável", marco o artefato como
                     `portable: true` no registro (ver abaixo) — sinal verde para você levar
                     esse Skill/pattern para um projeto de trabalho sem adaptação
```

**O que eu preciso de você a cada aula:**
- O JSON gerado pelo prompt Deepseek (cole ou anexe o arquivo)
- Opcionalmente: prints dos slides que tenham diagramas/arquitetura que valha preservar visualmente
- Uma frase sua dizendo o objetivo: "quero KB", "quero um template" ou "não sei, decide você"

---

## Onde as coisas moram

```
learning/                        # Registro bruto de cada aula processada (rastreabilidade)
  <layer>-<modulo-slug>/
    transcript.json               # saída bruta do Estruturador de Transcrições
    images/                       # slides relevantes, se houver
    output.md                     # o que foi gerado a partir dela (KB domain? Skill? ambos?) + link

.claude/kb/<dominio>/             # Conhecimento estruturado (conceitos + padrões técnicos)
  index.md, quick-reference.md, concepts/, patterns/

.claude/skills/<nome>/            # Templates/metodologias portáteis, invocáveis via /nome
  SKILL.md

spec/<nome>/                      # Sequências estilo AgentSpec (Brainstorm→Define→Design→Build→Ship)
  01-brainstorm.md ... 05-ship.md
```

## Regras de Classificação

| Se a aula é sobre... | Vira... | Exemplo |
|---|---|---|
| Um conceito técnico específico de uma ferramenta (ex: "Context Window & Retrieval Strategies") | Domínio de KB | `.claude/kb/context-engineering/` |
| Um processo/metodologia reaplicável em qualquer projeto (ex: "Spec-Driven Development") | Skill portátil | `.claude/skills/spec-driven-dev/` |
| Um framework a ser praticado com código (ex: "Workshop CrewAI") | KB + código de exemplo em `src/` | `.claude/kb/crewai/` (já existe) |
| Um princípio geral de engenharia (ex: "AI Agent Security & Guardrails") | KB, domínio novo, com `patterns/` genéricos (não amarrados ao ShopAgent) | `.claude/kb/ai-security/` |

Quando um domínio de KB nasce **genérico** (não específico do ShopAgent), eu marco isso no
`_index.yaml` do domínio com uma nota `scope: portable` — assim fica claro depois quais dos ~26+
domínios você pode copiar inteiros para um projeto de trabalho, e quais são amarrados ao case do
e-commerce (ShopAgent).

---

## Decisões Tomadas (2026-08-20)

- **`dominio_principal` do JSON → sempre vira domínio de KB** por enquanto. Extração de
  Skill/template portátil é um passo futuro e explícito, não automático.
- **Remotes git:**
  - `origin` = `https://github.com/RafectosBR/AIDataEnginnerRafa.git` — **seu** repositório,
    é o safety net. Todo trabalho criado aqui (KB, templates, código) é commitado e enviado
    para cá. Se o acesso ao repo do curso for revogado um dia, nada se perde.
  - `upstream` = `https://github.com/owshq-mec/semana-ai-data-engineer.git` — repo original do
    curso, mantido só para puxar atualizações (`git fetch upstream` + merge/rebase manual quando
    quiser incorporar conteúdo novo do Luan). Nunca faça push para `upstream`.
- **`learning/` é versionado** — faz parte do histórico do repo, registra a proveniência de
  cada domínio de KB (de qual aula ele nasceu).
