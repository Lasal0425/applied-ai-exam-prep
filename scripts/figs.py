"""SVG figure generators for the Applied AI question bank. All colours come from CSS variables."""
import math
from html import escape as esc

def svg(w, h, body, label=""):
    return (f'<svg viewBox="0 0 {w} {h}" width="{w}" style="max-width:100%;height:auto" role="img" '
            f'aria-label="{esc(label)}" xmlns="http://www.w3.org/2000/svg">{body}</svg>')

def T(x, y, s, size=14, anchor="middle", weight="400", cls="t"):
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}" font-weight="{weight}" class="{cls}">{esc(str(s))}</text>'

def L(x1, y1, x2, y2, cls="ln", extra=""):
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" class="{cls}" {extra}/>'

ARROW_DEF = ('<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
             '<path d="M0,0 L10,5 L0,10 z" class="fillink"/></marker></defs>')

# ---------------------------------------------------------------- game trees
def _norm(t, kind):
    """nested lists -> node dicts. kind alternates max/min. leaves are numbers or (value,) """
    if isinstance(t, (int, float, str)):
        return {"t": "leaf", "v": t, "c": []}
    if isinstance(t, dict):
        t = dict(t)
        t["c"] = [(lab, _norm(ch, "min" if t["t"] == "max" else "max") if not isinstance(ch, dict) else _norm(ch, ch["t"]))
                  for lab, ch in t["c"]]
        return t
    nxt = "min" if kind == "max" else "max"
    return {"t": kind, "v": None, "c": [(None, _norm(ch, nxt)) for ch in t]}

def _label(node, style, prefix=""):
    """assign edge labels: style 'A' -> A1, A11..; 'letters' -> a,b,c in preorder; None -> none"""
    counter = [0]
    def rec(n, pre):
        for i, (lab, ch) in enumerate(n["c"]):
            if lab is None:
                if style == "A":
                    lab = (pre + str(i + 1)) if pre else "A" + str(i + 1)
                elif style == "letters":
                    lab = "abcdefghijklmnopqrstuvwxyz"[counter[0]]; counter[0] += 1
                else:
                    lab = ""
            n["c"][i] = (lab, ch)
            rec(ch, lab if style == "A" else "")
    rec(node, prefix)

def game_tree(tree, root="max", labels="A", values=None, w=None, leafbox=True, title=""):
    node = _norm(tree, root)
    _label(node, labels)
    # layout
    leaves = []
    def depth(n):
        return 0 if not n["c"] else 1 + max(depth(c) for _, c in n["c"])
    D = depth(node)
    def collect(n):
        if not n["c"]:
            leaves.append(n)
        for _, c in n["c"]:
            collect(c)
    collect(node)
    nl = len(leaves)
    gap = 62 if nl > 8 else 74
    W = w or max(360, nl * gap + 40)
    lv = 105 if D <= 2 else 92
    H = D * lv + 80
    for i, lf in enumerate(leaves):
        lf["x"] = 20 + gap / 2 + i * ((W - 40 - gap) / max(1, nl - 1)) if nl > 1 else W / 2
    def place(n, d):
        n["y"] = 34 + d * lv
        for _, c in n["c"]:
            place(c, d + 1)
        if n["c"]:
            n["x"] = sum(c["x"] for _, c in n["c"]) / len(n["c"])
    place(node, 0)
    out = []
    def draw(n):
        for lab, c in n["c"]:
            out.append(L(n["x"], n["y"] + 12, c["x"], c["y"] - 14))
            if lab:
                mx, my = (n["x"] + c["x"]) / 2, (n["y"] + c["y"]) / 2
                dx = -14 if c["x"] < n["x"] - 1 else (14 if c["x"] > n["x"] + 1 else 14)
                out.append(T(mx + dx, my, lab, 13, "middle", "600", "t lab"))
            draw(c)
        x, y = n["x"], n["y"]
        if n["t"] == "max":
            out.append(f'<polygon points="{x},{y-16} {x-17},{y+13} {x+17},{y+13}" class="maxn"/>')
        elif n["t"] == "min":
            out.append(f'<polygon points="{x},{y+16} {x-17},{y-13} {x+17},{y-13}" class="minn"/>')
        elif n["t"] == "chance":
            out.append(f'<circle cx="{x}" cy="{y}" r="15" class="chn"/>')
        else:
            if leafbox:
                out.append(f'<rect x="{x-19}" y="{y-14}" width="38" height="28" rx="3" class="leafn"/>')
                out.append(T(x, y + 5, n["v"], 14, weight="600"))
            else:
                out.append(f'<polygon points="{x},{y-14} {x-14},{y+11} {x+14},{y+11}" class="maxn"/>')
                out.append(T(x, y + 31, n["v"], 14, weight="700"))
        if n.get("show"):
            out.append(T(x + 26, y + 5, n["show"], 13, "start", "700"))
    draw(node)
    leg = ('<g font-size="12">'
           f'<polygon points="14,{H-20} 4,{H-4} 24,{H-4}" class="maxn"/>{T(30,H-7,"MAX",12,"start")}'
           f'<polygon points="80,{H-4} 70,{H-20} 90,{H-20}" class="minn"/>{T(96,H-7,"MIN",12,"start")}')
    if "chance" in str(tree) or root == "chance" or any(n.get("t") == "chance" for n in _iter(node)):
        leg += f'<circle cx="150" cy="{H-12}" r="8" class="chn"/>{T(162,H-7,"CHANCE",12,"start")}'
    leg += '</g>'
    return svg(W, H, "".join(out) + leg, title or "game tree")

def _iter(n):
    yield n
    for _, c in n["c"]:
        yield from _iter(c)

# --------------------------------------------------------- letter trees (BFS/DFS)
def letter_tree(spec, goal=None, w=520, title="search tree"):
    """spec: dict parent -> list children, root first key"""
    root = next(iter(spec))
    pos = {}
    levels = {}
    def lay(n, d):
        levels.setdefault(d, []).append(n)
        for c in spec.get(n, []):
            lay(c, d + 1)
    lay(root, 0)
    D = max(levels)
    H = 50 + D * 70 + 10
    # leaves spaced, parents centred
    leaves = []
    def coll(n):
        if not spec.get(n):
            leaves.append(n)
        for c in spec.get(n, []):
            coll(c)
    coll(root)
    for i, lf in enumerate(leaves):
        pos[lf] = [30 + i * (w - 60) / max(1, len(leaves) - 1), 0]
    def place(n, d):
        for c in spec.get(n, []):
            place(c, d + 1)
        if spec.get(n):
            xs = [pos[c][0] for c in spec[n]]
            pos[n] = [sum(xs) / len(xs), 0]
        pos[n][1] = 28 + d * 70
    place(root, 0)
    out = []
    for p, cs in spec.items():
        for c in cs:
            out.append(L(pos[p][0], pos[p][1] + 15, pos[c][0], pos[c][1] - 15))
    for n, (x, y) in pos.items():
        cls = "goaln" if goal and n in goal else "node"
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="15" class="{cls}"/>')
        out.append(T(x, y + 5, n, 14, weight="600"))
    return svg(w, H, "".join(out), title)

# --------------------------------------------------------- weighted graph
def graph(nodes, edges, w=520, h=300, directed=False, h_vals=None, start=None, goal=None, title="graph", r=17, fs=13):
    """nodes: name -> (x,y) in px; edges: (a,b,cost)"""
    out = [ARROW_DEF] if directed else []
    for a, b, c in edges:
        x1, y1 = nodes[a]; x2, y2 = nodes[b]
        dx, dy = x2 - x1, y2 - y1; d = math.hypot(dx, dy)
        ux, uy = dx / d, dy / d
        sx, sy, ex, ey = x1 + ux * r, y1 + uy * r, x2 - ux * (r + 2), y2 - uy * (r + 2)
        out.append(L(sx, sy, ex, ey, "ln", 'marker-end="url(#ah)"' if directed else ""))
        if c is not None and c != "":
            mx, my = (x1 + x2) / 2, (y1 + y2) / 2
            out.append(f'<text x="{mx - uy*11:.1f}" y="{my + ux*11 + 4:.1f}" font-size="{fs}" text-anchor="middle" class="t cost">{esc(str(c))}</text>')
    for n, (x, y) in nodes.items():
        cls = "goaln" if goal and n in goal else ("startn" if start and n in start else "node")
        out.append(f'<circle cx="{x}" cy="{y}" r="{r}" class="{cls}"/>')
        out.append(T(x, y + 5, n, 13 if len(n) < 3 else 11, weight="600"))
        if h_vals and n in h_vals:
            out.append(T(x, y - r - 6, f"h={h_vals[n]}", 12, cls="t hv"))
    return svg(w, h, "".join(out), title)

ROM_XY = {"Arad": (91, 492), "Bucharest": (400, 327), "Craiova": (253, 288), "Dobreta": (165, 299), "Eforie": (562, 293),
          "Fagaras": (305, 449), "Giurgiu": (375, 270), "Hirsova": (534, 350), "Iasi": (473, 506), "Lugoj": (165, 379),
          "Mehadia": (168, 339), "Neamt": (406, 537), "Oradea": (131, 571), "Pitesti": (320, 368), "Rimnicu Vilcea": (233, 410),
          "Sibiu": (207, 457), "Timisoara": (94, 410), "Urziceni": (456, 350), "Vaslui": (509, 444), "Zerind": (108, 531)}

def romania(title="Romania road map (km) with straight-line distances to Bucharest"):
    from calc import ROM_E, SLD
    sx = lambda x: 80 + (x - 91) * 1.12
    sy = lambda y: 30 + (571 - y) * 1.25
    P = {n: (sx(x), sy(y)) for n, (x, y) in ROM_XY.items()}
    out = []
    for a, b, c in ROM_E:
        (x1, y1), (x2, y2) = P[a], P[b]
        out.append(L(x1, y1, x2, y2, "ln road"))
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        out.append(f'<text x="{mx:.0f}" y="{my-4:.0f}" font-size="12" text-anchor="middle" class="t cost">{c}</text>')
    for n, (x, y) in P.items():
        out.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="5" class="{"goaln" if n=="Bucharest" else "node"}"/>')
        anchor, dx, dy = "start", 8, -6
        if n in ("Arad", "Timisoara", "Lugoj", "Mehadia", "Dobreta", "Oradea", "Zerind"): anchor, dx = "end", -8
        if n in ("Craiova", "Giurgiu"): dy = 18
        if n in ("Rimnicu Vilcea",): anchor, dx, dy = "end", -8, 16
        if n in ("Pitesti",): dy = 16
        out.append(T(x + dx, y + dy, n, 12, anchor, "600"))
    W = 760
    # SLD table on the right
    tx = 700
    out.append(T(tx - 18, 22, "h_SLD to Bucharest", 12, "start", "700"))
    for i, (n, v) in enumerate(sorted(SLD.items())):
        out.append(T(tx - 18, 42 + i * 15.2, n, 11.5, "start"))
        out.append(T(tx + 112, 42 + i * 15.2, v, 11.5, "end", "600"))
    return svg(W + 90, 440, "".join(out), title)

# --------------------------------------------------------- grids
def grid(m, title=None, hl=None, cell=34, x0=0, y0=0, hlcls="hl"):
    out = []
    if title:
        out.append(T(x0 + len(m[0]) * cell / 2, y0 + 14, title, 13, weight="600"))
        y0 += 22
    for i, row in enumerate(m):
        for j, v in enumerate(row):
            cls = hlcls if hl and (i, j) in hl else "cell"
            if isinstance(hl, dict) and (i, j) in hl:
                cls = hl[(i, j)]
            out.append(f'<rect x="{x0+j*cell}" y="{y0+i*cell}" width="{cell}" height="{cell}" class="{cls}"/>')
            out.append(T(x0 + j * cell + cell / 2, y0 + i * cell + cell / 2 + 5, "" if v is None else v, 13 if len(str(v)) < 4 else 11))
    return "".join(out), len(m[0]) * cell, len(m) * cell + (22 if title else 0)

def grids(items, gap=26, title="grids", cell=34):
    """items: list of (matrix,title,hl) or str operator"""
    out, x, H = [], 4, 0
    for it in items:
        if isinstance(it, str):
            out.append(T(x + 10, 80, it, 22, weight="700")); x += 26; continue
        m, ttl, hl = (list(it) + [None, None])[:3]
        s, w, h = grid(m, ttl, hl, cell, x, 4)
        out.append(s); x += w + gap; H = max(H, h)
    return svg(x, H + 12, "".join(out), title)

# --------------------------------------------------------- perceptron
def perceptron(inputs, weights, bias_w=None, bias_in="1", act="y = 1 if z > 0, else 0", w=560, title="perceptron"):
    n = len(inputs)
    H = max(170, 70 + n * 60)
    out = [ARROW_DEF]
    cx, cy = 300, H / 2
    for i, (lab, wt) in enumerate(zip(inputs, weights)):
        y = 40 + i * ((H - 80) / max(1, n - 1)) if n > 1 else cy
        out.append(f'<circle cx="70" cy="{y:.0f}" r="22" class="inp"/>' + T(70, y + 5, lab, 13, weight="600"))
        out.append(L(92, y, cx - 26, cy, "ln", 'marker-end="url(#ah)"'))
        out.append(T((92 + cx) / 2, (y + cy) / 2 - 8, f"w={wt}", 13, weight="700", cls="t wv"))
    if bias_w is not None:
        out.append(f'<circle cx="{cx}" cy="28" r="18" class="inp"/>' + T(cx, 33, bias_in, 13, weight="600"))
        out.append(T(cx - 30, 22, "bias", 12))
        out.append(L(cx, 46, cx, cy - 26, "ln", 'marker-end="url(#ah)"'))
        out.append(T(cx + 24, (46 + cy - 26) / 2 + 6, f"w={bias_w}", 13, weight="700", cls="t wv"))
    out.append(f'<circle cx="{cx}" cy="{cy}" r="26" class="neu"/>' + T(cx, cy + 5, "Σ | f", 13, weight="700"))
    out.append(L(cx + 26, cy, 430, cy, "ln", 'marker-end="url(#ah)"'))
    out.append(T(380, cy - 8, "z", 13, weight="600"))
    out.append(T(440, cy + 5, act, 13, "start", "600"))
    return svg(w + 130, H, "".join(out), title)

def mlp(sizes, w=520, h=240, names=None, title="network"):
    out = []
    L_ = len(sizes)
    xs = [40 + i * (w - 80) / (L_ - 1) for i in range(L_)]
    pts = []
    for i, n in enumerate(sizes):
        ys = [h / 2 + (j - (n - 1) / 2) * min(36, (h - 50) / max(1, n - 1) if n > 1 else 0) for j in range(n)]
        pts.append(ys)
    for i in range(L_ - 1):
        for a in pts[i]:
            for b in pts[i + 1]:
                out.append(L(xs[i] + 12, a, xs[i + 1] - 12, b, "ln thin"))
    for i, ys in enumerate(pts):
        for y in ys:
            out.append(f'<circle cx="{xs[i]}" cy="{y:.1f}" r="12" class="{"inp" if i==0 else ("neu" if i==L_-1 else "node")}"/>')
        if names:
            out.append(T(xs[i], h - 4, names[i], 12, weight="600"))
    return svg(w, h + 8, "".join(out), title)

# --------------------------------------------------------- charts
def line_chart(series, xlab, ylab, w=520, h=260, xticks=None, ymax=None, ymin=0, title="chart", annotate=None, legend=True):
    """series: list of (name, [(x,y)...], cls)"""
    ml, mr, mt, mb = 58, 20, 14, 44
    allx = [x for _, pts, _ in series for x, _ in pts]
    ally = [y for _, pts, _ in series for _, y in pts]
    x0, x1 = min(allx), max(allx)
    y1 = ymax if ymax is not None else max(ally) * 1.08
    sx = lambda x: ml + (x - x0) / (x1 - x0) * (w - ml - mr)
    sy = lambda y: h - mb - (y - ymin) / (y1 - ymin) * (h - mt - mb)
    out = [L(ml, h - mb, w - mr, h - mb), L(ml, mt, ml, h - mb)]
    for xt in (xticks or sorted(set(allx))):
        out.append(L(sx(xt), h - mb, sx(xt), h - mb + 4) + T(sx(xt), h - mb + 18, xt, 12))
    for k in range(5):
        yv = ymin + (y1 - ymin) * k / 4
        out.append(L(ml - 4, sy(yv), ml, sy(yv)) + T(ml - 7, sy(yv) + 4, (f"{yv:.0f}" if y1 > 10 else f"{yv:.2f}"), 11, "end"))
        if k: out.append(L(ml, sy(yv), w - mr, sy(yv), "grid"))
    out.append(T((ml + w - mr) / 2, h - 8, xlab, 12, weight="600"))
    out.append(f'<text x="14" y="{(mt+h-mb)/2}" font-size="12" font-weight="600" text-anchor="middle" class="t" transform="rotate(-90 14 {(mt+h-mb)/2})">{esc(ylab)}</text>')
    for i, (name, pts, cls) in enumerate(series):
        d = " ".join(f"{sx(x):.1f},{sy(y):.1f}" for x, y in pts)
        out.append(f'<polyline points="{d}" class="{cls}" fill="none"/>')
        for x, y in pts:
            out.append(f'<circle cx="{sx(x):.1f}" cy="{sy(y):.1f}" r="3" class="dot {cls}"/>')
        if legend and name:
            lx, ly = pts[-1]
            out.append(T(sx(lx) - 4, sy(ly) - 9 - (i * 0), name, 12, "end", "600"))
    if annotate:
        for (x, y, s) in annotate:
            out.append(T(sx(x), sy(y), s, 12, "middle", "700"))
    return svg(w, h, "".join(out), title)

def scatter(points, w=300, h=260, xlab="x1", ylab="x2", xr=(0, 1), yr=(0, 1), title="scatter", ticks=(0, 1)):
    ml, mr, mt, mb = 46, 20, 16, 42
    sx = lambda x: ml + (x - xr[0]) / (xr[1] - xr[0]) * (w - ml - mr)
    sy = lambda y: h - mb - (y - yr[0]) / (yr[1] - yr[0]) * (h - mt - mb)
    out = [L(ml, h - mb, w - mr, h - mb), L(ml, mt, ml, h - mb)]
    for t in ticks:
        out.append(T(sx(t), h - mb + 18, t, 12) + T(ml - 8, sy(t) + 4, t, 12, "end"))
    out.append(T((ml + w - mr) / 2, h - 6, xlab, 12, weight="600"))
    out.append(T(14, (mt + h - mb) / 2, ylab, 12, weight="600"))
    for x, y, filled, lab in points:
        out.append(f'<circle cx="{sx(x):.1f}" cy="{sy(y):.1f}" r="9" class="{"pfill" if filled else "popen"}"/>')
        if lab:
            out.append(T(sx(x) + 14, sy(y) - 10, lab, 12, "start"))
    return svg(w, h, "".join(out), title)

# --------------------------------------------------------- boxes & arrows
def flow(boxes, arrows, w=560, h=200, title="diagram"):
    """boxes: id -> (x,y,w,h,text,cls); arrows: (from,to,label)"""
    out = [ARROW_DEF]
    for a, b, lab in arrows:
        xa, ya, wa, ha = boxes[a][:4]; xb, yb, wb, hb = boxes[b][:4]
        ca, cb = (xa + wa / 2, ya + ha / 2), (xb + wb / 2, yb + hb / 2)
        def edge(c, x, y, ww, hh, other):
            dx, dy = other[0] - c[0], other[1] - c[1]
            if dx == 0 and dy == 0: return c
            tx = (ww / 2) / abs(dx) if dx else 1e9
            ty = (hh / 2) / abs(dy) if dy else 1e9
            t = min(tx, ty)
            return (c[0] + dx * t, c[1] + dy * t)
        p1 = edge(ca, xa, ya, wa, ha, cb); p2 = edge(cb, xb, yb, wb, hb, ca)
        out.append(L(p1[0], p1[1], p2[0], p2[1], "ln", 'marker-end="url(#ah)"'))
        if lab:
            out.append(T((p1[0] + p2[0]) / 2, (p1[1] + p2[1]) / 2 - 6, lab, 12, weight="600"))
    for k, (x, y, ww, hh, text, cls) in boxes.items():
        out.append(f'<rect x="{x}" y="{y}" width="{ww}" height="{hh}" rx="6" class="{cls or "box"}"/>')
        lines = text.split("\n")
        for i, ln in enumerate(lines):
            out.append(T(x + ww / 2, y + hh / 2 + 5 + (i - (len(lines) - 1) / 2) * 16, ln, 13, weight="600"))
    return svg(w, h, "".join(out), title)

def dtree(nodes, edges, w=560, h=260, title="decision tree"):
    """nodes: id->(x,y,text,cls) centred boxes; edges: (a,b,label)"""
    out = []
    bw = {}
    for k, (x, y, text, cls) in nodes.items():
        lines = text.split("\n")
        ww = max(len(s) for s in lines) * 7.4 + 22
        hh = 20 * len(lines) + 10
        bw[k] = (ww, hh)
    for a, b, lab in edges:
        xa, ya = nodes[a][:2]; xb, yb = nodes[b][:2]
        out.append(L(xa, ya + bw[a][1] / 2, xb, yb - bw[b][1] / 2))
        out.append(T((xa + xb) / 2 + (-12 if xb < xa else 12), (ya + yb) / 2 + 4, lab, 12, weight="700"))
    for k, (x, y, text, cls) in nodes.items():
        ww, hh = bw[k]
        out.append(f'<rect x="{x-ww/2:.1f}" y="{y-hh/2:.1f}" width="{ww:.1f}" height="{hh}" rx="6" class="{cls or "box"}"/>')
        for i, ln in enumerate(text.split("\n")):
            out.append(T(x, y - hh / 2 + 21 + i * 20, ln, 13, weight="600" if i == 0 else "400"))
    return svg(w, h, "".join(out), title)

def vacuum(a="Dirty", b="Clean", agent="A", title="vacuum world"):
    out = []
    for i, (n, s) in enumerate([("A", a), ("B", b)]):
        x = 20 + i * 180
        out.append(f'<rect x="{x}" y="20" width="170" height="120" class="cell"/>' + T(x + 16, 42, n, 16, "start", "700"))
        if s == "Dirty":
            for k, (dx, dy) in enumerate([(110, 100), (125, 112), (140, 98), (118, 118), (135, 122)]):
                out.append(f'<circle cx="{x+dx}" cy="{dy}" r="4" class="dirt"/>')
        out.append(T(x + 85, 162, s, 13, weight="600"))
        if agent == n:
            out.append(f'<circle cx="{x+60}" cy="95" r="26" class="neu"/>' + T(x + 60, 100, "agent", 11, weight="700"))
    return svg(400, 172, "".join(out), title)

def rl_grid(cells, title="grid world", cw=96, ch=70):
    """cells: list of rows of text"""
    out = []
    for i, row in enumerate(cells):
        for j, t in enumerate(row):
            cls = "goalc" if t == "G" else "cell"
            out.append(f'<rect x="{10+j*cw}" y="{10+i*ch}" width="{cw}" height="{ch}" class="{cls}"/>')
            out.append(T(10 + j * cw + cw / 2, 10 + i * ch + ch / 2 + 6, t, 15, weight="700"))
    return svg(20 + cw * len(cells[0]), 20 + ch * len(cells), "".join(out), title)
