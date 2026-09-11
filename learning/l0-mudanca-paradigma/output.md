# l0-mudanca-paradigma — Output

> Registro de proveniência para `learning/l0-mudanca-paradigma/`. Ver fluxo completo em
> [`../../LEARNING_CHARTER.md`](../../LEARNING_CHARTER.md).

## Aula de Origem

- **Arquivo fonte:** `D:\Formacao AI DataEnginner\LAYER 0  MINDSET AI-NATIVE ENGINEER\A1  2026 é Ano de Mudança de Paradigma.json`
  (unidade `D:`, dois espaços entre "A1" e "2026" -- preservado como está no disco).
- **Título inferido:** "2026: Mudança de Paradigma para AI Native Engineering - Fim da
  Experimentação e Início da Produção"
- **Layer confirmada pelo próprio path do arquivo:** `LAYER 0  MINDSET AI-NATIVE ENGINEER` --
  segunda aula da Layer 0 (Mindset AI-Native Engineer), sequência de `A0 - Overview do Módulo`
  (ver `../l0-manifesto/`).
- **`dominio_principal` (do JSON):** "AI Engineering, AI Native Development, Governança de Dados"
- **Nível:** intermediário a avançado

## Classificação (conforme `LEARNING_CHARTER.md`)

Mesmo domínio conceitual da aula anterior (`A0`) -- mindset/filosofia profissional, sem código
(`resumo_denso` e conceitos são 100% narrativos/princípios). Como já existe um domínio de KB
`.claude/kb/mindset/` criado a partir da aula-irmã (`A0`), esta aula **estende o domínio
existente** em vez de criar um domínio novo -- seguindo o espírito da regra do charter ("todo
`dominio_principal` vira domínio de KB"), mas evitando fragmentar em dois domínios o que é, na
prática, a mesma linha narrativa (Layer 0, Mindset AI-Native Engineer).

## O que foi Gerado

**Domínio de KB estendido:** [`.claude/kb/mindset/`](../../.claude/kb/mindset/index.md)

```
.claude/kb/mindset/
  concepts/
    ai-native-engineer.md              # ESTENDIDO -- nova seção "Definição Ampliada" (governança/Day One)
    mudanca-paradigma-2026.md          # NOVO -- fim da experimentação, maturidade dos modelos, "toda indústria é tech"
    dados-nao-modelos.md               # NOVO -- princípio "IA falha por dados, não por modelos"
    governanca-e-pilares-producao.md   # NOVO -- governança como espinha dorsal + 4 pilares Day One
  patterns/
    transicao-poc-producao.md          # NOVO -- processo de 5 passos (POC → produção 24/7)
    priorizacao-dados-primeiro.md      # NOVO -- processo de 4 passos (dados/governança antes do modelo)
  index.md                             # atualizado: navegação, Key Concepts, Learning Path, Agent Usage, Gaps
  quick-reference.md                   # atualizado: 3 novas tabelas, mantido < 100 linhas
```

**Manifesto atualizado:** [`.claude/kb/_index.yaml`](../../.claude/kb/_index.yaml) -- domínio
`mindset` ganhou 3 concepts + 2 patterns novos, `source` (singular) virou `sources` (lista) com
a segunda entrada apontando para este learning record, `last_updated: "2026-08-27"`, nova entrada
no `changelog`.

## Consolidação dos 7 Conceitos-Núcleo do JSON

| Conceito do JSON | Destino | Critério |
|---|---|---|
| Mudança de Paradigma (2026) | `concepts/mudanca-paradigma-2026.md` | Narrativa central da aula -- mantido isolado |
| Fim da Experimentação e Início da Produção | `concepts/mudanca-paradigma-2026.md` | Mesma virada de paradigma que o conceito acima -- mesclados |
| Toda Indústria é Tecnologia (Tech) | `concepts/mudanca-paradigma-2026.md` | Justifica a urgência da mesma mudança -- mesclado como seção |
| AI Native Engineer | `concepts/ai-native-engineer.md` (existente, estendido) | O JSON repete este conceito da aula `A0` com um ângulo novo (governança/Day One) -- estendido em vez de duplicado |
| IA falha por dados, não por modelos | `concepts/dados-nao-modelos.md` | Princípio com trade-off e erros comuns próprios -- mantido isolado |
| Governança de Dados (espinha dorsal) | `concepts/governanca-e-pilares-producao.md` | Mesclado com o conceito abaixo -- governança é o "porquê", pilares são o "como" |
| Pilares para Sistemas de IA em Produção (Day One) | `concepts/governanca-e-pilares-producao.md` | Expressão prática da governança -- mesma narrativa |

## Patterns (processos, sem código -- mesmo padrão da aula `A0`)

- `patterns/transicao-poc-producao.md` -- os 5 passos de `fluxos_e_processos[0]` do JSON
  ("Transição de Projeto de IA: Da Experimentação à Produção").
- `patterns/priorizacao-dados-primeiro.md` -- os 4 passos de `fluxos_e_processos[1]` do JSON
  ("Priorização em Projetos de IA").

## Suposições / [REVISAR]

- Nenhum novo item `mcp_validated` foi forçado -- continua `null`/N/A pelo mesmo motivo do
  domínio original (conteúdo de manifesto/filosofia do curso).
- As 2 analogias do JSON foram distribuídas: a analogia lab-vs-operação-comercial foi para
  `mudanca-paradigma-2026.md` (seção "A Analogia do Laboratório..."); a analogia
  júnior→PhD dos LLMs também foi para `mudanca-paradigma-2026.md` (seção "A Maturidade dos
  Modelos"), por reforçar a mesma virada de 2026.
- **6 perguntas em aberto do JSON** (implementação prática de guardrails/observabilidade/memória,
  ferramentas de engenharia de contexto, estrutura de equipe para "fleets de agents", design
  patterns para sistemas agênticos, qualidade de dados não estruturados, e o termo "seriedade e
  governança dentro de uma plataforma") foram anexadas à seção "Gaps / Open Questions" de
  `.claude/kb/mindset/index.md`, sem inventar respostas.
- Nenhum arquivo do ShopAgent (`src/`, `gen/`, `prompts/d1-d4`, `presentation/`) foi tocado.
