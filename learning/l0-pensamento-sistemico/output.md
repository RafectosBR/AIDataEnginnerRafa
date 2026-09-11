# l0-pensamento-sistemico — Output

> Registro de proveniência para `learning/l0-pensamento-sistemico/`. Ver fluxo completo em
> [`../../LEARNING_CHARTER.md`](../../LEARNING_CHARTER.md).

## Aula de Origem

- **Arquivo fonte:** `D:\Formacao AI DataEnginner\LAYER 0  MINDSET AI-NATIVE ENGINEER\A6  Pensamento Sistêmico Como Analisar Qualquer Projeto.json`
- **Título inferido:** "Pensamento Sistêmico para Projetos AI Native: Restrições, Interfaces e Falhas"
- **Layer:** Layer 0 (Mindset AI-Native Engineer) — sétima aula processada. Sequência: `A0`–`A5`.
  Corresponde ao **Ato 3 / AL-6** do manifesto ("Os Modelos Mentais") — a **primeira** aula do
  Ato 3.
- **`dominio_principal` (do JSON):** "Arquitetura de Sistemas, Engenharia de Dados, AI Native,
  Sistema Agêntico"
- **Nível:** intermediário
- **Slides:** nenhum `.png` na pasta desta aula (só `.json`, `.mp4`, `.txt`) — nada a referenciar.

## Classificação (conforme `LEARNING_CHARTER.md`)

Mesmo domínio das aulas anteriores — **estende `.claude/kb/mindset/`**.

Marco: **abre o Ato 3 (Modelos Mentais, AL-6 a AL-9)**, que estava com nó vermelho `[REVISAR]` no
mapa mental e um gap aberto desde a A0 ("quais são as técnicas/hackings dos modelos mentais?").
A6 entrega o 1º dos 4.

Padrão de estrutura decidido aqui, para servir de molde a AL-7/8/9: **um `concept` para o modelo
mental + um `pattern` para o framework aplicado.**

## O que foi Gerado

**Arquivos novos (2):**
- `concepts/pensamento-sistemico.md` (confidence 0.88) — o modelo mental: trocar a unidade de
  análise de "tarefa" para "sistema"; o movimento de "zoom out"; júnior "como escrevo" vs. sênior
  "devo escrever"; as 6 camadas universais do pipeline de dados; a tecnologia como consequência
  das restrições, não ponto de partida.
- `patterns/analise-sistemica-3-perguntas.md` — o framework aplicado: **Restrições**
  (budget/escala/compliance) → **Interfaces** (cada seta = 1 contrato: API versionada, schema
  Avro/Protobuf) → **Falhas** (edge cases, schema drift, degradação → fallback, smoke tests,
  observabilidade). Analisa qualquer projeto em ~5 min. Recomenda automatizar com um agente.

**Estendidos (sem duplicar):**
- `concepts/software-3-0.md` — seção "Tarefa → Sistema": a virada 2.0→3.0 no eixo da **unidade
  de análise** (a A2 tinha visto no eixo da **atividade**: codificar → orquestrar).
- `concepts/mindset-meta-skills.md` — registra que o 1º modelo mental do Ato 3 foi entregue;
  AL-7 a AL-9 ainda abertas.
- `concepts/context-engineering.md` — ponteiro: a análise sistêmica produz o contexto
  estruturado que o agente consome.
- `concepts/especificacao-de-alta-qualidade.md` — nota: os `don'ts` da spec saem do Passo Zero
  (levantamento de restrições).
- `index.md` — 2 arquivos novos registrados (navegação, Key Concepts, Learning Path, Agent
  Usage); gap A0 sobre modelos mentais → **[Parcialmente resolvido pela A6]**; bloco de perguntas
  em aberto da A6.
- `quick-reference.md` — tabela "Análise Sistêmica — 3 Perguntas", frases-chave, 2 linhas em
  Common Pitfalls. **Troquei a seção "Related Documentation"** (19 linhas, duplicava a navegação
  do `index.md`) por um ponteiro de 1 linha — assim o conteúdo A6 entrou sem inflar o arquivo.

**Não editei `patterns/framework-4-pilares.md`** — está em 196/200 linhas desde a A5. A ligação
"a etapa Pensar tem como método as 3 perguntas" é feita por cross-reference no pattern novo e no
`index.md`, sem tocar o arquivo. **O split de `framework-4-pilares.md` continua pendente.**

**Mapa mental** (`mapa-mental/data/mindset.json`) — 2 ramos novos sob a raiz (ids 132 e 137,
filhos 133–142): "Pensamento Sistêmico" e "As 3 Perguntas da Análise Sistêmica". Nó 33 (Ato 3)
mudou de vermelho `#dc2626` para âmbar `#f59e0b` + nota de que AL-6 foi processada. 2 perguntas
novas em aberto (ids 143–144). Validado por estrutura: **142 nós**, 1 raiz, 0 duplicados,
0 órfãos — sem screenshots, conforme protocolo.

**Manifesto** (`.claude/kb/_index.yaml`) — `last_updated: "2026-09-09"`, nova entrada em
`sources`, 1 concept (0.88) + 1 pattern registrados, changelog detalhando a aula A6.

## Suposições / [REVISAR]

- **A6 = Ato 3 / AL-6.** O JSON não numera; a associação vem da sequência (A5 = AL-5, fim do
  Ato 2) e do rótulo do Ato 3 no mapa mental (nó 33, "AL-6 a AL-9"). O próprio `objetivo_da_aula`
  ("analisar qualquer projeto") bate com "frameworks de análise e decisão" do Ato 3.
- **6 camadas do pipeline** — o JSON lista 6 (fontes, ingestão, processamento, armazenamento,
  serving, visualização) mas o texto da aula às vezes diz "cinco camadas". Mantive as 6 do JSON,
  notando o resumo "inputers → transformers → storage → outputers".
- **`quick-reference.md` em 132 linhas** (limite nominal 100). Terceira aula seguida a sinalizar.
  Desta vez o excesso da aula foi compensado removendo duplicação real (Related Documentation).
  Um split de verdade do arquivo continua sendo a solução certa — candidato a tarefa separada.
- **`framework-4-pilares.md` sem edição** por causa do limite; split adiado de novo.
- **`mcp_validated` continua `null`** — manifesto/filosofia do curso.
- Nenhum arquivo do ShopAgent foi tocado.
