"""All figures for Chapter 8 (E8)."""
import math, os, sys, itertools
from collections import Counter
sys.path.insert(0, os.path.dirname(__file__))
from e8 import *
from svgkit import SVG, shade, fmt, c as cvar
OUT = os.path.join(os.path.dirname(__file__), "..", "figures")
R = roots()
RING_COLS = ["coral", "gold", "sage", "teal", "indigo", "plum", "coral", "gold"]

# ---------- 8.1 holes in D_n ----------
def fig_holes():
    svg = SVG(900, 380, "Holes in the D_n packings grow with dimension")
    x0, y0, W, H = 90, 320, 740, 260
    nmax = 10; ymax = 1.6
    X = lambda n: x0 + (n - 1) / (nmax - 1) * W; Y = lambda v: y0 - v / ymax * H
    svg.line(x0, y0, x0 + W, y0, stroke="ink", sw=1.2); svg.line(x0, y0, x0, y0 - H, stroke="ink", sw=1.2)
    for n in range(1, nmax + 1):
        svg.text(X(n), y0 + 22, str(n), size=13, cls="lab")
    for v in (0, 0.5, 1.0, 1.5):
        svg.text(x0 - 10, Y(v) + 4, f"{v:g}", size=12, anchor="end", cls="lab"); svg.line(x0, Y(v), x0 + W, Y(v), stroke="faint", sw=.6)
    r = math.sqrt(2) / 2
    svg.line(X(1), Y(r), X(nmax), Y(r), stroke="teal", sw=2.4)
    svg.text(X(1.2), Y(r) - 10, "radius of each sphere: √2/2", size=13, anchor="start", fill="teal")
    pts = [(X(n), Y(max(0, math.sqrt(n / 4) - r))) for n in range(1, nmax + 1)]
    svg.poly(pts, stroke="coral", sw=2.4, closed=False)
    for n, (x, y) in enumerate(pts, 1):
        svg.circle(x, y, 5 if n != 8 else 8, fill="coral", stroke="paper", sw=1.5)
    svg.text(X(4.2), Y(0.12) - 4, "room in the hole at (½, …, ½): √(n/4) − √2/2", size=13, anchor="start", fill="coral")
    svg.circle(X(8), Y(r), 13, fill=None, stroke="ink", sw=1.4)
    svg.text(X(8), Y(r) - 40, "n = 8: a whole sphere fits", size=13, weight=600)
    svg.text(x0 + W / 2, y0 + 48, "dimension n", size=12, fill="muted", cls="lab")
    svg.save(os.path.join(OUT, "ch08-holes.svg"))

# ---------- 8.2 inner products ----------
def fig_inner():
    ip = Counter(round(dot(R[0], r)) for r in R)
    svg = SVG(900, 300, "Angles between E8 roots")
    vals = [2, 1, 0, -1, -2]; angles = ["0°", "60°", "90°", "120°", "180°"]
    cols = ["ink", "teal", "gold", "coral", "ink"]
    x0, base = 120, 220
    for k, v in enumerate(vals):
        n = ip[v]; h = 1.2 * n; x = x0 + 150 * k
        svg.add(f'<rect x="{x}" y="{base - max(h, 3)}" width="90" height="{max(h, 3)}" rx="4" style="fill:{shade(cols[k], .45)}"/>')
        svg.text(x + 45, base - max(h, 3) - 10, str(n), size=19, weight=600)
        svg.text(x + 45, base + 24, f"x·α = {v}".replace("-", "−"), size=14, italic=True)
        svg.text(x + 45, base + 44, angles[k], size=12, fill="muted", cls="lab")
    svg.text(450, 292, "for any root α, the other roots x sorted by their dot product with α: 1 + 56 + 126 + 56 + 1 = 240", size=12.5, fill="muted", cls="lab")
    svg.save(os.path.join(OUT, "ch08-inner.svg"))

# ---------- 8.3 the Petrie projection ----------
def fig_petrie():
    e1, e2 = eigenplane(1)
    P = [(dot(r, e1), dot(r, e2)) for r in R]
    radii = sorted({round(math.hypot(*p), 5) for p in P})
    ring = [radii.index(round(math.hypot(*p), 5)) for p in P]
    svg = SVG(900, 900, "The 240 roots of E8 projected onto the Coxeter plane")
    s = 420 / max(radii); cx = cy = 450
    E = [(i, j) for i, j in itertools.combinations(range(240), 2) if round(dot(R[i], R[j])) == 1]
    assert len(E) == 6720
    lines = []
    for i, j in E:
        ri = min(ring[i], ring[j])
        lines.append(f'M{cx + s * P[i][0]:.1f} {cy - s * P[i][1]:.1f}L{cx + s * P[j][0]:.1f} {cy - s * P[j][1]:.1f}')
    # group edges in one path per colour to keep the file small
    groups = {}
    for (i, j), d in zip(E, lines):
        groups.setdefault(RING_COLS[max(ring[i], ring[j])], []).append(d)
    for col, ds in groups.items():
        svg.add(f'<path d="{"".join(ds)}" style="fill:none;stroke:{cvar(col)}" stroke-width=".45" stroke-opacity=".38"/>')
    for (x, y), rg in sorted(zip(P, ring), key=lambda t: t[1]):
        svg.circle(cx + s * x, cy - s * y, 3.6, fill=RING_COLS[rg], stroke="paper", sw=.9)
    svg.save(os.path.join(OUT, "ch08-petrie.svg"))

# ---------- 8.4 two 600-cells ----------
def fig_two600():
    f1, f2 = eigenplane(1); g1, g2 = eigenplane(11)
    B = [f1, f2, g1, g2]
    P4 = [tuple(dot(r, b) for b in B) for r in R]
    L = [math.sqrt(sum(x * x for x in p)) for p in P4]; lo = min(L)
    inner = [i for i in range(240) if abs(L[i] - lo) < 1e-6]; outer = [i for i in range(240) if i not in inner]
    svg = SVG(940, 500, "E8 contains two 600-cells")
    for k, (S, col, title) in enumerate([(inner, "teal", "120 roots: a 600-cell"), (outer, "coral", "the other 120: a 600-cell, φ times larger")]):
        cx = 235 + 470 * k
        Q = [P4[i] for i in S]; nn = min(math.dist(a, b) for a, b in itertools.combinations(Q, 2))
        E = [(a, b) for a, b in itertools.combinations(range(120), 2) if abs(math.dist(Q[a], Q[b]) - nn) < 1e-6]
        assert len(E) == 720
        s = 205 / max(math.hypot(q[0], q[1]) for q in Q) * (1 if k == 0 else 1)
        sc = s if k == 0 else s  # same size on the page; the true ratio is φ
        d = "".join(f'M{cx + sc * Q[a][0]:.1f} {240 - sc * Q[a][1]:.1f}L{cx + sc * Q[b][0]:.1f} {240 - sc * Q[b][1]:.1f}' for a, b in E)
        svg.add(f'<path d="{d}" style="fill:none;stroke:{cvar(col)}" stroke-width=".6" stroke-opacity=".6"/>')
        for q in Q: svg.circle(cx + sc * q[0], 240 - sc * q[1], 2.6, fill=col, stroke="paper", sw=.6)
        svg.text(cx, 478, title, size=15, italic=True)
    svg.text(470, 245, "+", size=34, fill="muted")
    svg.save(os.path.join(OUT, "ch08-two-600cells.svg"))

# ---------- 8.5 McKay ----------
def fig_mckay():
    svg = SVG(940, 360, "The McKay correspondence for the binary icosahedral group")
    def node(x, y, lab, col="indigo", big=False):
        svg.circle(x, y, 17, fill="paper", stroke=col, sw=2.4); svg.text(x, y + 6, lab, size=16, weight=600, fill=col)
    y = 170; xs = [80 + 100 * k for k in range(8)]
    chain = ["1", "2", "3", "4", "5", "6", "4′", "2′"]
    for i in range(7): svg.line(xs[i] + 17, y, xs[i + 1] - 17, y, stroke="indigo", sw=2.2)
    svg.line(xs[5], y - 17, xs[5], y - 63, stroke="indigo", sw=2.2)
    for x, lab in zip(xs, chain): node(x, y, lab, "coral" if lab == "1" else "indigo")
    node(xs[5], y - 80, "3′")
    svg.add(f'<rect x="{xs[0] - 34}" y="{y - 34}" width="68" height="68" rx="12" style="fill:none;stroke:{cvar("coral")}" stroke-dasharray="5 4" stroke-width="1.5"/>')
    svg.text(xs[0], y + 62, "remove the trivial one…", size=12, fill="coral", cls="lab")
    svg.text((xs[1] + xs[7]) / 2, y + 62, "…and what remains is the E₈ diagram, arms of 2, 3 and 5", size=12, fill="indigo", cls="lab")
    svg.text(470, 32, "the 9 irreducible representations of the 120-element group, with their dimensions", size=13, fill="muted", cls="lab")
    svg.text(470, 300, "1² + 2² + 3² + 4² + 5² + 6² + 4² + 2² + 3² = 120", size=17, italic=True)
    svg.text(470, 326, "each number is half the sum of its neighbours: the weights of Figure 7.4's forbidden diagram with arms 2, 3, 6", size=12, fill="muted", cls="lab")
    svg.save(os.path.join(OUT, "ch08-mckay.svg"))

# ---------- 8.6 densities ----------
def fig_density():
    dets = {1: 2, 2: 3, 3: 4, 4: 4, 5: 4, 6: 3, 7: 2, 8: 1}
    names = {1: "ℤ", 2: "A₂", 3: "D₃", 4: "D₄", 5: "D₅", 6: "E₆", 7: "E₇", 8: "E₈"}
    def ball(n, r): return math.pi ** (n / 2) / math.gamma(n / 2 + 1) * r ** n
    dens = {n: ball(n, 1 / math.sqrt(2)) / math.sqrt(d) for n, d in dets.items()}
    svg = SVG(900, 330, "Best lattice packing densities, dimensions 1 to 8")
    x0, base, Hh = 80, 260, 210
    for n in range(1, 9):
        x = x0 + 95 * (n - 1); h = dens[n] * Hh
        col = "coral" if n == 8 else "teal"
        svg.add(f'<rect x="{x}" y="{base - h}" width="62" height="{h}" rx="4" style="fill:{shade(col, .45)}"/>')
        svg.text(x + 31, base - h - 9, f"{100 * dens[n]:.1f}%", size=14, weight=600)
        svg.text(x + 31, base + 22, names[n], size=17, italic=True)
        svg.text(x + 31, base + 42, f"n = {n}", size=11.5, fill="muted", cls="lab")
    svg.save(os.path.join(OUT, "ch08-density.svg"))

for fn in [fig_holes, fig_inner, fig_petrie, fig_two600, fig_mckay, fig_density]:
    fn(); print("ok", fn.__name__)
