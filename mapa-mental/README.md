# Mapa Mental -- AI Data Engineer

Mapa mental interativo no navegador, construído conforme a evolução das aulas da Formação AI
Data Engineer. Guia completo de convenções em
[`prompts/meusPrompts/guia-instrucoes-mapa-mental-llm.md`](../prompts/meusPrompts/guia-instrucoes-mapa-mental-llm.md)
-- este README é o resumo prático das seções 0, 4, 8 e 9 desse guia, para não precisar reler o
guia inteiro a cada sessão.

## Como visualizar o mapa (passo a passo)

O `engine.js` carrega os arquivos `data/*.json` via `fetch()`. Isso **não funciona** abrindo
`index.html` direto pelo navegador (`file://` bloqueia o fetch) -- é preciso servir a pasta por
HTTP num servidor local.

### 1. Suba o servidor

No PowerShell (`&&` não funciona lá -- use `;` ou linhas separadas):

```powershell
cd "C:\Users\rafae\Downloads\AIDataEnginner\mapa-mental"
python -m http.server 8000
```

Deixe esse terminal aberto -- o servidor roda enquanto ele estiver rodando.

- **Sem Python:** `npx serve .` dentro da mesma pasta (usa porta 3000 por padrão).
- **Nesta sessão do Claude Code:** digite `! cd mapa-mental; python -m http.server 8000` no
  prompt -- roda em background e o output aparece aqui.

### 2. Abra no navegador

Acesse **http://localhost:8000/** (ou a porta que você escolheu).

### 3. Navegue

- A página inicial mostra o **mapa raiz** (`principal.json`) -- as 4 camadas da formação.
- Clique no nó **âmbar/laranja** "Layer 0 -- Mindset" para abrir o submapa `mindset.json` com
  todo o conteúdo das aulas processadas (A0-A7).
- Dentro do submapa: use o botão de voltar do navegador (ou o link de navegação na página) para
  retornar ao mapa raiz.
- **Cores dos nós** (ver seção "Tema visual" abaixo para o detalhe):
  - card **branco** = conteúdo final (folha)
  - contorno **colorido** = ramo (categoria), cor cicla por profundidade
  - **vermelho sólido** = gap / pergunta em aberto (`REVISAR`)
  - **âmbar** = `linkTo` (navega para outro submapa) **ou** gap parcialmente resolvido
- Zoom/pan: scroll e arrastar. A busca destaca nós pelo texto do `label`.

### 4. Pare o servidor

`Ctrl+C` no terminal onde ele está rodando (ou feche o terminal).

## Estrutura (não mexer no motor sem necessidade)

```
mapa-mental/
├── index.html      # motor -- escrito 1x, estável
├── engine.js       # motor -- só mexer para mudar COMPORTAMENTO, nunca para add conteúdo
├── styles.css       # motor -- visual (cores, tipografia, cards)
├── data/
│   ├── manifest.json    # índice de todos os submapas
│   ├── principal.json   # mapa raiz (as 4 camadas da formação)
│   └── mindset.json     # submapa Layer 0 -- conteúdo real das aulas A0-A7
└── README.md
```

**Toda instrução de conteúdo daqui pra frente mexe só em `data/*.json`.** Só toque em
`index.html`/`engine.js`/`styles.css` quando for uma mudança de comportamento/visual (ex: "quero
que a busca destaque em amarelo", "quero um botão de exportar PNG") -- nunca misture isso com uma
instrução de conteúdo.

## Convenção de escrita do `label`

O `label` deve ser **autoexplicativo** -- dá pra entender o nó sem precisar abrir o `.md` de
origem no KB nem clicar em mais nada. Regra prática: título curto + "o que é / contexto" na
mesma frase, separados por `--` ou `:`.

- ❌ `"Nível 1 -- AI Curious"` (só o rótulo, sem explicar o que significa)
- ✅ `"Nível 1 -- AI Curious: o ponto de partida, iniciante curioso sobre IA"`
- ❌ `"Observabilidade"` (bare word, sem contexto)
- ✅ `"Observabilidade: logs e métricas detalhadas de cada decisão/ação do sistema (pilar Day One)"`

Isso vale pra folhas (conteúdo) e pra ramos (categorias) -- só não precisa disso quando o nó já
é uma citação completa ou uma pergunta (essas já são autoexplicativas por natureza). O
`engine.js` calcula largura/altura do card a partir do tamanho do texto (raiz quadrada do
comprimento), então labels mais longos não quebram o layout -- só ficam com o card um pouco maior.

### Tag de "aula de origem" -- só nos ramos principais

Cada **ramo principal** (nó de primeiro nível, filho direto da raiz -- os que centralizam um tema
e a partir dos quais os detalhes/exemplos se originam) leva `(Aula AX)` no final do label, ex:
`"Mudança de Paradigma (2026) -- fim da IA-experimentação, início da IA-produção (Aula A1)"`.

- **Não** adicione a tag nos filhos/netos (detalhes, exemplos, erros comuns) -- só polui.
- Use a aula que **define o conteúdo atual do ramo**, não necessariamente a primeira a mencionar
  o tema -- ex: "Estágios de Maturidade em IA" nasceu como esboço na aula A0, mas o conteúdo que
  o ramo mostra hoje foi todo detalhado pela aula A3, então leva `(Aula A3)`.
- Ramos que são **contêineres/meta** (agrupam itens de várias aulas, não são "conteúdo de uma
  aula") não levam tag -- ex: "Patterns / Processos" e "Gaps / Perguntas em Aberto".

Além da tag curta no label, os mesmos ramos principais levam o campo `"aula"` (nome completo da
aula) -- o motor renderiza isso como uma barra colorida separada embaixo do card (ref:
`evidencia.png`), ex: `"aula": "Aula A3 - Os 4 Estágios: Onde Você Está na Jornada AI"`. Só use
`aula` nos mesmos ramos principais que levam a tag curta -- não adicione em filhos/netos.

## Estrutura de um nó

```json
{ "id": "7", "label": "Texto do nó", "parentId": "6", "linkTo": "mindset", "cor": "#dc2626", "notas": "tooltip opcional", "aula": "Aula A1 - Nome Completo da Aula" }
```

- `id`: string curta, única dentro do mapa.
- `parentId`: `null` só no nó raiz do mapa.
- `linkTo` (opcional): aponta para outro `id` dentro de `manifest.json` -- vira um nó
  laranja/clicável que navega para o submapa.
- `aula` (opcional, **só nos ramos principais**): nome completo da aula de origem -- vira uma
  barra colorida separada embaixo do card (ver seção acima).
- `cor` (opcional): hex -- **reservado para REVISAR / gaps em aberto** (`#dc2626`), seguindo a
  mesma convenção do `Prompt XMind.md`. Não use `cor` para colorir ramos "normais" -- a cor por
  nível de profundidade já é automática (ver abaixo), e sobrescrever com `cor` tiraria o
  significado de alerta desse campo.
- `notas` (opcional): vira o texto completo do nó (título HTML) -- use para citações/contexto
  extra que não cabe no `label`.

## Tema visual

Tema escuro fixo, azul-petróleo (ref: `evidencia4.png`), sem alternância claro/escuro por
enquanto. Nada disso se define no JSON -- é tudo derivado automaticamente de `parentId`
(tem filhos ou não) pelo `engine.js` + `styles.css`:

- **Raiz**: card com gradiente roxo→azul, texto branco em negrito.
- **Nós com filhos** (ramos): card com fundo escuro, contorno colorido pelo **nível de
  profundidade** (cicla `lvl-1`..`lvl-5` em `styles.css` -- indigo → verde-azulado → violeta →
  ciano → rosa/magenta).
- **Nós-folha** (sem filhos, conteúdo): card branco, texto azul-marinho escuro -- destaque de
  "conteúdo final" (ref: `evidencia4.png`).
- **`linkTo`**: sempre âmbar/laranja, independente de nível -- fica de fora do ciclo de cor.
- **`cor` (REVISAR)**: sempre vermelho sólido -- fica de fora do ciclo de cor.
- **Conectores**: linhas tracejadas, curva suave (`d3.linkHorizontal`) -- disposição inspirada no
  XMind (`evidencia3.png`), coloridas pelo nível do nó de destino.

## Formato de ticket para pedir edições (cole isso no início de qualquer instrução)

```
Arquivo: data/[nome].json
Ação: [adicionar / remover / renomear / mover / linkar]
Nó(s) por id: [...]
Novo conteúdo (se houver): [...]
```

Para criar um submapa novo, peça as 3 ações juntas:

```
Arquivo novo: data/[nome].json
Ação: criar submapa
Nó raiz: { "id": "1", "label": "[Nome] (raiz)", "parentId": null }
Nós iniciais: [liste aqui, se já souber]
Atualizar também:
  - data/manifest.json (adicionar entrada)
  - data/[mapa-de-origem].json → nó id=[X] recebe "linkTo": "[nome]"
```

## Regras de ouro (por quê economiza tokens/idas-e-vindas)

- Seja cirúrgico: referencie sempre por `id`, nunca por descrição textual do nó.
- Agrupe várias mudanças relacionadas numa única instrução.
- Evite "revisa tudo"/"melhora o mapa" -- prefira ajustes incrementais.
- Divida em submapa quando um ramo passar de ~15-20 nós ou for um assunto autônomo (ex: cada
  Layer/domínio de KB pode virar seu próprio submapa conforme cresce).
- Commit pequeno após cada lote de mudanças em `data/`.

## Estado atual do conteúdo

- `principal.json`: as 4 camadas da formação (Mindset / Fundamentos / Workshops / Bootcamps).
  Só a Layer 0 tem `linkTo` (para `mindset`) -- as demais são placeholders (`notas: "A construir
  conforme as aulas forem processadas."`) até termos aulas processadas dessas camadas.
- `mindset.json`: conteúdo completo do domínio `.claude/kb/mindset/` -- aulas **A0 a A7**
  processadas (Ato 1 completo; Ato 2 A4-A5; Ato 3 A6-A7). ~158 nós. Inclui os gaps/perguntas em
  aberto em vermelho (nó "Gaps / Perguntas em Aberto") e os parcialmente resolvidos em âmbar.
  Quando um ramo passar de ~15-20 nós ou o mapa ficar pesado, dividir por Ato em submapas
  próprios (`mindset-ato3.json` etc.), seguindo a regra de ouro abaixo.

Ao processar uma nova aula (ver `LEARNING_CHARTER.md` na raiz do repo) e atualizar o domínio de
KB correspondente, replique o mesmo conteúdo aqui como um novo submapa (ou como adição ao submapa
existente), usando o formato de ticket acima.
