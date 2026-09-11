# Análise Sistêmica: 3 Perguntas (Restrições · Interfaces · Falhas)

> **Purpose**: Framework para analisar **qualquer** projeto antes de abrir uma ferramenta -- três
> perguntas que dão uma "visão 360°" do sistema em ~5 minutos. Aplicação do modelo mental
> [Pensamento Sistêmico](../concepts/pensamento-sistemico.md) (aula A6).
> **MCP Validated**: N/A -- framework do manifesto do curso.

## When to Use

- No início de qualquer projeto (novo ou reformulação), antes de PRD, desenho ou escolha de tech
- Ouvindo requisitos de um stakeholder -- para escutar o sistema, não a solução
- Auditando um projeto legado/instável -- mapear restrições atuais, interfaces e onde falha hoje
- Como entrada estruturada para um **agente** que analisa projetos automaticamente

Overkill apenas para: tarefa de execução pura (um bug pontual num componente consolidado) ou um
sistema de componente único sem interações -- ainda assim, bom exercício mental.

## Implementation

Processo mental de 3 perguntas, na ordem. Antes delas, **dê um zoom out**: desenhe o sistema em
blocos grandes (inputers → transformers → storage → outputers; nas 6 camadas do pipeline de
dados). Só então:

```markdown
## Pergunta 1 -- RESTRIÇÕES: "o que me limita?"
Levantar ANTES de qualquer decisão de design. Três famílias:
  - Budget e tempo        -- orçamento, prazo, recursos disponíveis
  - Escala e performance   -- volume de dados, latência aceitável, throughput
  - Segurança e compliance -- PII, criptografia, data masking, LGPD/GDPR, multi-cloud obrigatório
Saída: lista clara de limites e de "don'ts". A arquitetura sai daqui -- não de uma tecnologia.

## Pergunta 2 -- INTERFACES: "como os componentes se conectam?"
Para cada componente: quem produz, quem consome, como se comunicam.
Cada SETA do diagrama é um CONTRATO -- formalize-o:
  - API REST versionada (v1, v2) para o downstream não quebrar quando o upstream muda
  - Schema (Avro, Protobuf, contrato de dados) entre etapas do pipeline
  - Onde entram guardrails, evaluations e logs para flagrar problemas de comunicação
Saída: mapa de comunicação onde cada parte pode evoluir de forma independente.

## Pergunta 3 -- FALHAS: "o que pode quebrar, e como previno?"
Prevenção > correção. Antecipar as "pontas soltas" que a pressa normalmente ignora:
  - dados inválidos na entrada; schema drift (vem um esquema completamente novo)
  - latência alta, degradação sob carga, dados corrompidos, downtime de dependência/cloud
  - ordem inesperada de chegada dos dados
Mitigação: fallback e recovery, smoke tests (10 / 100 / 1.000 / 50.000 requisições),
observabilidade para detectar antes do usuário sentir.
Saída: lista de riscos + plano de mitigação. É isso que faz a plataforma "brilhar".
```

## Sequência de Aplicação

1. **Restrições** primeiro -- definem o que é viável.
2. **Interfaces** -- rascunhe o fluxo e ponha um contrato em cada seta.
3. **Implementação + Validação** -- com um sistema de validação robusto contra os cenários das 3
   perguntas.

O ciclo é revisitável. O instrutor recomenda **automatizá-lo com um agente**: recebe a
especificação do projeto → devolve restrições, interfaces, falhas potenciais e os "don'ts".

## Onde Encaixa no Processo Mental

É o método concreto da etapa **Pensar** do
[Framework dos 4 Pilares](framework-4-pilares.md) (Pensar → Especificar → Delegar → Revisar): o
grounding deixa de ser "pensar um pouco" e vira estas 3 perguntas. A saída alimenta a
[Especificação de Alta Qualidade](../concepts/especificacao-de-alta-qualidade.md) -- as restrições
viram os `don'ts`, as interfaces viram os contratos, as falhas viram os guardrails.

## Por que Importa

> "Antecipar a falha é muito mais valioso do que corrigir."
> "Os 'don'ts' vão fazer com que você coloque inteligência em cima do seu processo."

Um humano sozinho não consegue cobrir toda a superfície de falhas possíveis; um sistema agêntico
consegue. Mas o agente só faz isso bem se receber o sistema mapeado por estas 3 perguntas. É o
`molho secreto` que o instrutor associa ao sucesso de sistemas AI Native: análise estruturada →
documentação estruturada → automação.

## Common Pitfalls

| Erro | Correção |
|------|----------|
| Começar por "vamos usar [tecnologia X]" | Começar por "quais são as restrições?" -- tech é consequência |
| Pular a definição de restrições (parece burocrático) | É a atividade nº 1, antes do PRD -- ignorar = construir algo incerto |
| Integrar componentes ad-hoc, sem contrato | Um contrato (API versionada / schema) por seta do diagrama |
| Testar só o "happy path" com dados perfeitos | Análise de falhas obrigatória no design -- schema drift, picos, downtime |

## See Also

- [Pensamento Sistêmico](../concepts/pensamento-sistemico.md) -- o modelo mental por trás
- [Framework dos 4 Pilares](framework-4-pilares.md) -- a etapa Pensar
- [Especificação de Alta Qualidade](../concepts/especificacao-de-alta-qualidade.md) -- Don'ts > Dos, Ground Truth
- [Governança e Pilares de Produção](../concepts/governanca-e-pilares-producao.md) -- observabilidade e guardrails Day One
- [Quality Gates e Score de Confiança](quality-gates-e-score-confianca.md) -- a validação automatizada
