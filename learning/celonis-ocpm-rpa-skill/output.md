# celonis-ocpm-rpa-skill — Output

> Registro de proveniência para `learning/celonis-ocpm-rpa-skill/`. Diferente das pastas
> `l0-*` (que vêm de aulas da formação), esta pasta vem de uma **retrospectiva de projeto real**
> extraída em outra conversa, via o prompt
> [`../../prompts/meusPrompts/Estruturador de Retrospectiva de Projeto - Skill Extraction.md`](../../prompts/meusPrompts/Estruturador%20de%20Retrospectiva%20de%20Projeto%20-%20Skill%20Extraction.md).

## Origem

- **Projeto:** "Cockpit de Automação e Inteligência de Processos RPA na Celonis" -- construção de
  um cockpit de process mining object-centric (OCPM) sobre logs de execução de RPA (Automation
  Anywhere), com Process Explorer + ROI auditável por gerência.
- **Arquivo fonte:** `source.json` nesta pasta (extração completa, formato definido no prompt
  "Estruturador de Retrospectiva de Projeto").
- **Nível:** avançado -- modelagem de dados, SQL analítico (Vertica), OCPM/PQL na Celonis.

## Classificação (conforme `LEARNING_CHARTER.md`)

O conteúdo misturava metodologia reaplicável (agnóstica de ferramenta) e conhecimento técnico
específico da Celonis. Por decisão do usuário, os dois viraram **um único arquivo exportável**
(não a separação padrão Skill vs. KB deste projeto), porque o alvo de uso é **externo** --
Cursor, VS Code, GitHub Copilot -- ferramentas que não têm a distinção nativa Skill/KB do Claude
Code.

## O que foi Gerado

**Skill portátil:** [`.claude/skills/celonis-ocpm-rpa/SKILL.md`](../../.claude/skills/celonis-ocpm-rpa/SKILL.md)
-- Markdown puro, sem frontmatter (por design, pra ficar colável em qualquer ferramenta):

- Processo de 8 fases (diagnóstico da amostra -> dataset sintético -> limpeza/identidade ->
  cadastro/ciclo de vida -> referência de custos -> modelo financeiro -> modelagem OCPM ->
  camada semântica/visualização)
- 23 lições de colaboração, agrupadas em 6 temas, viradas em regras explícitas
- 12 princípios gerais de engenharia
- 12 decisões recorrentes (formato opção A/B + critério + tendência)
- 12 erros comuns e como evitar
- Referência técnica Celonis/OCPM/PQL/Vertica (~23 itens, incluindo as falhas silenciosas)
- Exemplo de referência genérico (estrutura de 5 objetos/3 eventos/pipeline T00-T08, sem números
  ou nomes do cliente original)

## Suposições / Decisões de Escopo

- **Worked example anonimizado por decisão do usuário:** o `exemplo_completo_worked_example` do
  `source.json` tem números e nomes reais do projeto (ex: contagens exatas de linhas, valores em
  R$, nomes de bot como `SIMPL_04122025`). A versão na skill exportada preserva só a **estrutura**
  (5 objetos, cardinalidades, pipeline de 8 transformations, padrão de YAML) -- os detalhes
  específicos do cliente ficam só no `source.json` desta pasta, não na skill.
- **`perguntas_que_ficam_abertas` do `source.json` foi deliberadamente excluída da skill** -- são
  perguntas de negócio específicas daquele cliente (ex: divergência de R$ 6.334 na base de custo),
  não generalizáveis. Ficam preservadas só no `source.json`.
- Os itens de `licoes_aprendidas_feedback_usuario` referentes a fatos técnicos puros (NULLIF não
  suportado, ID de KPI vem do Display Name) aparecem **duas vezes** de propósito: como regra
  comportamental na seção 2 ("não assumir função SQL padrão numa DSL nova") e como fato técnico
  na seção 6 -- os dois ângulos são úteis separadamente.
- Este é o **v1** -- por acordo com o usuário, a skill deve crescer com novos projetos/aulas,
  sempre por adição (nunca substituindo uma regra existente, a menos que um projeto futuro a
  contradiga explicitamente).
