"""All figures for Chapter 7 (Lattices, packings and root systems)."""
import math, os, sys, itertools
sys.path.insert(0, os.path.dirname(__file__))
from geom import add, sub, mul, dot, norm, unit
from svgkit import SVG, shade, fmt, c as cvar
from render3d import Camera
OUT = os.path.join(os.path.dirname(__file__), "..", "figures")

# ---------- 7.1 circle packings ----------
def fig_circles():
    svg = SVG(940, 360, "Square and hexagonal circle packings")
    r = 26
    def panel(cx, cy, pts, title, sub_):
        svg.parts.append(f'<clipPath id="cp{cx}"><rect x="{cx - 170}" y="{cy - 140}" width="340" height="280" rx="14"/></clipPath>')
        svg.add(f'<g clip-path="url(#cp{cx})">')
        for (x, y) in pts:
            X, Y = cx + x, cy + y
            d = math.hypot(x, y)
            col = "coral" if d < 1 else ("gold" if abs(d - 2 * r) < 1 else "faint")
            svg.circle(X, Y, r - 0.6, fill=shade(col, .55) if col != "faint" else "paper", stroke="ink" if col != "faint" else "muted", sw=1.2)
        svg.add('</g>')
        svg.add(f'<rect x="{cx - 170}" y="{cy - 140}" width="340" height="280" rx="14" style="fill:none;stroke:{cvar("faint")}"/>')
        svg.text(cx, cy + 170, title, size=17, italic=True)
        svg.text(cx, cy + 192, sub_, size=12.5, fill="muted", cls="lab")
    sq = [(2 * r * i, 2 * r * j) for i in range(-5, 6) for j in range(-5, 6)]
    hx = [(2 * r * (i + 0.5 * j), 2 * r * j * math.sqrt(3) / 2) for i in range(-7, 8) for j in range(-6, 7)]
    panel(240, 160, sq, "square packing", "each circle touches 4 · covers 78.5% of the plane")
    panel(700, 160, hx, "hexagonal packing", "each circle touches 6 · covers 90.7% of the plane")
    svg.save(os.path.join(OUT, "ch07-circles.svg"))

# ---------- 7.2 twelve spheres around one ----------
def fig_twelve():
    svg = SVG(940, 420, "Twelve spheres touching one")
    svg.parts.append('<defs><radialGradient id="shine" cx="35%" cy="30%" r="70%"><stop offset="0" stop-color="#fff" stop-opacity=".85"/>'
                     '<stop offset=".45" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".28"/></radialGradient></defs>')
    cam = Camera(azim=-50, elev=24)
    V = [(0.0, 0.0, 0.0)] + [tuple(float(x) for x in v) for v in itertools.product((-1, 0, 1), repeat=3) if sum(abs(x) for x in v) == 2]
    assert len(V) == 13
    R = math.sqrt(2) / 2; s = 92; cx, cy = 300, 210
    items = sorted(V, key=lambda p: cam.depth(p))
    for p in items:
        x, y = cam.proj(p, cx, cy, s)
        centre = p == (0.0, 0.0, 0.0)
        col = "coral" if centre else "teal"
        op = 1 if centre or cam.depth(p) < 0.2 else 0.55
        svg.add(f'<g opacity="{op}"><circle cx="{fmt(x)}" cy="{fmt(y)}" r="{fmt(R * s - 1)}" style="fill:{shade(col, .45)};stroke:{cvar("ink")}" stroke-width="1"/>'
                f'<circle cx="{fmt(x)}" cy="{fmt(y)}" r="{fmt(R * s - 1)}" fill="url(#shine)"/></g>')
    lines = [("Twelve oranges can touch one orange.", 17, "ink"), ("Their centres are the 12 points", 15, "ink"),
             ("(±1, ±1, 0), (±1, 0, ±1), (0, ±1, ±1):", 15, "ink"), ("all at distance √2 from the centre,", 15, "ink"),
             ("and from their nearest neighbours.", 15, "ink"), ("", 8, "ink"),
             ("There is a little room left over,", 14, "muted"), ("but not enough for a thirteenth.", 14, "muted")]
    y = 120
    for t, size, col in lines:
        svg.text(590, y, t, size=size, fill=col, anchor="start", italic=(size == 17)); y += size + 10
    svg.save(os.path.join(OUT, "ch07-twelve.svg"))

# ---------- 7.3 the four rank-2 root systems ----------
def rank2_systems():
    A11 = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    A2 = [(math.cos(math.radians(a)), math.sin(math.radians(a))) for a in range(0, 360, 60)]
    B2 = [(1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (1, -1), (-1, 1), (-1, -1)]
    G2 = [(math.cos(math.radians(a)), math.sin(math.radians(a))) for a in range(0, 360, 60)] + \
         [(math.sqrt(3) * math.cos(math.radians(a)), math.sqrt(3) * math.sin(math.radians(a))) for a in range(30, 360, 60)]
    return [("A₁ × A₁", A11, "4 roots · square"), ("A₂", A2, "6 roots · hexagon"), ("B₂", B2, "8 roots · two lengths"), ("G₂", G2, "12 roots · lengths 1 and √3")]
def simple_roots(R, d):
    P = [r for r in R if r[0] * d[0] + r[1] * d[1] > 0]
    def is_sum(r):
        return any(abs(a[0] + b[0] - r[0]) < 1e-9 and abs(a[1] + b[1] - r[1]) < 1e-9 for a in P for b in P)
    return P, [r for r in P if not is_sum(r)]
def fig_rank2():
    svg = SVG(960, 330, "The four root systems in the plane")
    d = (math.cos(math.radians(80)), math.sin(math.radians(80)))
    for k, (name, R, sub_) in enumerate(rank2_systems()):
        cx, cy = 120 + 240 * k, 140
        L = max(math.hypot(*r) for r in R); s = 88 / L
        # mirror lines
        for r in R:
            if r[0] > 1e-9 or (abs(r[0]) < 1e-9 and r[1] > 0):
                n = (-r[1], r[0]); m = math.hypot(*n); n = (n[0] / m, n[1] / m)
                svg.line(cx - 112 * n[0], cy + 112 * n[1], cx + 112 * n[0], cy - 112 * n[1], stroke="faint", sw=1, dash="3 4")
        P, S = simple_roots(R, d)
        for r in R:
            pos = r in P; simple = r in S
            col = "coral" if simple else ("indigo" if pos else "muted")
            x1, y1 = cx + s * r[0], cy - s * r[1]
            svg.line(cx, cy, x1, y1, stroke=col, sw=3 if simple else 2, extra='marker-end="url(#arrow)"' if False else "")
            svg.circle(x1, y1, 5.5 if simple else 4, fill=col, stroke="paper", sw=1.2)
        svg.circle(cx, cy, 3, fill="ink")
        svg.text(cx, 275, name, size=19, italic=True)
        svg.text(cx, 298, sub_, size=12, fill="muted", cls="lab")
    svg.text(480, 322, "dashed: the mirror lines · blue: positive roots · red: the two simple roots", size=12, fill="muted", cls="lab")
    svg.save(os.path.join(OUT, "ch07-rank2.svg"))

# ---------- Dynkin diagram drawing ----------
def node(svg, x, y, col="indigo", lab=None, side=False):
    svg.circle(x, y, 9, fill="paper", stroke=col, sw=2.4)
    if lab is not None:
        if side: svg.text(x + 15, y + 5, str(lab), size=13, weight=600, fill="coral", anchor="start")
        else: svg.text(x, y + 27, str(lab), size=13, weight=600, fill="coral")
def chain(svg, x0, y, n, gap=44, col="indigo", labels=None, dots_at=None):
    xs = [x0 + gap * i for i in range(n)]
    for i in range(n - 1):
        if dots_at is not None and i == dots_at:
            svg.line(xs[i] + 9, y, xs[i] + 15, y, stroke=col, sw=2); svg.line(xs[i + 1] - 15, y, xs[i + 1] - 9, y, stroke=col, sw=2)
            svg.text((xs[i] + xs[i + 1]) / 2, y + 5, "···", size=16, fill=col)
        else:
            svg.line(xs[i] + 9, y, xs[i + 1] - 9, y, stroke=col, sw=2)
    for i, x in enumerate(xs): node(svg, x, y, col, labels[i] if labels else None)
    return xs
def fig_dynkin():
    svg = SVG(960, 470, "Dynkin diagrams of the simply-laced root systems")
    y = 60
    def label(t, sub_, yy):
        svg.text(40, yy + 6, t, size=20, italic=True, anchor="start")
        svg.text(40, yy + 26, sub_, size=11.5, fill="muted", anchor="start", cls="lab")
    label("Aₙ", "n(n+1) roots", y); chain(svg, 230, y, 6, dots_at=3)
    y += 85; label("Dₙ", "2n(n−1) roots", y); xs = chain(svg, 230, y, 5, dots_at=2)
    svg.line(xs[-1] + 7, y - 6, xs[-1] + 36, y - 26, stroke="indigo", sw=2); node(svg, xs[-1] + 42, y - 30)
    svg.line(xs[-1] + 7, y + 6, xs[-1] + 36, y + 26, stroke="indigo", sw=2); node(svg, xs[-1] + 42, y + 30)
    for k, (nm, n, roots) in enumerate([("E₆", 6, 72), ("E₇", 7, 126), ("E₈", 8, 240)]):
        y += 85; label(nm, f"{roots} roots", y)
        col = "coral" if n == 8 else "indigo"
        xs = chain(svg, 230, y, n - 1, col=col)
        svg.line(xs[2], y - 9, xs[2], y - 30, stroke=col, sw=2); node(svg, xs[2], y - 39, col)
    # arm-length annotation for E8
    yy = y + 32
    svg.text(230 + 44 * 2, yy + 14, "arms of 2, 3 and 5 nodes, counting the branch node in each", size=12, fill="coral", cls="lab")
    # the rule
    svg.text(640, 205, "The diagrams with one branch point and", size=15, anchor="start")
    svg.text(640, 228, "arms of p, q, r nodes (counting the", size=15, anchor="start")
    svg.text(640, 251, "branch node in each) are allowed exactly when", size=15, anchor="start")
    svg.text(640, 288, "1/p + 1/q + 1/r > 1", size=21, anchor="start", italic=True)
    svg.text(640, 322, "(2, 2, n): Dₙ₊₂   (2, 3, 3): E₆", size=14, anchor="start", fill="muted")
    svg.text(640, 345, "(2, 3, 4): E₇      (2, 3, 5): E₈", size=14, anchor="start", fill="muted")
    svg.save(os.path.join(OUT, "ch07-dynkin.svg"))

# ---------- forbidden diagrams with their zero-length weights ----------
def fig_forbidden():
    svg = SVG(960, 420, "Diagrams that are not allowed")
    # cycle
    cx, cy, R = 110, 110, 52
    pts = [(cx + R * math.cos(math.radians(90 + 72 * k)), cy - R * math.sin(math.radians(90 + 72 * k))) for k in range(5)]
    for k in range(5): svg.line(*pts[k], *pts[(k + 1) % 5], stroke="muted", sw=2)
    for p in pts: node(svg, *p, "muted", 1)
    svg.text(cx, 200, "a loop", size=15, italic=True)
    # D4~
    cx = 330
    for a in (45, 135, 225, 315):
        x, y = cx + 52 * math.cos(math.radians(a)), cy - 52 * math.sin(math.radians(a))
        svg.line(cx, cy, x, y, stroke="muted", sw=2); node(svg, x, y, "muted", 1)
    node(svg, cx, cy, "muted", 2, side=True)
    svg.text(cx, 200, "four branches", size=15, italic=True)
    # E6~
    cx = 610; xs = chain(svg, cx - 88, cy + 20, 5, col="muted", labels=[1, 2, 3, 2, 1])
    svg.line(xs[2], cy + 11, xs[2], cy - 12, stroke="muted", sw=2); node(svg, xs[2], cy - 21, "muted", 2, side=True)
    svg.line(xs[2], cy - 30, xs[2], cy - 52, stroke="muted", sw=2); node(svg, xs[2], cy - 61, "muted", 1, side=True)
    svg.text(cx, 200, "arms 3, 3, 3", size=15, italic=True)
    # E7~ and E8~
    y2 = 300
    xs = chain(svg, 60, y2, 7, col="muted", labels=[1, 2, 3, 4, 3, 2, 1])
    svg.line(xs[3], y2 - 9, xs[3], y2 - 30, stroke="muted", sw=2); node(svg, xs[3], y2 - 39, "muted", 2, side=True)
    svg.text(xs[3], 380, "arms 2, 4, 4", size=15, italic=True)
    xs = chain(svg, 470, y2, 8, col="muted", labels=[2, 4, 6, 5, 4, 3, 2, 1])
    svg.line(xs[2], y2 - 9, xs[2], y2 - 30, stroke="muted", sw=2); node(svg, xs[2], y2 - 39, "muted", 3, side=True)
    svg.text(xs[3] + 20, 380, "arms 2, 3, 6", size=15, italic=True)
    svg.text(480, 412, "weights c on the nodes for which the combination Σ c·(root) has length zero", size=12.5, fill="muted", cls="lab")
    svg.save(os.path.join(OUT, "ch07-forbidden.svg"))

for fn in [fig_circles, fig_twelve, fig_rank2, fig_dynkin, fig_forbidden]:
    fn(); print("ok", fn.__name__)
