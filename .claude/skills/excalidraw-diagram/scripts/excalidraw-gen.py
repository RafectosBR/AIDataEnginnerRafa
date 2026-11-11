#!/usr/bin/env python3
"""Generate a hand-quality .excalidraw file from a compact YAML/JSON spec.

The spec describes sections (columns or rows), nodes, frames, edges and notes;
this script computes every coordinate, binds arrows/labels and checks the result.

Usage:
    python excalidraw-gen.py spec.yaml -o out.excalidraw
    python excalidraw-gen.py spec.json -o out.excalidraw --check-only

Exit code 0 = written with no layout problems, 2 = written but with warnings,
1 = invalid spec.
"""
from __future__ import annotations

import argparse
import json
import random
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

# --- Visual constants (match excalidraw.com defaults, font "Excalifont") ----
CHAR_W = 0.55          # average glyph width as a fraction of font size
LINE_H = 1.25          # excalidraw lineHeight for fontFamily 1
NODE_FONT, EDGE_FONT, HEAD_FONT, FRAME_FONT, NOTE_FONT = 18, 14, 20, 14, 16
TITLE_FONT, SUBTITLE_FONT = 32, 16
PAD_X, PAD_Y = 20, 18  # inner padding of a node around its text
MIN_NODE_W = 160
SLOT_GAP = 60          # gap between nodes stacked in the same section
FRAME_PAD, FRAME_HEAD = 18, 34
MARGIN = 40

PALETTE = {  # name -> (stroke, background)
    "yellow": ("#1e1e1e", "#ffec99"), "blue": ("#1e1e1e", "#a5d8ff"),
    "green": ("#1e1e1e", "#b2f2bb"), "violet": ("#1e1e1e", "#d0bfff"),
    "red": ("#1e1e1e", "#ffc9c9"), "orange": ("#1e1e1e", "#ffd8a8"),
    "teal": ("#1e1e1e", "#96f2d7"), "pink": ("#1e1e1e", "#fcc2d7"),
    "gray": ("#1e1e1e", "#e9ecef"), "white": ("#1e1e1e", "#ffffff"),
}
EDGE_COLORS = {"default": "#1e1e1e", "red": "#c92a2a", "blue": "#1971c2",
               "green": "#2f9e44", "gray": "#868e96", "orange": "#f08c00"}


def text_size(text: str, font: int) -> tuple[float, float]:
    lines = text.split("\n")
    return max(len(l) for l in lines) * font * CHAR_W, len(lines) * font * LINE_H


@dataclass
class Box:
    id: str
    x: float = 0
    y: float = 0
    w: float = 0
    h: float = 0
    bound: list[dict[str, str]] = field(default_factory=list)

    @property
    def cx(self) -> float:
        return self.x + self.w / 2

    @property
    def cy(self) -> float:
        return self.y + self.h / 2


class Builder:
    def __init__(self, spec: dict[str, Any]) -> None:
        self.spec = spec
        self.rng = random.Random(spec.get("seed", 42))
        self.elements: list[dict[str, Any]] = []
        self.boxes: dict[str, Box] = {}
        self.node_ids: set[str] = set()
        self.warnings: list[str] = []
        self.n = 0

    # --- element factories ---------------------------------------------------
    def _id(self, prefix: str) -> str:
        self.n += 1
        return f"{prefix}{self.n}"

    def _base(self, kind: str, eid: str, x: float, y: float, w: float, h: float, **kw: Any) -> dict[str, Any]:
        el = {
            "id": eid, "type": kind, "x": x, "y": y, "width": w, "height": h, "angle": 0,
            "strokeColor": "#1e1e1e", "backgroundColor": "transparent", "fillStyle": "solid",
            "strokeWidth": 2, "strokeStyle": "solid", "roughness": 1, "opacity": 100,
            "groupIds": [], "frameId": None, "roundness": None,
            "seed": self.rng.randint(1, 2**31 - 1), "version": 1,
            "versionNonce": self.rng.randint(1, 2**31 - 1), "isDeleted": False,
            "boundElements": None, "updated": 1, "link": None, "locked": False,
        }
        el.update(kw)
        self.elements.append(el)
        return el

    def _text(self, text: str, x: float, y: float, font: int, color: str = "#1e1e1e",
              container: str | None = None, align: str = "left", w: float | None = None) -> dict[str, Any]:
        tw, th = text_size(text, font)
        return self._base(
            "text", self._id("t"), x, y, w if w is not None else tw, th, strokeColor=color,
            text=text, originalText=text, fontSize=font, fontFamily=1, textAlign=align,
            verticalAlign="middle" if container else "top", containerId=container,
            lineHeight=LINE_H, autoResize=True)

    def _rect(self, box: Box, stroke: str, bg: str, style: str = "solid") -> dict[str, Any]:
        return self._base("rectangle", box.id, box.x, box.y, box.w, box.h, strokeColor=stroke,
                          backgroundColor=bg, strokeStyle=style, roundness={"type": 3})

    # --- layout ----------------------------------------------------------------
    def build(self) -> list[dict[str, Any]]:
        s = self.spec
        lr = s.get("direction", "LR").upper() == "LR"
        sections = s["sections"]
        nodes = s.get("nodes", [])
        frames = s.get("frames", [])
        sec_ids = [sec["id"] for sec in sections]
        frame_of = {nid: fr for fr in frames for nid in fr["nodes"]}

        for nd in nodes:
            if nd["section"] not in sec_ids:
                raise ValueError(f"node {nd['id']}: unknown section {nd['section']!r}")
            tw, th = text_size(nd["label"], NODE_FONT)
            nd["_w"], nd["_h"] = max(MIN_NODE_W, tw + 2 * PAD_X), th + 2 * PAD_Y

        # Slot = position inside the section; explicit "slot" aligns nodes across sections.
        per_sec: dict[str, list[dict[str, Any]]] = {sid: [] for sid in sec_ids}
        for nd in nodes:
            per_sec[nd["section"]].append(nd)
        for sid, lst in per_sec.items():
            nxt = 0
            for nd in lst:
                nd["_slot"] = nd.get("slot", nxt)
                nxt = nd["_slot"] + 1

        # Cross-axis pitch: one grid for all sections so equal slots line up.
        cross = "_h" if lr else "_w"
        n_slots = max((nd["_slot"] for nd in nodes), default=0) + 1
        slot_size = [0.0] * n_slots
        for nd in nodes:
            slot_size[nd["_slot"]] = max(slot_size[nd["_slot"]], nd[cross])
        gap = SLOT_GAP + (FRAME_HEAD if frames else 0)
        slot_pos, acc = [], 0.0
        for size in slot_size:
            slot_pos.append(acc)
            acc += size + gap

        edge_label_len = max((len(e.get("label", "")) for e in s.get("edges", [])), default=0)
        sec_gap = max(110, min(300, edge_label_len * EDGE_FONT * CHAR_W + 50))

        # Header block (title/subtitle)
        y = MARGIN / 4
        if s.get("title"):
            self._text(s["title"], MARGIN, y, TITLE_FONT)
            y += TITLE_FONT * LINE_H + 5
        if s.get("subtitle"):
            self._text(s["subtitle"], MARGIN, y, SUBTITLE_FONT, "#495057")
            y += SUBTITLE_FONT * LINE_H
        top = y + 35

        main = MARGIN  # running coordinate along the section axis
        for sec in sections:
            members = per_sec[sec["id"]]
            has_frame = any(nd["id"] in frame_of for nd in members)
            fpad = FRAME_PAD if has_frame else 0
            head_w, head_h = text_size(sec["label"], HEAD_FONT)
            if lr:
                col_w = max([nd["_w"] for nd in members] + [head_w - 2 * fpad, MIN_NODE_W])
                self._text(sec["label"], main, top, HEAD_FONT, sec.get("color", "#1971c2"))
                grid0 = top + head_h + 25 + (FRAME_HEAD if frames else 0)
                for nd in members:
                    sz = slot_size[nd["_slot"]]
                    self.boxes[nd["id"]] = Box(nd["id"], main + fpad, grid0 + slot_pos[nd["_slot"]] + (sz - nd["_h"]) / 2, col_w, nd["_h"])
                main += col_w + 2 * fpad + sec_gap
            else:
                row_h = max([nd["_h"] for nd in members] + [40])
                self._text(sec["label"], MARGIN, main, HEAD_FONT, sec.get("color", "#1971c2"))
                grid0 = MARGIN + (FRAME_HEAD if frames else 0)
                y0 = main + head_h + 15 + (FRAME_HEAD if has_frame else 0)
                for nd in members:
                    sz = slot_size[nd["_slot"]]
                    self.boxes[nd["id"]] = Box(nd["id"], grid0 + slot_pos[nd["_slot"]] + (sz - nd["_w"]) / 2, y0, nd["_w"], row_h)
                main = y0 + row_h + fpad + sec_gap * 0.6
        self.node_ids = {nd["id"] for nd in nodes}

        # Frames: drawn first (behind nodes), sized around their members.
        frame_els = []
        for fr in frames:
            mem = [self.boxes[i] for i in fr["nodes"]]
            x0 = min(b.x for b in mem) - FRAME_PAD
            y0 = min(b.y for b in mem) - FRAME_HEAD
            x1 = max(b.x + b.w for b in mem) + FRAME_PAD
            y1 = max(b.y + b.h for b in mem) + FRAME_PAD
            box = Box(fr["id"], x0, y0, x1 - x0, y1 - y0)
            self.boxes[fr["id"]] = box
            frame_els.append((box, fr))
        for box, fr in frame_els:
            self._rect(box, "#868e96", "#f8f9fa", "dashed")
            if fr.get("label"):
                self._text(fr["label"], box.x + 12, box.y + 9, FRAME_FONT, "#495057")

        for nd in nodes:
            stroke, bg = PALETTE.get(nd.get("color", "white"), PALETTE["white"])
            box = self.boxes[nd["id"]]
            rect = self._rect(box, stroke, bg)
            t = self._text(nd["label"], box.x + PAD_X / 2, box.y, NODE_FONT, container=box.id,
                           align="center", w=box.w - PAD_X)
            t["y"] = box.cy - t["height"] / 2
            box.bound.append({"type": "text", "id": t["id"]})
            rect["boundElements"] = box.bound

        for e in s.get("edges", []):
            self._edge(e)

        # Notes: stacked under everything.
        bottom = max(b.y + b.h for b in self.boxes.values()) + 40
        for note in s.get("notes", []):
            tw, th = text_size(note["text"], NOTE_FONT)
            box = Box(self._id("n"), MARGIN, bottom, tw + 2 * PAD_X, th + 2 * PAD_Y)
            rect = self._rect(box, "#f08c00", "#fff9db", "dashed")
            t = self._text(note["text"], box.x + PAD_X, box.y + PAD_Y, NOTE_FONT, container=box.id, w=tw)
            rect["boundElements"] = [{"type": "text", "id": t["id"]}]
            bottom += box.h + 20

        self._check()
        return self.elements

    def _edge(self, e: dict[str, Any]) -> None:
        for end in ("from", "to"):
            if e[end] not in self.boxes:
                raise ValueError(f"edge {e['from']}->{e['to']}: unknown id {e[end]!r}")
        a, b = self.boxes[e["from"]], self.boxes[e["to"]]
        g = 6
        h_sep = a.x + a.w <= b.x or b.x + b.w <= a.x
        v_sep = a.y + a.h <= b.y or b.y + b.h <= a.y
        if h_sep and (not v_sep or abs(b.cx - a.cx) >= abs(b.cy - a.cy)):
            ov0, ov1 = max(a.y, b.y), min(a.y + a.h, b.y + b.h)  # straight if rows overlap
            ya = yb = (ov0 + ov1) / 2 if ov1 - ov0 > 20 else None
            ya = ya if ya is not None else a.cy
            yb = yb if yb is not None else b.cy
            xa, xb = (a.x + a.w + g, b.x - g) if b.cx > a.cx else (a.x - g, b.x + b.w + g)
        else:
            ov0, ov1 = max(a.x, b.x), min(a.x + a.w, b.x + b.w)
            xa = xb = (ov0 + ov1) / 2 if ov1 - ov0 > 20 else None
            xa = xa if xa is not None else a.cx
            xb = xb if xb is not None else b.cx
            ya, yb = (a.y + a.h + g, b.y - g) if b.cy > a.cy else (a.y - g, b.y + b.h + g)
        style = e.get("style", "solid")
        aid = self._id("a")
        arrow = self._base(
            "arrow", aid, xa, ya, abs(xb - xa), abs(yb - ya),
            strokeColor=EDGE_COLORS.get(e.get("color", "default"), e.get("color", "#1e1e1e")),
            strokeStyle=style, roundness={"type": 2}, points=[[0, 0], [xb - xa, yb - ya]],
            lastCommittedPoint=None, startArrowhead=None, endArrowhead="arrow", elbowed=False,
            startBinding={"elementId": a.id, "focus": 0, "gap": g},
            endBinding={"elementId": b.id, "focus": 0, "gap": g})
        a.bound.append({"type": "arrow", "id": aid})
        b.bound.append({"type": "arrow", "id": aid})
        if e.get("label"):
            tw, th = text_size(e["label"], EDGE_FONT)
            t = self._text(e["label"], (xa + xb) / 2 - tw / 2, (ya + yb) / 2 - th / 2, EDGE_FONT,
                           container=aid, align="center")
            arrow["boundElements"] = [{"type": "text", "id": t["id"]}]
        e["_seg"] = (xa, ya, xb, yb)

    def _check(self) -> None:
        nodes = [self.boxes[i] for i in self.node_ids]
        for i, p in enumerate(nodes):
            for q in nodes[i + 1:]:
                if p.x < q.x + q.w and q.x < p.x + p.w and p.y < q.y + q.h and q.y < p.y + p.h:
                    self.warnings.append(f"overlap: {p.id} x {q.id}")
        for e in self.spec.get("edges", []):
            xa, ya, xb, yb = e["_seg"]
            for nb in nodes:
                if nb.id in (e["from"], e["to"]):
                    continue
                for k in range(1, 40):
                    px, py = xa + (xb - xa) * k / 40, ya + (yb - ya) * k / 40
                    if nb.x + 2 < px < nb.x + nb.w - 2 and nb.y + 2 < py < nb.y + nb.h - 2:
                        self.warnings.append(f"edge {e['from']}->{e['to']} crosses node {nb.id}")
                        break


def load_spec(path: Path) -> dict[str, Any]:
    raw = path.read_text(encoding="utf-8")
    if path.suffix.lower() in (".yaml", ".yml"):
        import yaml  # optional dependency, only for YAML specs
        return yaml.safe_load(raw)
    return json.loads(raw)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("spec", type=Path)
    ap.add_argument("-o", "--output", type=Path, help="default: <spec>.excalidraw")
    ap.add_argument("--check-only", action="store_true", help="validate layout without writing")
    args = ap.parse_args()
    try:
        builder = Builder(load_spec(args.spec))
        elements = builder.build()
    except (KeyError, ValueError) as exc:
        print(f"invalid spec: {exc}", file=sys.stderr)
        return 1
    out = args.output or args.spec.with_suffix(".excalidraw")
    if not args.check_only:
        doc = {"type": "excalidraw", "version": 2, "source": "https://excalidraw.com",
               "elements": elements,
               "appState": {"gridSize": None, "viewBackgroundColor": "#ffffff"}, "files": {}}
        out.write_text(json.dumps(doc, ensure_ascii=False, indent=1), encoding="utf-8")
    xs = [el["x"] + el["width"] for el in elements]
    ys = [el["y"] + el["height"] for el in elements]
    print(f"{'checked' if args.check_only else 'wrote ' + str(out)}: {len(builder.node_ids)} nodes, "
          f"{len(builder.spec.get('edges', []))} edges, canvas {int(max(xs))}x{int(max(ys))}px")
    for w in builder.warnings:
        print(f"WARN {w}")
    return 2 if builder.warnings else 0


if __name__ == "__main__":
    sys.exit(main())
