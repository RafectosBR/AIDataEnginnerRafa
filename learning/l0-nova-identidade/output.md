# l0-nova-identidade — Output

> Registro de proveniência para `learning/l0-nova-identidade/`. Ver fluxo completo em
> [`../../LEARNING_CHARTER.md`](../../LEARNING_CHARTER.md).

## Aula de Origem

- **Arquivo fonte:** `D:\Formacao AI DataEnginner\LAYER 0  MINDSET AI-NATIVE ENGINEER\A4  A Nova Identidade Quem É o AI Native Engineer.json`
- **Título inferido:** "A Nova Identidade do AI Native Engineer: Mentalidade, Processos e a Pirâmide Invertida"
- **Layer:** Layer 0 (Mindset AI-Native Engineer) — quinta aula processada, sequência de `A0`
  (`../l0-manifesto/`), `A1` (`../l0-mudanca-paradigma/`), `A2` (`../l0-code-orchestrator/`) e
  `A3` (`../l0-4-estagios/`). Corresponde ao **Ato 2 / AL-4** do manifesto ("A Nova Identidade").
- **`dominio_principal` (do JSON):** "Inteligência Artificial / Engenharia de Prompt /
  Desenvolvimento de Software / Mindset Estratégico"
- **Nível:** intermediário
- **Slide preservado:** `A4 ... .png` — diagrama "Trust, but Verify" com o ecossistema de
  execução (Claude/Code, Cursor/IDE, Codex/Cloud, Pipeline/CI-CD, Eval/Quality) ao redor do
  humano garantidor final; atribuição "Trust, but Verify — Addy Osmani (Google)".

## Classificação (conforme `LEARNING_CHARTER.md`)

Mesmo domínio das aulas anteriores — **estende `.claude/kb/mindset/`**.

Aula de "identidade": sobreposição forte com A0 (quem é o AI Native Engineer) e A2 (spec,
Code-Orchestrator). Seguindo o padrão consolidado em A2/A3 (**estender > duplicar**; arquivo novo
só para conteúdo genuinamente distinto), a maior parte foi mesclada em arquivos existentes.

### Achado principal

A4 contribui três blocos de conteúdo concreto **ainda não documentados** no domínio:
1. **Pirâmide Invertida 80/15/5** — refina o "80/20" (que era só orquestração vs. código) numa
   divisão de três faixas: 80% análise+spec / 15% orquestração / 5% execução+verificação.
2. **Técnicas de especificação** — Ground Truth (dar o resultado final → engenharia reversa),
   Don'ts > Dos, Inputers/Transformers/Outputers.
3. **Ecossistema de execução** (do slide) — Terminal-First (Claude Code), IDE-First (Cursor),
   Cloud-First (Codex), CI/CD (Pipeline), Quality Gates (Eval). Isso **resolve parcialmente** a
   pergunta em aberto da aula A2 ("quais agentes usar e como escolher").

## O que foi Gerado

**Novo concept** (técnica concreta, genuinamente distinta do já documentado):
- `concepts/especificacao-de-alta-qualidade.md` — Ground Truth, Don'ts > Dos,
  Inputers/Transformers/Outputers, exemplo do pipeline Spark vago vs. detalhado. Confidence 0.90.

**Estendidos** (sem duplicar):
- `patterns/framework-4-pilares.md` — três seções novas: "Pirâmide Invertida 80/15/5",
  "O Ecossistema de Execução" e "Let Them Cook".
- `concepts/pilares-primitivos.md` — seção "Trust but Verify" nomeando o pilar **Verificar**
  (frase "quanto mais poder você delega, mais responsável você se torna", atribuída a Addy
  Osmani/Google no slide; conceito do "garantidor final"); "Let Them Cook" no pilar Delegar;
  ponteiro para o concept novo.
- `concepts/ai-native-engineer.md` — seção "A Identidade Está no Pensamento, Não na Ferramenta":
  analogias bisturi/cirurgião e pedreiro/arquiteto, "não é quem usa, é quem pensa".
- `quick-reference.md` — nova seção "Pirâmide Invertida 80/15/5 e Ecossistema de Execução",
  novas frases-chave, novas linhas em Decision Matrix / Common Pitfalls / Related Documentation.
- `index.md` — concept novo registrado (navegação, Key Concepts, Learning Path, Agent Usage);
  pergunta A2 sobre "quais agentes" marcada como **[Parcialmente resolvido pela A4]**; três
  novas perguntas em aberto da A4.

**Mapa mental** (`mapa-mental/data/mindset.json`) — cinco ramos novos sob a raiz (ids 87–109):
"A Nova Identidade", "Pirâmide Invertida 80/15/5", "Especificação de Alta Qualidade",
"Trust but Verify", "Ecossistema de Execução". Nó 32 (Ato 2) ganhou nota de que AL-4 foi
processada. Nó 67 (pergunta A2 sobre agentes) mudou de vermelho para âmbar `#f59e0b` (parcial).
Três novas perguntas em aberto (ids 110–112). Validado por estrutura (JSON válido, 110 nós,
sem id duplicado, sem parentId órfão, raiz única) — sem screenshots, conforme protocolo.

**Manifesto** (`.claude/kb/_index.yaml`) — nova entrada em `sources`, concept
`especificacao-de-alta-qualidade` registrado (confidence 0.90), `last_updated: "2026-09-01"`,
`last_domain_added: celonis` (correção — não tinha sido atualizado ao criar o domínio celonis),
changelog detalhando a aula A4.

## Suposições / [REVISAR]

- **A4 = Ato 2 / AL-4.** O JSON não numera a aula como "AL-4" explicitamente; a associação vem do
  título ("A Nova Identidade", idêntico ao rótulo do Ato 2 no `mapa-mental` nó 32) e da sequência
  (A0=AL-0..AL-3 / Ato 1; A4 = próxima). Se uma aula futura contradisser, revisar o nó 32.
- **"Trust but Verify" atribuído a Addy Osmani (Google)** — a atribuição está no rodapé do slide,
  não na transcrição falada. Registrada como está no slide.
- **`mcp_validated` continua `null`** — mesmo motivo das aulas anteriores (manifesto/filosofia do
  curso, sem documentação técnica externa a validar).
- **`quick-reference.md` ficou em 114 linhas** (limite nominal 100 no `_index.yaml`). O arquivo já
  estava em ~98 antes desta aula; o domínio absorveu 5 aulas numa única referência. Desvio
  conhecido e aceito — não foi butcherado para caber; revisar o limite ou dividir a referência
  numa aula futura se voltar a crescer.
- **3 perguntas em aberto do JSON** (quality gate / pre-flash, evals específicos, pipeline de
  decisão) anexadas ao `index.md` e ao mapa mental, sem inventar respostas.
- Nenhum arquivo do ShopAgent foi tocado.
