---
name: excalidraw-diagram
description: Gera diagramas .excalidraw com qualidade de desenho à mão (faixas/colunas numeradas, molduras tracejadas, rótulos multi-linha, setas rotuladas e vinculadas, notas) a partir de um spec YAML/JSON compacto, via script Python que calcula todo o layout e valida sobreposições. Use quando o usuário pedir um diagrama de arquitetura, fluxo ou mapa em Excalidraw onde a estrutura visual importa -- em vez de escrever o JSON do .excalidraw à mão ou depender do MCP excalidraw-architect.
---

# /excalidraw-diagram

Diagramas Excalidraw curados com ~1/4 dos tokens de escrever o JSON à mão: você escreve um
**spec** (~40-80 linhas), o script `scripts/excalidraw-gen.py` calcula coordenadas, vincula
setas e textos, e valida o layout.

**Por que não um MCP de auto-layout:** o `excalidraw-architect` foi testado e removido -- não
agrupa (sem faixas/molduras), quebra com rótulos multi-linha e sobrepõe nós.

## Fluxo

1. **Entenda o conteúdo** -- quais estágios (seções), componentes (nós), quem fala com quem (arestas).
   Se estiver recriando um `.excalidraw` existente, extraia textos e vínculos com Python
   (`containerId`, `startBinding`/`endBinding`) -- não leia o JSON bruto inteiro.
2. **Escreva o spec** (formato abaixo) no scratchpad ou ao lado do destino.
   Modelo completo: `examples/shopagent-arquitetura.yaml`.
3. **Gere:**
   ```bash
   python .claude/skills/excalidraw-diagram/scripts/excalidraw-gen.py spec.yaml -o destino.excalidraw
   ```
   Saída: uma linha de resumo + `WARN` por problema. Exit `0` = limpo, `2` = gerado com avisos,
   `1` = spec inválido. `--check-only` valida sem escrever.
4. **Corrija avisos ajustando o spec**, não o JSON gerado:
   - `edge X->Y crosses node Z` → mude o `slot` de um dos nós para alinhar origem e destino,
     ou reordene seções para que fiquem adjacentes.
   - `overlap` → dois nós com o mesmo `slot` na mesma seção.
5. **Verificação visual** -- não gere screenshots por padrão (custo de tokens). Confie no
   resumo/avisos do script e peça ao usuário para abrir o arquivo no excalidraw.com (ou na extensão
   VS Code Excalidraw) e apontar ajustes, que viram mudanças no spec.

## Formato do spec

```yaml
title: "Título"                # opcional
subtitle: "Subtítulo"          # opcional
direction: LR                  # LR = seções viram colunas (padrão) | TD = seções viram linhas
sections:                      # ordem = ordem na tela; label vira o cabeçalho da coluna/linha
  - {id: gen, label: "1. Geração de dados", color: "#1971c2"}   # color opcional
nodes:
  - id: pg
    section: gen
    label: "Postgres\nTHE LEDGER"   # \n = quebra de linha; o nó cresce para caber
    color: blue                     # yellow blue green violet red orange teal pink gray white
    slot: 0                         # posição dentro da seção; mesmo slot = mesma altura entre colunas
frames:                        # moldura tracejada com título em volta de nós da MESMA seção
  - {id: crewframe, label: "CrewAI · Haiku", nodes: [analyst, research]}
edges:                         # from/to aceitam id de nó OU de frame
  - {from: a, to: b, label: "SQL", style: dashed, color: red}  # style: solid|dashed|dotted
notes:                         # caixas de observação tracejadas no rodapé
  - text: "Nota: ...\nsegunda linha"
```

## Regras de layout (o que o script garante e o que é com você)

- **Alinhamento = `slot`.** Nós com o mesmo `slot` em seções vizinhas ficam na mesma altura e a
  seta sai reta. Sem `slot`, os nós são empilhados em ordem (0, 1, 2...).
- **Setas cruzam só entre seções adjacentes ou dentro da mesma seção.** Se A (seção 1) aponta
  para C (seção 3), a seta passa por cima da seção 2 -- o script avisa; reorganize.
- **Um nó fora da moldura, abaixo dela** (ex.: avaliador apontando para a crew) → mesma seção,
  `slot` maior que o último membro da moldura.
- Cores: uma cor por papel (dados = yellow, stores = blue/green, tools = gray, agentes = violet,
  interface = blue, qualidade = red). Arestas de "observação/meta" → `style: dashed, color: red`.
- Rótulos de aresta curtos (≤ 25 chars): o espaço entre seções cresce com o maior rótulo.

## Dependências

Python 3.10+ stdlib. `pyyaml` só se o spec for `.yaml` (spec `.json` funciona sem nada).
