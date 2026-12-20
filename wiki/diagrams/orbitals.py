"""Electron-configuration drawings: the Aufbau diagonal chart and orbital box diagrams.

The diagonal (Aufbau) filling chart:

```orbitals
chart: aufbau
stop: 3d          # optional: subshells up to here are highlighted (e.g. where Zn ends)
rows: 7           # optional: number of shells shown (default 7)
caption: optional
```

Orbital box notation (one group per subshell; electrons fill by Hund's rule):

```orbitals
boxes:
  - {sub: 3d, e: 10}
  - {sub: 4s, e: 2}
  - {sub: 2p, e: 4, arrows: [ud, u, u]}   # optional: set each box yourself (u, d, ud or "")
  - {sub: 2p, e: 3, arrows: [ud, u, ""], wrong: true}   # crossed-out example
  - {sub: 2p, e: 3, label: "custom label under the boxes"}
caption: optional
```
"""
from __future__ import annotations

import math

from ._svg import FONT, BBox, DiagramError, arrow, as_list, figure, line, rich, svg_wrap

L_OF = {"s": 0, "p": 1, "d": 2, "f": 3}
SIZE = {"s": 1, "p": 3, "d": 5, "f": 7}
HALO = ' style="paint-order:stroke;stroke:var(--dg-bg);stroke-width:5px;stroke-linejoin:round"'


def _parse_sub(s):
    s = str(s).strip()
    if len(s) < 2 or not s[:-1].isdigit() or s[-1] not in L_OF:
        raise DiagramError(f"orbitals: subshell names look like 1s, 2p, 3d or 4f (got {s!r})")
    n, l = int(s[:-1]), L_OF[s[-1]]
    if l >= n:
        raise DiagramError(f"orbitals: there is no {s} subshell")
    return n, l


def _chart(data):
    rows = int(data.get("rows", 7))
    if not 1 <= rows <= 7:
        raise DiagramError("orbitals: rows must be 1–7")
    CW, RH = 78.0, 44.0
    subs = [(n, l) for n in range(1, rows + 1) for l in range(min(4, n))]
    order = sorted(subs, key=lambda nl: (nl[0] + nl[1], nl[0]))
    stop = _parse_sub(data["stop"]) if data.get("stop") else None
    if stop and stop not in subs:
        raise DiagramError("orbitals: stop must be one of the subshells in the chart")
    filled = set(order[: order.index(stop) + 1]) if stop else set()
    pos = {(n, l): (l * CW, (n - 1) * RH) for n, l in subs}
    out, bb = [], BBox()
    # diagonals: one per value of n + l, drawn from top-right to bottom-left
    ux, uy = CW, RH
    norm = math.hypot(ux, uy)
    ux, uy = ux / norm, -uy / norm          # unit vector pointing up-right
    k_values = sorted({n + l for n, l in subs})
    for i, k in enumerate(k_values, 1):
        diag = sorted([nl for nl in subs if sum(nl) == k], key=lambda nl: nl[1])
        (x0, y0), (x1, y1) = pos[diag[0]], pos[diag[-1]]
        sx, sy = x1 + ux * 34, y1 - 5 + uy * 34
        ex, ey = x0 - ux * 34, y0 - 5 - uy * 34
        dim = bool(filled) and not any(nl in filled for nl in diag)
        stroke, head, txt = (("dg-muted", "dg-muted-text", "dg-text dg-muted-text") if dim
                             else ("dg-accent", "dg-accent-fill", "dg-text dg-accent-text"))
        out.append(arrow(sx, sy, ex, ey, cls=stroke, head_cls=head, width=1.5, size=7))
        cx, cy = sx + ux * 13, sy + uy * 13
        out.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="9" class="dg-particle {stroke}" stroke-width="1.3"/>')
        out.append(rich(str(i), cx, cy + 4, FONT * 0.72, "middle", txt, chem=False, weight="700"))
        bb.add_rect(min(ex, cx) - 10, min(cy, ey) - 10, max(sx, cx) + 10, max(ey, cy) + 10)
    for (n, l), (x, y) in pos.items():
        name = f"{n}{'spdf'[l]}^{{{2 * SIZE['spdf'[l]]}}}"
        hot = (n, l) in filled
        cls = "dg-text dg-c1-text" if hot else ("dg-text dg-muted-text" if filled else "dg-text")
        out.append(rich(name, x, y, FONT * 1.05, "middle", cls, chem=False,
                        weight="700" if hot else "600", extra=HALO))
        bb.add_text(name, x, y, FONT * 1.05, "middle")
    svg = svg_wrap("".join(out), bb, pad=10, label=data.get("caption") or "Aufbau filling order chart")
    return figure(svg, "orbitals", data.get("caption"))


def _up(x, y0, y1):
    return arrow(x, y1, x, y0, cls="dg-ink", head_cls="dg-ink-fill", width=1.6, size=6)


def _boxes(data):
    groups = as_list(data["boxes"])
    BW, BH, GAP = 28.0, 32.0, 30.0
    out, bb, x = [], BBox(), 0.0
    for g in groups:
        if not isinstance(g, dict) or "sub" not in g:
            raise DiagramError("orbitals: each box group looks like {sub: 2p, e: 3}")
        n, l = _parse_sub(g["sub"])
        kind = "spdf"[l]
        k = SIZE[kind]
        e = int(g.get("e", 0))
        if not 0 <= e <= 2 * k:
            raise DiagramError(f"orbitals: {g['sub']} holds 0–{2 * k} electrons (got {e})")
        if g.get("arrows") is not None:
            boxes = [str(a or "") for a in as_list(g["arrows"])]
            if len(boxes) != k or any(b not in ("", "u", "d", "ud", "du") for b in boxes):
                raise DiagramError(f"orbitals: arrows for {g['sub']} needs {k} entries, each u, d, ud or \"\"")
        else:  # Hund's rule: one up arrow in every box first, then pair up
            boxes = ["u" if i < e else "" for i in range(k)]
            for i in range(max(0, e - k)):
                boxes[i] = "ud"
        for i, b in enumerate(boxes):
            bx = x + i * BW
            out.append(f'<rect x="{bx:.1f}" y="0" width="{BW:.1f}" height="{BH:.1f}" class="dg-paper" stroke-width="1.6"/>')
            if "u" in b:
                ax = bx + BW / 2 - (5 if "d" in b else 0)
                out.append(_up(ax, 5, BH - 5))
            if "d" in b:
                ax = bx + BW / 2 + (5 if "u" in b else 0)
                out.append(arrow(ax, 5, ax, BH - 5, cls="dg-ink", head_cls="dg-ink-fill", width=1.6, size=6))
        w = k * BW
        if g.get("wrong"):
            out.append(line(x - 4, -4, x + w + 4, BH + 4, "dg-c2", 2.2))
            out.append(line(x - 4, BH + 4, x + w + 4, -4, "dg-c2", 2.2))
        label = str(g.get("label") or f"{n}{kind}^{{{e}}}")
        out.append(rich(label, x + w / 2, BH + 22, FONT, "middle", "dg-text dg-c2-text" if g.get("wrong") else "dg-text", chem=False, weight="600"))
        bb.add_rect(x - 6, -6, x + w + 6, BH + 6)
        bb.add_text(label, x + w / 2, BH + 22, FONT, "middle")
        x += w + GAP
    svg = svg_wrap("".join(out), bb, pad=10, label=data.get("caption") or "orbital box diagram")
    return figure(svg, "orbitals", data.get("caption"))


def render(data: dict, **_) -> str:
    if not isinstance(data, dict):
        raise DiagramError("orbitals: expected `chart: aufbau` or a `boxes:` list")
    if data.get("chart") == "aufbau":
        return _chart(data)
    if data.get("boxes"):
        return _boxes(data)
    raise DiagramError("orbitals: use `chart: aufbau` or a `boxes:` list")
