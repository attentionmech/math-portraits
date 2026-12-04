"""All figures for Chapter 6 (The tesseract and its siblings)."""
import math, os, sys, itertools
sys.path.insert(0, os.path.dirname(__file__))
from geom import add, sub, mul, dot, cross, norm, unit, mean, solids, faces, apply, rot_axis
from poly4 import *
from svgkit import SVG, shade, fmt, c as cvar
from render3d import Camera, Scene, draw_solid
OUT = os.path.join(os.path.dirname(__file__), "..", "figures")

def proj2(V, e1, e2): return [(dot4(v, e1), dot4(v, e2)) for v in V]
def wire2(svg, P, E, cx, cy, s, stroke="indigo", sw=1.0, dot_r=3, dot_col="indigo", opacity=None):
    for i, j in E:
        svg.line(cx + s * P[i][0], cy - s * P[i][1], cx + s * P[j][0], cy - s * P[j][1], stroke=stroke, sw=sw,
                 extra=f'stroke-opacity="{opacity}"' if opacity else "")
    if dot_r:
        for x, y in P: svg.circle(cx + s * x, cy - s * y, dot_r, fill=dot_col, stroke="paper", sw=.8)

B4 = [(1, -1, 0, 0), (0, 1, -1, 0), (0, 0, 1, -1), (0, 0, 0, 1)]
F4 = [(0, 1, -1, 0), (0, 0, 1, -1), (0, 0, 0, 1), (.5, -.5, -.5, -.5)]

# ---------- 6.1 the dimension ladder ----------
def fig_ladder():
    svg = SVG(960, 320, "From a point to a tesseract")
    y = 135
    svg.circle(60, y, 6, fill="ink")
    svg.line(150, y, 250, y, stroke="ink", sw=2.2); svg.circle(150, y, 5, fill="ink"); svg.circle(250, y, 5, fill="ink")
    sq = [(320, y - 50), (420, y - 50), (420, y + 50), (320, y + 50)]
    svg.poly(sq, fill=shade("gold", .7), stroke="ink", sw=2.2)
    for p in sq: svg.circle(*p, 5, fill="ink")
    cam = Camera(azim=-58, elev=24); cube = solids()["cube"]
    draw_solid(svg, cam, cube, faces(cube), 560, y, 46, "teal", back_edges=True)
    V = tesseract(); E = edges(V); e1, e2, _ = coxeter_plane(B4, 8)
    wire2(svg, proj2(V, e1, e2), E, 815, y, 52, stroke="plum", sw=1.6, dot_r=3.6, dot_col="plum")
    for x, name, cnt in [(60, "point", "1"), (200, "segment", "2 · 1"), (370, "square", "4 · 4 · 1"),
                         (560, "cube", "8 · 12 · 6 · 1"), (815, "tesseract", "16 · 32 · 24 · 8 · 1")]:
        svg.text(x, 245, name, size=17, italic=True)
        svg.text(x, 268, cnt, size=13, fill="muted", cls="lab")
    for x in (100, 285, 470, 680):
        svg.line(x - 14, y, x + 14, y, stroke="muted", sw=1.2, extra='marker-end="url(#arrow)"')
    svg.text(480, 302, "corners · edges · squares · cubes · tesseracts: the coefficients of (2 + x)ⁿ", size=12.5, fill="muted", cls="lab")
    svg.save(os.path.join(OUT, "ch06-ladder.svg"))

# ---------- 6.2 shadows (perspective projection) ----------
def schlegel(V, eye_axis, d):
    """Perspective projection from a point at distance d along the last coordinate axis."""
    out = []
    for v in V:
        f = d / (d - v[eye_axis])
        out.append(tuple(x * f for k, x in enumerate(v) if k != eye_axis))
    return out
def fig_shadows():
    svg = SVG(960, 400, "Shadows of a cube and a tesseract")
    # cube seen from just above its top face: square inside a square
    C = [tuple(float(s) for s in v) for v in itertools.product((-1, 1), repeat=3)]
    EC = [(i, j) for i, j in itertools.combinations(range(8), 2) if abs(norm(sub(C[i], C[j])) - 2) < 1e-9]
    P = schlegel(C, 2, 2.2)
    for i, j in EC:
        zi, zj = C[i][2], C[j][2]
        col = "coral" if zi > 0 and zj > 0 else ("teal" if zi < 0 and zj < 0 else "gold")
        svg.line(180 + 52 * P[i][0], 180 - 52 * P[i][1], 180 + 52 * P[j][0], 180 - 52 * P[j][1], stroke=col, sw=2.4)
    svg.text(180, 360, "a cube's shadow: a square inside a square", size=13, fill="muted", cls="lab")
    # tesseract: perspective 4D -> 3D, then drawn in 3D
    V = tesseract(); E = edges(V)
    Q = schlegel(V, 3, 2.6)
    cam = Camera(azim=-62, elev=20); sc = Scene(cam)
    for i, j in E:
        wi, wj = V[i][3], V[j][3]
        col = "coral" if wi > 0 and wj > 0 else ("teal" if wi < 0 and wj < 0 else "gold")
        sc.seg(Q[i], Q[j], stroke=col, sw=2.4)
    sc.render(svg, 560, 185, 34)
    svg.text(560, 360, "a tesseract's shadow: a cube inside a cube", size=13, fill="muted", cls="lab")
    rows = [("coral", "near face / cell"), ("teal", "far face / cell"), ("gold", "edges joining them")]
    for k, (c_, t) in enumerate(rows):
        svg.line(780, 130 + 32 * k, 810, 130 + 32 * k, stroke=c_, sw=3); svg.text(822, 135 + 32 * k, t, size=14, anchor="start")
    svg.save(os.path.join(OUT, "ch06-shadows.svg"))

# ---------- 6.3 slices ----------
def slice_points(V, E, normal, s):
    pts = []
    for i, j in E:
        a, b = sum(x * n for x, n in zip(V[i], normal)), sum(x * n for x, n in zip(V[j], normal))
        if abs(a - s) < 1e-9: pts.append(V[i])
        if abs(b - s) < 1e-9: pts.append(V[j])
        if (a - s) * (b - s) < -1e-12:
            t = (s - a) / (b - a); pts.append(tuple(x + t * (y - x) for x, y in zip(V[i], V[j])))
    uniq = []
    for p in pts:
        if not any(max(abs(x - y) for x, y in zip(p, q)) < 1e-9 for q in uniq): uniq.append(p)
    return uniq
def fig_slices():
    svg = SVG(960, 470, "Slicing a cube and a tesseract corner-first")
    # cube: slices perpendicular to (1,1,1), drawn in the slicing plane
    C = [tuple(float(s) for s in v) for v in itertools.product((-1, 1), repeat=3)]
    EC = [(i, j) for i, j in itertools.combinations(range(8), 2) if abs(norm(sub(C[i], C[j])) - 2) < 1e-9]
    u1 = unit((1, -1, 0)); u2 = unit((1, 1, -2))
    for k, s in enumerate([-2.4, -1.0, 0.0, 1.0, 2.4]):
        pts = slice_points(C, EC, (1, 1, 1), s)
        P2 = [(dot(p, u1), dot(p, u2)) for p in pts]
        c0 = (sum(x for x, _ in P2) / len(P2), sum(y for _, y in P2) / len(P2))
        P2.sort(key=lambda p: math.atan2(p[1] - c0[1], p[0] - c0[0]))
        cx = 110 + 185 * k
        svg.poly([(cx + 38 * x, 95 - 38 * y) for x, y in P2], fill=shade("teal", .55), stroke="ink", sw=1.6)
        svg.text(cx, 175, f"x+y+z = {s:g}".replace("-", "−"), size=13, fill="muted", cls="lab")
    svg.text(10, 22, "CUBE, SLICED BY PLANES", size=11, fill="muted", anchor="start", cls="lab")
    # tesseract: slices perpendicular to (1,1,1,1), rendered as solids in the slicing 3-space
    V = tesseract(); E = edges(V)
    B = [(1, -1, 0, 0), (1, 1, -2, 0), (1, 1, 1, -3)]
    B = [tuple(x / math.sqrt(sum(y * y for y in b)) for x in b) for b in B]
    cam = Camera(azim=-55, elev=20)
    cols = ["coral", "gold", "plum", "indigo", "plum"]
    names = ["a small tetrahedron", "a tetrahedron", "a cut-corner tetrahedron", "an octahedron", ""]
    for k, s in enumerate([-3.0, -2.0, -1.0, 0.0]):
        pts = slice_points(V, E, (1, 1, 1, 1), s)
        P3 = [tuple(sum(p[m] * b[m] for m in range(4)) for b in B) for p in pts]
        F = faces(P3)
        cx = 125 + 237 * k
        draw_solid(svg, cam, P3, F, cx, 320, 46, cols[k], back_edges=True)
        svg.text(cx, 418, f"x+y+z+w = {s:g}".replace("-", "−"), size=13, fill="muted", cls="lab")
        svg.text(cx, 440, names[k], size=15, italic=True)
    svg.text(10, 222, "TESSERACT, SLICED BY 3-DIMENSIONAL SPACES", size=11, fill="muted", anchor="start", cls="lab")
    svg.save(os.path.join(OUT, "ch06-slices.svg"))

# ---------- 6.4 cells around an edge ----------
def fig_edge_rule():
    dih = [("tetrahedron", math.degrees(math.acos(1 / 3)), "coral"), ("cube", 90.0, "gold"),
           ("octahedron", math.degrees(math.acos(-1 / 3)), "teal"), ("dodecahedron", math.degrees(math.acos(-1 / 5 ** .5)), "plum"),
           ("icosahedron", math.degrees(math.acos(-5 ** .5 / 3)), "indigo")]
    names = {("tetrahedron", 3): "5-cell", ("tetrahedron", 4): "16-cell", ("tetrahedron", 5): "600-cell",
             ("cube", 3): "tesseract", ("octahedron", 3): "24-cell", ("dodecahedron", 3): "120-cell"}
    svg = SVG(960, 430, "How many cells fit around an edge")
    x0, xs = 190, 1.45  # px per degree
    svg.line(x0 + 360 * xs, 30, x0 + 360 * xs, 395, stroke="ink", sw=1.4, dash="5 4")
    svg.text(x0 + 360 * xs, 22, "360°", size=13, cls="lab")
    y = 50
    for name, a, col in dih:
        svg.text(x0 - 14, y + 30, name, size=16, italic=True, anchor="end")
        svg.text(x0 - 14, y + 48, f"angle {a:.1f}°", size=11.5, fill="muted", anchor="end", cls="lab")
        for k, r in enumerate((3, 4, 5)):
            tot = r * a; w = min(tot, 430) * xs; ok = tot < 360 - 1e-9
            yy = y + k * 23
            svg.add(f'<rect x="{x0}" y="{yy}" width="{fmt(w)}" height="17" rx="3" style="fill:{shade(col, .45) if ok else cvar("faint")}"/>')
            svg.text(x0 + 6, yy + 13, f"{r} × = {tot:.0f}°", size=11, fill="ink" if ok else "muted", anchor="start", cls="lab")
            if ok: svg.text(x0 + 432 * xs + 14, yy + 13, "→ " + names[(name, r)], size=14, italic=True, anchor="start", fill=col)
        y += 75
    svg.save(os.path.join(OUT, "ch06-edge-rule.svg"))

# ---------- 6.5 the 24-cell ----------
def fig_24():
    V = cell24(); E = edges(V); e1, e2, _ = coxeter_plane(F4, 12)
    P = proj2(V, e1, e2)
    svg = SVG(560, 560, "The 24-cell")
    wire2(svg, P, E, 280, 280, 270, stroke="teal", sw=1.2, dot_r=5, dot_col="ink")
    svg.save(os.path.join(OUT, "ch06-24cell.svg"))

# ---------- 6.6 600-cell and 120-cell in the H4 Coxeter plane ----------
def h4_plane(V600):
    c5 = math.cos(math.pi / 5)
    for r1 in V600:
        for r2 in V600:
            if abs(dot4(r1, r2) + c5) > 1e-9: continue
            for r3 in V600:
                if abs(dot4(r2, r3) + .5) > 1e-9 or abs(dot4(r1, r3)) > 1e-9: continue
                for r4 in V600:
                    if abs(dot4(r3, r4) + .5) < 1e-9 and abs(dot4(r1, r4)) < 1e-9 and abs(dot4(r2, r4)) < 1e-9:
                        return coxeter_plane([r1, r2, r3, r4], 30)
def fig_600():
    V = cell600(); E = edges(V); e1, e2, _ = h4_plane(V)
    P = proj2(V, e1, e2)
    svg = SVG(960, 500, "The 600-cell and the 120-cell")
    rmax = max(math.hypot(*p) for p in P)
    wire2(svg, P, E, 245, 250, 235 / rmax, stroke="indigo", sw=.55, dot_r=2.4, dot_col="coral", opacity=.75)
    T4 = cliques(V, E, 4); cent = [tuple(sum(V[i][k] for i in t) / 4 for k in range(4)) for t in T4]
    E2 = edges(cent); P2 = proj2(cent, e1, e2); r2 = max(math.hypot(*p) for p in P2)
    wire2(svg, P2, E2, 715, 250, 235 / r2, stroke="plum", sw=.45, dot_r=0, opacity=.8)
    svg.save(os.path.join(OUT, "ch06-600-120.svg"))

for fn in [fig_ladder, fig_shadows, fig_slices, fig_edge_rule, fig_24, fig_600]:
    fn(); print("ok", fn.__name__)
