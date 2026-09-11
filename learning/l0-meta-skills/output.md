# l0-meta-skills — Output

> Registro de proveniência para `learning/l0-meta-skills/`. Ver fluxo completo em
> [`../../LEARNING_CHARTER.md`](../../LEARNING_CHARTER.md).

## Aula de Origem

- **Arquivo fonte:** `D:\Formacao AI DataEnginner\LAYER 0  MINDSET AI-NATIVE ENGINEER\A10  As Meta-Skills O Que Dura Uma Carreira Inteira.json`
- **Título inferido:** "Meta-Skills: O Que Dura Uma Carreira Inteira na Era da IA"
- **Layer:** Layer 0 (Mindset) — décima primeira aula processada. **Ato 4 / AL-10 — primeira do
  Ato 4 (A Ativação)**, que sucede o Ato 3 (Modelos Mentais, completo desde a A9).
- **`dominio_principal` (do JSON):** "Desenvolvimento de Carreira em Engenharia de IA /
  Meta-Skills para AI Native Engineers"
- **Nível:** intermediário
- **Slides:** nenhum (só `.json`, `.mp4`, `.txt`).

## Classificação (conforme `LEARNING_CHARTER.md`)

Mesmo domínio — **estende `.claude/kb/mindset/`**. Esta é a aula que **resolve por completo** um
gap aberto desde a A0: `concepts/mindset-meta-skills.md` sempre teve uma seção "Meta-skills" só
com o esboço genérico da A0 ("aprender tecnologia rápido, adaptar-se, pensar sistemicamente...").
A10 dá a lista específica e completa -- mesmo padrão de A3 → `niveis-de-ia.md` (aula-fonte que
detalha por completo o que uma aula anterior só esboçou).

## O que foi Gerado

**Arquivo novo (1):**
- `concepts/meta-skills-carreira.md` (confidence 0.90) — as 7 meta-skills (escrita diária,
  conhecimento negativo/YAGNI, taste, aprendizado contínuo, ensinar para aprender/teaching loop,
  comunicação por jargões, gestão de energia) vs. hard skills visíveis (business understanding,
  experiência, leitura, fundamentos); "ferramentas mudam, skills permanecem"; framework ADC;
  base de conhecimento pessoal; postura ativa de exploração.

**Descoberta durante a extensão:** o "framework ADC" (Aprender-Dominar-Construir) que a A10
nomeia é **o mesmo** "Processo de 3 Fases" que `patterns/estrutura-formacao.md` já documentava
desde a A0 -- só ganhou nome oficial agora. Não dupliquei: adicionei uma nota de confirmação lá,
incluindo o mapeamento de numeração (A10 conta "layers" a partir dos Fundamentos = Layer 1; este
KB chama o Mindset de Camada 1 / Layer Zero, que precede o ADC).

**Estendidos:**
- `concepts/mindset-meta-skills.md` — seção "Meta-skills" reescrita: troca o esboço genérico por
  um resumo + ponteiro para o arquivo novo; registra o início do Ato 4 (AL-10 feita, AL-11 em
  aberto).
- `patterns/estrutura-formacao.md` — nota "Framework ADC" confirmando que é o mesmo processo já
  documentado.
- `index.md` — concept novo registrado; **2 gaps RESOLVIDOS**: o da A0 ("quais meta-skills
  específicas") e o da própria A9 ("quais são exatamente as meta skills"); bloco de perguntas em
  aberto da A10.
- `quick-reference-modelos-mentais.md` — título/escopo ajustado para "A5-A10" (decisão: manter
  no mesmo arquivo em vez de criar `quick-reference-ato4.md` só para 1-2 aulas); tabela das 7
  meta-skills, 1 pitfall, 2 frases-chave.

**Nenhum pattern novo** — conteúdo puramente conceitual/de carreira, sem framework operacional
novo além do que já existe.

**Mapa mental** (`mapa-mental/data/mindset.json`) — 1 ramo novo sob a raiz (id 181, filhos
182-187): "Meta-Skills". Nó 34 (Ato 4) ganhou nota "AL-10 processada". Nó 179 (gap da A9 sobre
meta-skills) marcado RESOLVIDO. 2 perguntas novas em aberto (ids 188-189). Validado: **187 nós**,
1 raiz, 0 duplicados, 0 órfãos.

**Manifesto** (`.claude/kb/_index.yaml`) — nova entrada em `sources`, 1 concept registrado
(0.90), changelog detalhando a A10 e a descoberta do framework ADC.

## Suposições / [REVISAR]

- **A10 = Ato 4 / AL-10, primeira do Ato.** Sequência (A9 = AL-9, última do Ato 3) + o próprio
  conteúdo bate com o nome do Ato 4 ("A Ativação") e o tema meta-skills.
- **"IAGNI" no JSON é YAGNI** — erro de transcrição fonética óbvio (a própria aula expande "You
  Are Not Going To Need This"); registrei como YAGNI nos arquivos, sem nota de ambiguidade
  (confiança alta, não é uma suposição fraca).
- **Não criei arquivo/seção para "Superflow" ou "Cloud MD"** — a própria aula trata como
  referências superficiais a explorar depois ("vai lá, abre o terminal, pesquisa"); ficaram só
  como perguntas em aberto, sem inventar definição.
- **`mcp_validated` continua `null`** — manifesto/filosofia do curso.
- Nenhum arquivo do ShopAgent foi tocado.
