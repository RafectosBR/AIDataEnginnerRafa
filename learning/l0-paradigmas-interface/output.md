# l0-paradigmas-interface — Output

> Registro de proveniência para `learning/l0-paradigmas-interface/`. Ver fluxo completo em
> [`../../LEARNING_CHARTER.md`](../../LEARNING_CHARTER.md).

## Aula de Origem

- **Arquivo fonte:** `D:\Formacao AI DataEnginner\LAYER 0  MINDSET AI-NATIVE ENGINEER\A8  Os 4 Paradigmas Escolhendo Sua Interface com AI.json`
- **Título inferido:** "Os 4 Paradigmas de AI Code Agents: Escolhendo Sua Interface com IA"
- **Layer:** Layer 0 (Mindset) — nona aula processada. **Ato 3 / AL-8** — o 3º dos 4 modelos
  mentais (A6 Pensamento Sistêmico, A7 Linguagem dos Padrões, agora A8).
- **`dominio_principal` (do JSON):** "Engenharia de Software com IA / Ferramentas de
  Desenvolvimento Assistido por IA"
- **Nível:** intermediário
- **Slides:** nenhum `.png` (só `.json`, `.mp4`, `.txt`).

## Classificação (conforme `LEARNING_CHARTER.md`)

Mesmo domínio — **estende `.claude/kb/mindset/`**. Mas, diferente de A6/A7 (concept+pattern
novos), **A8 sobrepunha fortemente conteúdo já existente**: a seção "O Ecossistema de Execução"
de `patterns/framework-4-pilares.md` (aula A4) já esboçava Terminal-First=Claude Code /
IDE-First=Cursor / Cloud-First=Codex como "modos de execução". A8 é a mesma ideia com muito mais
profundidade -- 4º paradigma (Messaging First), força/limitação de cada um, critério de escolha
completo, dado de campo (Boris Cherny), nota de evolução das LLMs (Amodei).

**Decisão: estender, não duplicar** -- e usar a chance para pagar uma dívida técnica.

## O que foi Gerado

**Arquivo novo (1):**
- `patterns/paradigmas-de-interface-ai.md` -- os 4 paradigmas (IDE/Terminal/Cloud/Messaging
  First) com exemplo, força, limitação e "use quando"; como combinar paradigmas (plugin do
  Claude Code dentro do Cursor); prova de campo (Boris Cherny 70-80% Cloud First); nota "isto não
  fica parado" (evolução das LLMs); e uma seção explícita "o que isto NÃO cobre" preservando as
  linhas de CI/CD/Quality Gates da A4 (que não são paradigmas de interface, são etapas de
  pipeline) com ponteiro para os arquivos que já as documentam.

**Refactor que isto habilitou:**
- `patterns/framework-4-pilares.md` -- a seção "O Ecossistema de Execução (aula A4)" foi
  **extraída** para o arquivo novo; ficou só um parágrafo-ponteiro. O arquivo caiu de **196/200**
  para **188/200 linhas** -- alívio real da dívida sinalizada nas duas últimas aulas (ainda perto
  do teto porque o arquivo acumula legitimamente 3 versões do fluxo -- A2, A4, A5 -- não é
  redundância a cortar).

**Estendido:**
- `concepts/mindset-meta-skills.md` -- 3º modelo mental do Ato 3 registrado; só falta AL-9.
- `index.md` -- pattern novo registrado; **2 gaps RESOLVIDOS POR COMPLETO** (não mais parciais):
  o da A2 ("quais agentes usar e como escolher", parcial desde A4) e o da própria A7 ("os 4
  pilares/interfaces", que ela mesma anunciara como tema da próxima aula); bloco de perguntas em
  aberto da A8 adicionado.
- `quick-reference-modelos-mentais.md` -- tabela dos 4 paradigmas, pitfall, 2 frases-chave.

**Mapa mental** (`mapa-mental/data/mindset.json`) — 1 ramo novo sob a raiz (id 161, filhos
162-168): "Paradigmas de Interface com AI Code Agents". Nó 33 (Ato 3): AL-6/7/8 processadas, só
AL-9 falta. **Nós 67 e 159 (gaps antes parciais) marcados RESOLVIDO** -- removi a cor de alerta
(deixam de ser gap, viram registro histórico). 2 perguntas novas em aberto (ids 169-170).
Validado: **168 nós**, 1 raiz, 0 duplicados, 0 órfãos.

**Manifesto** (`.claude/kb/_index.yaml`) — `last_updated: "2026-09-10"`, nova entrada em
`sources`, 1 pattern registrado, changelog detalhando a A8 e o refactor.

## Suposições / [REVISAR]

- **A8 = Ato 3 / AL-8.** Sequência (A7 = AL-7) + o conteúdo bate exatamente com o gap que a
  própria A7 deixou em aberto ("os 4 pilares/interfaces para interagir com agentes... próxima
  aula"). Confirmação forte, não é suposição fraca.
- **Extrair conteúdo de um arquivo existente (framework-4-pilares.md) para um novo, em vez de só
  adicionar** -- decisão deliberada para pagar a dívida de linha sinalizada há 2 aulas. Se no
  futuro isso causar confusão sobre "onde procurar", o `index.md` e o `See Also` de ambos os
  arquivos apontam um pro outro.
- **`mcp_validated` continua `null`** — manifesto/filosofia do curso.
- Nenhum arquivo do ShopAgent foi tocado.
