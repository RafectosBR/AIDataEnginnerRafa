# Guia: Como instruir uma LLM a criar e evoluir um mapa mental (JSON) de forma econômica em tokens

Este guia serve para você usar como "prompt mestre" ao instruir qualquer LLM (Claude, GPT, Gemini etc.) a criar e manter um mapa mental estruturado em JSON, renderizado em HTML/React/Bootstrap, minimizando o consumo de tokens em cada interação.

> **Ambiente definitivo escolhido: Cursor.** As seções 0 e 8 abaixo tratam especificamente de como estruturar o projeto e instruir o Claude dentro do Cursor para máxima eficiência de tokens.

---

## 0. Estrutura do projeto no Cursor (defina isso antes da primeira instrução)

No Cursor, a maior fonte de economia de tokens é **um arquivo por submapa**. Isso significa que, ao editar um submapa, o Claude só precisa abrir/ler/escrever aquele arquivo — não o mapa inteiro.

```
mapa-mental/
├── index.html                 # motor de renderização (escrito 1x, raramente tocado depois)
├── engine.js                  # lógica JS: carregar mapas, navegar entre links, expandir/colapsar
├── styles.css                 # Bootstrap customizado (ou link via CDN no index.html)
├── data/
│   ├── manifest.json          # lista de todos os submapas existentes + metadados
│   ├── principal.json         # mapa raiz
│   ├── financas.json          # submapa
│   ├── marketing.json         # submapa
│   └── ...                    # 1 arquivo por submapa
└── README.md                  # este guia (ou um resumo dele), para o Claude ler ao abrir o projeto
```

### `manifest.json` (índice leve — evita abrir todos os submapas para saber o que existe)

```json
{
  "mapaRaiz": "principal",
  "mapas": [
    { "id": "principal", "arquivo": "data/principal.json", "nome": "Mapa Principal" },
    { "id": "financas", "arquivo": "data/financas.json", "nome": "Finanças" },
    { "id": "marketing", "arquivo": "data/marketing.json", "nome": "Marketing" }
  ]
}
```

Regras:
- `engine.js` lê o `manifest.json` para saber quais arquivos existem e carrega **sob demanda** (só o submapa ativo), não tudo de uma vez.
- Cada nó com `linkTo` referencia o `id` do submapa no manifest, não o caminho do arquivo.
- Ao criar um novo submapa, é preciso: (1) criar o arquivo `data/xxx.json`, (2) adicionar a entrada no `manifest.json`, (3) adicionar o `linkTo` no nó de origem. As instruções na seção 8 já contemplam isso.

### Por que isso importa tanto no Cursor

No Cursor, o Claude só carrega no contexto os arquivos que você referencia ou que ele decide abrir. Se tudo estiver em um `mapa.json` gigante, **qualquer edição pequena obriga a leitura do arquivo inteiro**. Com um arquivo por submapa, uma edição no submapa "financas" nunca toca (nem lê) "marketing" ou "principal" — economia direta de tokens de entrada e saída.

### Git como camada de segurança (e de economia)

Como o Cursor já roda em um repositório, use commits pequenos e frequentes:
- Um commit por instrução/lote de instruções (`git commit -m "financas: adiciona nós de receita"`)
- Isso permite reverter uma edição ruim sem precisar pedir para o Claude "desfazer" (o que custaria tokens de raciocínio) — você só faz `git checkout` no arquivo.

---

## 1. Princípio geral

Separe sempre **dados** (JSON) de **motor de renderização** (HTML/JS/CSS). O motor é escrito **uma única vez** no início do projeto. Todas as instruções seguintes mexem **apenas no JSON**, nunca no código de renderização. Isso é o que garante economia de tokens.

---

## 2. Estrutura de dados recomendada (defina isso já na primeira instrução)

```json
{
  "meta": {
    "titulo": "Nome do Projeto",
    "versao": 1,
    "mapaAtivo": "principal"
  },
  "maps": {
    "principal": {
      "nome": "Mapa Principal",
      "nodes": [
        { "id": "1", "label": "Tema Central", "parentId": null, "cor": "#2563eb" },
        { "id": "2", "label": "Ramo A", "parentId": "1" },
        { "id": "3", "label": "Ramo B", "parentId": "1", "linkTo": "submapa_financas" }
      ]
    },
    "submapa_financas": {
      "nome": "Finanças",
      "nodes": [
        { "id": "1", "label": "Finanças (raiz)", "parentId": null },
        { "id": "2", "label": "Receitas", "parentId": "1" }
      ]
    }
  }
}
```

Regras da estrutura:
- Cada nó tem `id` curto (não use frases como id), `label` (texto exibido), `parentId` (null = raiz do submapa).
- `linkTo` em um nó indica que ele aponta para outro submapa (chave dentro de `maps`).
- Cada submapa é independente — isso é o que permite editar só uma parte sem tocar no resto.
- Campos visuais (cor, ícone, notas) são opcionais e só devem ser adicionados quando pedidos.

---

## 3. Instruções de criação inicial (gasta mais tokens uma vez só)

Ao pedir a criação do mapa pela primeira vez, dê tudo de uma vez, no formato:

```
Crie o motor de renderização (HTML + JS + Bootstrap) para mapas mentais
seguindo esta estrutura JSON: [cole a estrutura acima].
O motor deve:
- ler o JSON de um objeto JS separado (const mapData = {...})
- renderizar nós em árvore expansível
- ao clicar em nó com "linkTo", trocar o mapa ativo (meta.mapaAtivo) e re-renderizar
- ter um botão "Voltar ao mapa principal"
Não adicione dados de exemplo além de 2-3 nós de teste.
```

Isso evita que a LLM invente conteúdo extra ou gaste tokens narrando decisões — você já disse exatamente o que quer.

---

## 4. Instruções de atualização (o dia a dia — aqui mora a economia)

### 4.1 Regra de ouro: seja cirúrgico, não narrativo

❌ Caro (obriga reescrever tudo e "pensar" mais):
> "Melhora o mapa financeiro, adiciona mais detalhes e deixa mais completo"

✅ Barato (edição pontual e objetiva):
> "No submapa 'submapa_financas', adicione 3 nós filhos do nó id=2 ('Receitas'): 'Salário', 'Freelance', 'Investimentos'."

### 4.2 Agrupe instruções relacionadas em um único pedido

❌ Caro: 5 mensagens separadas, uma por nó.
✅ Barato: uma mensagem com uma lista:

```
No mapa "principal":
1. Renomeie o nó id=3 para "Marketing Digital"
2. Adicione um novo nó filho de id=1: label "Ramo C", id=4
3. Adicione um novo submapa "submapa_marketing" com raiz "Marketing (raiz)"
4. Conecte o nó id=4 (linkTo) ao "submapa_marketing"
```

### 4.3 Sempre referencie por `id`, nunca por descrição textual

❌ Caro: "aquele nó que fala sobre orçamento, no mapa de finanças"
✅ Barato: "id=7 no submapa_financas"

Isso evita que a LLM precise reler/interpretar o mapa inteiro para achar do que você está falando — ela só precisa localizar o id.

### 4.4 Evite pedir para "revisar" ou "reorganizar" o mapa todo

Pedidos como "reorganiza tudo" ou "revisa a estrutura inteira" forçam a releitura e reescrita completa do JSON — o oposto de econômico. Prefira ajustes incrementais e, se necessário, peça reorganizações grandes **raramente**, uma por vez.

### 4.5 Use um "modo lote" para grandes cargas de conteúdo

Se você já tem uma lista pronta (ex: 20 tópicos de um curso), cole a lista inteira em uma instrução e peça para transformar em nós de uma vez, especificando o padrão:

```
Transforme esta lista em nós filhos do id=5 no mapa "principal",
um nó por linha, ids sequenciais a partir de 20:
- Tópico 1
- Tópico 2
- Tópico 3
```

---

## 5. Quando dividir em submapas (planejamento antecipado economiza depois)

Divida em submapa quando um ramo:
- Passar de ~15-20 nós, ou
- For um assunto suficientemente autônomo (ex: "Finanças", "Marketing", "Equipe")

Ao criar um submapa novo, sempre diga explicitamente:
- Nome/chave do submapa
- Qual nó do mapa de origem terá o `linkTo` apontando pra ele
- Se quer um nó "voltar" (geralmente automático no motor, não precisa repetir)

---

## 6. Checklist rápido para colar no início de qualquer instrução de edição

```
Mapa alvo: [principal / nome do submapa]
Ação: [adicionar / remover / renomear / mover / linkar]
Nó(s) por id: [...]
Novo conteúdo (se houver): [...]
```

Esse formato de "ticket" reduz ambiguidade e evita idas e vindas (que são o maior gerador de gasto de tokens desnecessário — cada pergunta de esclarecimento é uma rodada extra).

---

## 7. Resumo das economias

| Prática | Por quê economiza |
|---|---|
| JSON separado do motor | Só o JSON é reenviado/editado, não o código todo |
| Edição incremental (patch) em vez de reescrita total | Menos tokens de saída por instrução |
| Referenciar por `id` | Evita releitura/interpretação do mapa inteiro |
| Agrupar instruções relacionadas | Reduz número de rodadas (cada rodada tem custo fixo de contexto) |
| Submapas menores e independentes | Cada edição toca só uma fração pequena dos dados |
| Instruções em formato "ticket" fechado | Evita perguntas de esclarecimento (rodadas extras) |
| Evitar pedidos vagos ("melhora", "revisa tudo") | Evita reescrita completa e não-determinística |

---

## 8. Especificação visual e de interatividade (definir na criação do motor, uma única vez)

As seções anteriores garantem economia de tokens, mas não garantem qualidade visual — isso precisa ser especificado explicitamente na **instrução de criação do motor** (seção 0/3), porque é ali que o "olhar" do mapa é decidido. Depois de criado, o motor é estável e você só volta a isso se quiser mudar o estilo.

Inclua os itens abaixo na instrução inicial de criação do `index.html`/`engine.js`/`styles.css`:

### 9.1 Layout e hierarquia visual
- Definir se o mapa é **radial** (nó central no meio, ramos em volta) ou **em árvore horizontal/vertical** (mais comum e mais fácil de implementar bem em HTML/JS puro)
- Hierarquia clara por nível: variar tamanho de fonte, peso (bold no nível raiz), e leve variação de cor por profundidade
- Espaçamento consistente entre nós (evitar sobreposição — se usar D3.js, os layouts `tree()` ou `cluster()` já resolvem isso automaticamente)

### 9.2 Identidade visual profissional
- Paleta de cores definida (ex: 1 cor primária para nós raiz/submapas, tons neutros para os demais, 1 cor de destaque para nós com `linkTo`)
- Tipografia: fonte legível e não-padrão do navegador (ex: Inter, via Google Fonts ou CDN)
- Cards/nós com leve sombra, cantos arredondados, bom contraste de texto — evitar aparência de "wireframe"

### 9.3 Interatividade esperada
Liste explicitamente o que deve funcionar (o Claude não vai adivinhar):
- Expandir/colapsar ramos com clique
- Zoom e pan (arrastar o mapa) — essencial se o mapa crescer
- Clique em nó com `linkTo` navega para o submapa, com transição suave e breadcrumb (ex: "Principal > Finanças") para saber onde está
- Busca por texto que destaca e centraliza o nó encontrado
- Hover mostra tooltip com detalhes extras do nó (se houver campo `notas` no JSON)
- Botão de "expandir tudo" / "colapsar tudo"

### 9.4 Responsividade
- Funcionar bem tanto em tela cheia de desktop quanto em janela menor
- Se for usar no celular também, especificar isso (muda a abordagem de zoom/pan)

### 9.5 Sugestão de stack técnica para o visual
Para atingir isso com boa qualidade sem reinventar a roda, vale considerar usar uma lib de layout/interação em vez de desenhar tudo manualmente:
- **D3.js** — mais controle visual, curva de aprendizado maior, mas o Claude já conhece bem
- **markmap** — biblioteca já pronta especificamente para mapas mentais a partir de estrutura hierárquica, visual limpo por padrão
- Bootstrap fica responsável só pelos elementos de UI ao redor (botão, barra de busca, breadcrumb), não pelo mapa em si (SVG/D3 cuida disso)

### 9.6 Exemplo de instrução de criação já incorporando isso

```
Crie o motor de renderização (index.html + engine.js + styles.css) para mapas mentais.
Estrutura de dados: [colar seção 0/2].
Requisitos visuais:
- Layout em árvore horizontal (usar D3.js tree layout)
- Paleta: primária #2563eb, neutros em cinza, destaque #f59e0b para nós com linkTo
- Fonte Inter (Google Fonts)
- Nós com sombra leve e cantos arredondados
Requisitos de interação:
- Expandir/colapsar por clique
- Zoom e pan (d3-zoom)
- Navegação entre submapas com breadcrumb no topo
- Busca por texto (input Bootstrap) que centraliza o nó encontrado
- Botões "expandir tudo" / "colapsar tudo"
Responsivo para desktop (prioridade) e tablet.
Não adicione dados de exemplo além de 2-3 nós de teste.
```

Esse nível de detalhe evita retrabalho: pedir "deixa mais bonito" depois de pronto custa muito mais token (e frustração) do que especificar direito uma vez, no início.

---

## 9. Instruções específicas para uso no Cursor

No Cursor o consumo é por token real (via API/assinatura do Cursor), então as práticas abaixo têm impacto financeiro direto — não é só "boa prática", é economia de custo.

### 8.1 Sempre referencie o arquivo explicitamente na instrução

❌ Caro: "adiciona um nó em finanças" (o Claude pode precisar buscar em qual arquivo isso está)
✅ Barato: "No arquivo `data/financas.json`, adicione..."

Se você usa `@` para referenciar arquivos no Cursor (`@data/financas.json`), ainda melhor — isso injeta só aquele arquivo no contexto, não o projeto inteiro.

### 8.2 Nunca peça "abra o projeto e veja o que falta" como instrução recorrente

Esse tipo de pedido obriga o Claude a explorar múltiplos arquivos (manifest + vários submapas) só para "se situar" — o oposto de eficiente. Prefira sempre saber (ou perguntar objetivamente) qual arquivo quer editar antes de instruir.

### 8.3 Fluxo recomendado para criar um novo submapa (ticket padrão)

```
Arquivo novo: data/[nome].json
Ação: criar submapa
Nó raiz: { "id": "1", "label": "[Nome] (raiz)", "parentId": null }
Nós iniciais: [liste aqui, se já souber]
Atualizar também:
  - data/manifest.json (adicionar entrada)
  - data/[mapa-de-origem].json → nó id=[X] recebe "linkTo": "[nome]"
```

Dar essas 3 ações juntas em uma única instrução evita 3 idas e vindas separadas (cada uma reabrindo contexto).

### 8.4 Fluxo recomendado para editar um submapa existente

```
Arquivo: data/[nome].json
Ação: [adicionar/remover/renomear/mover] nó(s)
Referência por id: [...]
Conteúdo novo (se houver): [...]
```

### 8.5 Evite pedir refatoração do `engine.js` sem necessidade

O motor de renderização deve ser tratado como estável. Só peça alterações nele quando for uma mudança de **comportamento** (ex: "quero que ao expandir um nó ele anime", "quero busca por texto no mapa"), nunca como parte de uma instrução de conteúdo. Misturar as duas coisas na mesma instrução faz o Claude reler um arquivo maior e mais complexo à toa.

### 8.6 Use um arquivo `README.md` ou regra do Cursor com o resumo deste guia

Cole um resumo das seções 0, 4, 8 e 9 deste guia em um `README.md` na raiz do projeto (ou em `.cursor/rules/mapa-mental.md`, se estiver usando Cursor Rules). Assim, você não precisa reexplicar a convenção toda vez que abrir uma sessão nova — basta referenciar "siga as regras do projeto" e o Claude já sabe a estrutura de arquivos, o padrão de ids e o formato de ticket esperado.

### 8.7 Checklist de sessão eficiente no Cursor

1. Abra apenas os arquivos relevantes para a edição (evite "select all" ou abrir a pasta inteira no contexto)
2. Use o formato de ticket (seções 8.3/8.4) em vez de pedidos narrativos
3. Commit após cada lote de mudanças
4. Só peça para o Claude "revisar" ou "explorar" o projeto quando for genuinamente necessário (ex: início de uma sessão nova após muito tempo, ou suspeita de inconsistência entre manifest e arquivos)

---

*Observação: se você estiver usando o Claude via claude.ai (chat/app), o consumo de tokens não gera cobrança variável — está incluso na assinatura. Já no Cursor, o consumo é cobrado (via assinatura com limites de uso ou API), então as práticas da seção 8 têm efeito direto no custo.*
