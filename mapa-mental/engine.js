// Motor de renderização do mapa mental -- ver prompts/meusPrompts/guia-instrucoes-mapa-mental-llm.md
// Este arquivo é estável: só deve ser alterado para mudar COMPORTAMENTO (nunca para adicionar
// conteúdo -- conteúdo vive exclusivamente em data/*.json).

(function () {
  "use strict";

  const DX = 100;  // espaçamento vertical entre nós irmãos (labels autoexplicativos = cards mais altos)
  const DY = 360;  // espaçamento horizontal entre níveis de profundidade (cards mais largos)
  const DURATION = 300;

  const state = {
    manifest: null,
    mapsCache: {},
    currentMapId: null,
    root: null,
    breadcrumb: [],
  };

  const svg = d3.select("#map-svg");
  const viewport = svg.append("g").attr("class", "viewport");

  const zoomBehavior = d3
    .zoom()
    .scaleExtent([0.2, 2.5])
    .on("zoom", (event) => viewport.attr("transform", event.transform));

  svg.call(zoomBehavior);

  const treeLayout = d3
    .tree()
    .nodeSize([DX, DY])
    .separation((a, b) => {
      // espaçamento proporcional à ALTURA REAL de cada nó (card + barra "aula", quando houver) --
      // sem isso, ramos com barra de aula (mais altos) sobrepõem os irmãos vizinhos, já que
      // nodeSize() sozinho assume altura fixa igual pra todo mundo.
      const ha = (a._dim && a._dim.totalHeight) || 60;
      const hb = (b._dim && b._dim.totalHeight) || 60;
      const needed = (ha + hb) / 2 + 20;
      const factor = a.parent === b.parent ? 1 : 1.3;
      return (needed * factor) / DX;
    });
  const linkGenerator = d3
    .linkHorizontal()
    .x((d) => d.y)
    .y((d) => d.x);

  // ---------- utilidades ----------

  function escapeHtml(str) {
    return String(str)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;");
  }

  function normalize(str) {
    return String(str)
      .normalize("NFD")
      .replace(/[̀-ͯ]/g, "")
      .toLowerCase();
  }

  function nodeSize(label) {
    const len = label.length;
    // largura cresce com raiz quadrada do tamanho (evita caixas absurdamente largas em labels
    // longos); altura estima nº de linhas a partir da largura, com folga pra não cortar texto
    const width = Math.min(320, Math.max(140, Math.round(Math.sqrt(len) * 27)));
    const charsPerLine = Math.max(8, Math.floor((width - 24) / 6.8));
    const lines = Math.max(1, Math.ceil(len / charsPerLine));
    const height = Math.min(160, Math.max(38, lines * 18 + 22));
    return { width, height };
  }

  // Dimensões completas do nó, incluindo a barra "aula" quando presente -- usado tanto pro
  // layout (separation acima) quanto pro render (nodeEnter.each abaixo), pra nunca desincronizar.
  function nodeMetrics(data) {
    const { width, height } = nodeSize(data.label);
    if (!data.aula) return { width, height, aulaHeight: 0, gap: 0, totalHeight: height };
    const aulaCharsPerLine = Math.max(8, Math.floor((width - 20) / 6.6));
    const aulaLines = Math.max(1, Math.ceil(data.aula.length / aulaCharsPerLine));
    const aulaHeight = aulaLines * 15 + 14;
    const gap = 3;
    return { width, height, aulaHeight, gap, totalHeight: height + gap + aulaHeight };
  }

  const LEVEL_CYCLE = 5; // quantidade de cores no ciclo de profundidade (ver :root em styles.css)

  function levelClass(depth) {
    // depth 0 = raiz (classe .root própria); demais ciclam entre lvl-1..lvl-N
    return depth > 0 ? "lvl-" + (((depth - 1) % LEVEL_CYCLE) + 1) : "";
  }

  function nodeClass(d) {
    const classes = ["node"];
    if (d.depth === 0) classes.push("root");
    else classes.push(levelClass(d.depth));
    if (d.children || d._children) classes.push("has-children");
    if (d.data.linkTo) classes.push("node-link");
    if (d.data.cor) classes.push("node-custom");
    return classes.join(" ");
  }

  function linkClass(d) {
    return "link " + levelClass(d.target.depth);
  }

  async function fetchJSON(url) {
    const res = await fetch(url);
    if (!res.ok) throw new Error("Falha ao carregar " + url + " (" + res.status + ")");
    return res.json();
  }

  async function loadMapData(mapId) {
    if (state.mapsCache[mapId]) return state.mapsCache[mapId];
    const entry = state.manifest.mapas.find((m) => m.id === mapId);
    if (!entry) throw new Error("Mapa não encontrado no manifest: " + mapId);
    const data = await fetchJSON(entry.arquivo);
    state.mapsCache[mapId] = data;
    return data;
  }

  // Converte lista plana {id, label, parentId, linkTo?, cor?, notas?} em árvore aninhada.
  function buildHierarchyData(nodes) {
    const byId = new Map(nodes.map((n) => [n.id, { ...n, children: [] }]));
    let root = null;
    byId.forEach((n) => {
      if (n.parentId === null || n.parentId === undefined) {
        root = n;
      } else {
        const parent = byId.get(n.parentId);
        if (parent) parent.children.push(n);
      }
    });
    byId.forEach((n) => {
      if (n.children.length === 0) delete n.children;
    });
    return root;
  }

  function resetZoomView() {
    const container = document.getElementById("map-container");
    const height = container.clientHeight || 600;
    const transform = d3.zoomIdentity.translate(90, height / 2).scale(1);
    svg.call(zoomBehavior.transform, transform);
  }

  // ---------- render ----------

  function update(source) {
    treeLayout(state.root);
    const nodes = state.root.descendants();
    const links = state.root.links();

    const node = viewport.selectAll("g.node").data(nodes, (d) => d.data.id);

    const nodeEnter = node
      .enter()
      .append("g")
      .attr("class", nodeClass)
      .attr("transform", () => `translate(${source.y0 ?? source.y},${source.x0 ?? source.x})`)
      .on("click", (event, d) => onNodeClick(d));

    nodeEnter.each(function (d) {
      const { width, height, aulaHeight, totalHeight } = d._dim;
      const g = d3.select(this);

      if (d.data.aula) {
        // ramo principal com rodapé de "aula de origem" (nome completo) -- ref: evidencia.png
        const fo = g
          .append("foreignObject")
          .attr("width", width)
          .attr("height", totalHeight)
          .attr("x", -width / 2)
          .attr("y", -totalHeight / 2);

        const wrapper = fo.append("xhtml:div").attr("class", "node-wrapper");

        wrapper
          .append("div")
          .attr("class", "node-card")
          .style("height", height + "px")
          .attr("title", d.data.notas || null)
          .style("background", d.data.cor || null)
          .style("border-color", d.data.cor || null)
          .html(
            escapeHtml(d.data.label) +
              (d.data.linkTo ? ' <span class="link-icon">\u{1F517}</span>' : "")
          );

        wrapper
          .append("div")
          .attr("class", "node-aula-tag")
          .style("height", aulaHeight + "px")
          .text(d.data.aula);
      } else {
        const fo = g
          .append("foreignObject")
          .attr("width", width)
          .attr("height", height)
          .attr("x", -width / 2)
          .attr("y", -height / 2);
        fo.append("xhtml:div")
          .attr("class", "node-card")
          .attr("title", d.data.notas || null)
          .style("background", d.data.cor || null)
          .style("border-color", d.data.cor || null)
          .html(
            escapeHtml(d.data.label) +
              (d.data.linkTo ? ' <span class="link-icon">\u{1F517}</span>' : "")
          );
      }
    });

    const nodeMerge = nodeEnter.merge(node);
    nodeMerge.attr("class", nodeClass);
    nodeMerge
      .transition()
      .duration(DURATION)
      .attr("transform", (d) => `translate(${d.y},${d.x})`);

    node
      .exit()
      .transition()
      .duration(DURATION)
      .attr("transform", () => `translate(${source.y},${source.x})`)
      .remove();

    const link = viewport.selectAll("path.link").data(links, (d) => d.target.data.id);

    const linkEnter = link
      .enter()
      .insert("path", "g.node")
      .attr("class", linkClass)
      .attr("d", () => {
        const o = { x: source.x0 ?? source.x, y: source.y0 ?? source.y };
        return linkGenerator({ source: o, target: o });
      });

    linkEnter
      .merge(link)
      .attr("class", linkClass)
      .transition()
      .duration(DURATION)
      .attr("d", linkGenerator);

    link
      .exit()
      .transition()
      .duration(DURATION)
      .attr("d", () => {
        const o = { x: source.x, y: source.y };
        return linkGenerator({ source: o, target: o });
      })
      .remove();

    nodes.forEach((d) => {
      d.x0 = d.x;
      d.y0 = d.y;
    });
  }

  function onNodeClick(d) {
    if (d.data.linkTo) {
      goToSubmap(d.data.linkTo, d.data.label);
      return;
    }
    if (d.children) {
      d._children = d.children;
      d.children = null;
    } else if (d._children) {
      d.children = d._children;
      d._children = null;
    } else {
      return; // folha sem filhos -- nada a fazer
    }
    update(d);
  }

  // ---------- navegação entre mapas ----------

  async function renderMapCore(mapId) {
    const data = await loadMapData(mapId);
    document.getElementById("map-title").textContent = data.nome || mapId;
    // ids só são únicos dentro de um mesmo mapa -- ao trocar de mapa, limpa o DOM antes de
    // desenhar de novo, pra evitar colisão de chave (d.data.id) reaproveitando nós de outro mapa.
    viewport.selectAll("*").remove();
    const rootData = buildHierarchyData(data.nodes);
    const root = d3.hierarchy(rootData);
    root.each((d) => {
      d._dim = nodeMetrics(d.data);
    });
    root.x0 = 0;
    root.y0 = 0;
    state.root = root;
    state.currentMapId = mapId;
    resetZoomView();
    update(root);
    return data;
  }

  function renderBreadcrumb() {
    const nav = document.getElementById("breadcrumb");
    nav.innerHTML = "";
    state.breadcrumb.forEach((entry, i) => {
      if (i > 0) {
        const sep = document.createElement("span");
        sep.className = "sep";
        sep.textContent = " › ";
        nav.appendChild(sep);
      }
      if (i === state.breadcrumb.length - 1) {
        const span = document.createElement("span");
        span.className = "current";
        span.textContent = entry.label;
        nav.appendChild(span);
      } else {
        const btn = document.createElement("button");
        btn.type = "button";
        btn.textContent = entry.label;
        btn.addEventListener("click", () => goToBreadcrumbIndex(i));
        nav.appendChild(btn);
      }
    });
  }

  async function goToSubmap(mapId, fallbackLabel) {
    const data = await renderMapCore(mapId);
    state.breadcrumb.push({ id: mapId, label: data.nome || fallbackLabel });
    renderBreadcrumb();
  }

  async function goToBreadcrumbIndex(i) {
    state.breadcrumb = state.breadcrumb.slice(0, i + 1);
    await renderMapCore(state.breadcrumb[i].id);
    renderBreadcrumb();
  }

  async function goHome() {
    const rootId = state.manifest.mapaRaiz;
    const data = await renderMapCore(rootId);
    state.breadcrumb = [{ id: rootId, label: data.nome }];
    renderBreadcrumb();
  }

  // ---------- busca ----------

  function centerOnNode(d) {
    const container = document.getElementById("map-container");
    const w = container.clientWidth || 800;
    const h = container.clientHeight || 600;
    const transform = d3.zoomIdentity.translate(w / 2 - d.y, h / 2 - d.x).scale(1);
    svg.transition().duration(400).call(zoomBehavior.transform, transform);

    const sel = viewport.selectAll("g.node").filter((n) => n.data.id === d.data.id);
    sel.classed("highlight", true);
    setTimeout(() => sel.classed("highlight", false), 1800);
  }

  // Busca recursiva que também olha dentro de ramos colapsados (_children) -- .descendants()
  // do d3-hierarchy só enxerga `children` visíveis, então não bastaria para achar nós ocultos.
  function findDeep(node, predicate) {
    if (predicate(node)) return node;
    const kids = node.children || node._children;
    if (kids) {
      for (const child of kids) {
        const found = findDeep(child, predicate);
        if (found) return found;
      }
    }
    return null;
  }

  function searchAndFocus(term) {
    if (!term || !term.trim()) return;
    const target = normalize(term);
    const match = findDeep(state.root, (d) => normalize(d.data.label).includes(target));
    if (!match) return;

    let expanded = false;
    let p = match.parent;
    while (p) {
      if (p._children) {
        p.children = p._children;
        p._children = null;
        expanded = true;
      }
      p = p.parent;
    }

    if (expanded) {
      update(match);
      setTimeout(() => centerOnNode(match), DURATION + 20);
    } else {
      centerOnNode(match);
    }
  }

  // ---------- eventos da toolbar ----------

  document.getElementById("search-input").addEventListener("keydown", (e) => {
    if (e.key === "Enter") searchAndFocus(e.target.value);
  });

  document.getElementById("btn-expand-all").addEventListener("click", () => {
    state.root.each((d) => {
      if (d._children) {
        d.children = d._children;
        d._children = null;
      }
    });
    update(state.root);
  });

  document.getElementById("btn-collapse-all").addEventListener("click", () => {
    state.root.each((d) => {
      if (d.depth > 0 && d.children) {
        d._children = d.children;
        d.children = null;
      }
    });
    update(state.root);
  });

  document.getElementById("btn-home").addEventListener("click", () => goHome());

  // ---------- inicialização ----------

  async function init() {
    try {
      state.manifest = await fetchJSON("data/manifest.json");
      const data = await renderMapCore(state.manifest.mapaRaiz);
      state.breadcrumb = [{ id: state.manifest.mapaRaiz, label: data.nome }];
      renderBreadcrumb();
    } catch (err) {
      console.error(err);
      document.getElementById("empty-state").classList.remove("hidden");
      document.getElementById("empty-state").querySelector("p").textContent =
        "Erro ao carregar o mapa: " + err.message + " -- sirva a pasta via um servidor local (ver README.md).";
    }
  }

  init();
})();
