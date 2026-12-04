"""All figures for Chapter 5 (Quaternions and the 3-sphere)."""
import math, os, sys, itertools
sys.path.insert(0, os.path.dirname(__file__))
from geom import add, sub, mul, dot, cross, norm, unit, mean, solids, faces, apply, rot_axis
from quat import *
from svgkit import SVG, shade, fmt, arc_path, c as cvar
from render3d import Camera, Scene, param_mesh
OUT = os.path.join(os.path.dirname(__file__), "..", "figures")
TAU = 2 * math.pi
CYCLE = ["coral", "gold", "sage", "teal", "indigo", "plum"]

# ---------- 5.1 Hamilton's rules ----------
def fig_rules():
    svg = SVG(880, 300, "Hamilton's multiplication rules")
    cx, cy, R = 170, 150, 92
    pos = {n: (cx + R * math.cos(math.radians(a)), cy - R * math.sin(math.radians(a))) for n, a in (("i", 90), ("j", -30), ("k", 210))}
    for a, b in (("i", "j"), ("j", "k"), ("k", "i")):
        (x0, y0), (x1, y1) = pos[a], pos[b]
        dx, dy = x1 - x0, y1 - y0; L = math.hypot(dx, dy)
        svg.line(x0 + dx / L * 24, y0 + dy / L * 24, x1 - dx / L * 26, y1 - dy / L * 26, stroke="indigo", sw=2, extra='marker-end="url(#arrow)"')
    for n, (x, y) in pos.items():
        svg.circle(x, y, 21, fill="paper", stroke="indigo", sw=2); svg.text(x, y + 7, n, size=22, italic=True)
    svg.text(cx, 284, "with the arrow: ij = k, jk = i, ki = j", size=12.5, fill="muted", cls="lab")
    # table
    names = ["1", "i", "j", "k"]; Q = {"1": ONE, "i": I, "j": J, "k": K}
    def name(q):
        for n, v in Q.items():
            if q == v: return n
            if q == tuple(-x for x in v): return "−" + n
    x0, y0, w = 400, 40, 88
    svg.text(x0 + 2.5 * w, y0 - 12, "row × column", size=12, fill="muted", cls="lab")
    for r, a in enumerate(names):
        svg.text(x0 + w / 2, y0 + (r + 1.5) * 48 + 7, a, size=20, italic=True, fill="indigo")
        svg.text(x0 + (r + 1.5) * w, y0 + 24, a, size=20, italic=True, fill="indigo")
        for cidx, b in enumerate(names):
            v = name(qmul(Q[a], Q[b])); neg = v.startswith("−") and r and cidx and r != cidx
            X, Y = x0 + (cidx + 1) * w, y0 + (r + 1) * 48
            svg.add(f'<rect x="{X + 3}" y="{Y + 3}" width="{w - 6}" height="42" rx="6" style="fill:{cvar("coral") if neg else cvar("paper-2") if False else cvar("faint")}" fill-opacity="{0.28 if neg else 0.35}"/>')
            svg.text(X + w / 2, Y + 31, v, size=20, italic=True)
    svg.text(x0 + 2.5 * w + 40, 284, "shaded: reversing the order gives a minus sign", size=12.5, fill="muted", cls="lab")
    svg.save(os.path.join(OUT, "ch05-rules.svg"))

# ---------- 5.2 spheres of each dimension ----------
def fig_spheres():
    svg = SVG(940, 330, "A circle, a sphere and a 3-sphere, each made of two halves")
    svg.parts.append('<defs><radialGradient id="ballg" cx="35%" cy="30%" r="75%"><stop offset="0" stop-color="#ffffff" stop-opacity=".9"/>'
                     '<stop offset=".5" stop-color="#ffffff" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".25"/></radialGradient></defs>')
    # circle = two arcs glued at two points
    cx, cy, r = 140, 140, 70
    svg.path(arc_path(cx, cy - 14, r, 0, 180), stroke="coral", sw=3.2)
    svg.path(arc_path(cx, cy + 14, r, 180, 360), stroke="teal", sw=3.2)
    for x in (cx - r, cx + r):
        svg.line(x, cy - 14, x, cy + 14, stroke="muted", sw=1, dash="2 3")
        svg.circle(x, cy - 14, 4.5, fill="ink"); svg.circle(x, cy + 14, 4.5, fill="ink")
    svg.text(cx, 260, "a circle", size=18, italic=True)
    svg.text(cx, 282, "two arcs, glued at their 2 end points", size=12, fill="muted", cls="lab")
    # sphere = two discs glued along a circle
    cx = 470
    for dy, col in ((-40, "coral"), (40, "teal")):
        svg.add(f'<ellipse cx="{cx}" cy="{cy + dy}" rx="95" ry="36" style="fill:{shade(col, .55)};stroke:{cvar("ink")}" stroke-width="1.4"/>')
    svg.line(cx - 95, cy - 40, cx - 95, cy + 40, stroke="muted", sw=1, dash="2 3"); svg.line(cx + 95, cy - 40, cx + 95, cy + 40, stroke="muted", sw=1, dash="2 3")
    svg.text(cx, 260, "a sphere", size=18, italic=True)
    svg.text(cx, 282, "two discs, glued along their boundary circles", size=12, fill="muted", cls="lab")
    # 3-sphere = two balls glued along their boundary spheres
    for dx, col in ((-62, "coral"), (62, "teal")):
        X = 790 + dx
        svg.add(f'<circle cx="{X}" cy="{cy}" r="56" style="fill:{shade(col, .5)};stroke:{cvar("ink")}" stroke-width="1.4"/>')
        svg.add(f'<circle cx="{X}" cy="{cy}" r="56" fill="url(#ballg)"/>')
    svg.text(790, cy + 6, "⟷", size=22, fill="ink")
    svg.text(790, 260, "a 3-sphere", size=18, italic=True)
    svg.text(790, 282, "two solid balls, glued along their boundary spheres", size=12, fill="muted", cls="lab")
    svg.save(os.path.join(OUT, "ch05-spheres.svg"))

# ---------- 5.3 the double cover ----------
def fig_double():
    svg = SVG(960, 400, "Turning by 720° to bring the quaternion back")
    # right: the circle of quaternions cos(θ/2) + sin(θ/2) k
    cx, cy, R = 755, 190, 128
    svg.add(f'<circle cx="{cx}" cy="{cy}" r="{R}" style="fill:none;stroke:{cvar("faint")}" stroke-width="2"/>')
    svg.line(cx - R - 20, cy, cx + R + 20, cy, stroke="muted", sw=.8); svg.line(cx, cy - R - 20, cx, cy + R + 20, stroke="muted", sw=.8)
    for k in range(9):
        th = 90 * k; a = math.radians(th / 2)
        x, y = cx + R * math.cos(a), cy - R * math.sin(a)
        col = "teal" if k in (0, 8) else ("coral" if k == 4 else "indigo")
        svg.circle(x, y, 7 if k in (0, 4, 8) else 5, fill=col, stroke="paper", sw=1.5)
        lab = f"{th}°" if k not in (0, 4, 8) else ""
        if lab:
            ox, oy = 26 * math.cos(a), -22 * math.sin(a)
            svg.text(x + ox, y + oy + 5, lab, size=13, fill="ink", anchor="middle")
    svg.text(cx - R - 14, cy - 10, "360°", size=13, fill="coral", anchor="end")
    svg.text(cx - R - 14, cy + 22, "q = −1", size=15, italic=True, fill="coral", anchor="end")
    svg.text(cx + R + 14, cy - 10, "0°, 720°", size=13, fill="teal", anchor="start")
    svg.text(cx + R + 14, cy + 22, "q = 1", size=15, italic=True, fill="teal", anchor="start")
    svg.path(arc_path(cx, cy, R * .72, 8, 172), stroke="indigo", sw=1.4, extra='marker-end="url(#arrow)"')
    svg.text(cx, 375, "q = cos(θ/2) + sin(θ/2) k as the turn θ grows", size=12.5, fill="muted", cls="lab")
    # left: the object turned by 0, 180, 360, 540, 720 about the vertical axis
    cam = Camera(azim=-60, elev=22)
    cube = solids()["cube"]; F = faces(cube)
    def colour(f):
        n = unit(mean([cube[i] for i in f]))
        return "coral" if n[2] > .9 else ("teal" if n[0] > .9 else ("gold" if n[1] > .9 else "faint"))
    for k, th in enumerate([0, 180, 360, 540, 720]):
        R3 = rot_axis((0, 0, 1), math.radians(th))
        P = [apply(R3, v) for v in cube]; X = 55 + 108 * k
        vis = []
        for f in F:
            n = unit(mean([P[i] for i in f]))
            if dot(n, cam.d) > 0: vis.append((f, n))
        for f, n in sorted(vis, key=lambda fn: cam.depth(mean([P[i] for i in fn[0]]))):
            # colour by the face's original identity
            svg.poly([cam.proj(P[i], X, 170, 26) for i in f], fill=shade(colour(f), dot(n, cam.light)), stroke="ink", sw=1)
        qv = from_axis_angle((0, 0, 1), math.radians(th))[0]
        svg.text(X, 232, f"{th}°", size=15, italic=True)
        svg.text(X, 254, "q = " + ("1" if qv > .5 else "−1" if qv < -.5 else "±k"[0:0] + ("k" if th in (180,) else "−k")), size=13,
                 fill="teal" if qv > .5 else ("coral" if qv < -.5 else "muted"), cls="lab")
    svg.text(270, 300, "the cube looks the same at 0°, 360° and 720°…", size=13, fill="muted", cls="lab")
    svg.text(270, 322, "…but its quaternion is 1, then −1, then 1 again", size=13, fill="muted", cls="lab")
    svg.save(os.path.join(OUT, "ch05-double-cover.svg"))

# ---------- 5.4 the Hopf fibration ----------
def hopf_fibre(base, N=110):
    """Unit quaternions q with q i q̄ = base (a unit 3-vector): q0 e^{iθ}."""
    x, y, z = base
    # a quaternion rotating (1,0,0) to base: half-way vector trick
    h = unit(add((1, 0, 0), base)) if abs(1 + x) > 1e-9 else (0, 0, 1)
    c = cross((1, 0, 0), h); q0 = (dot((1, 0, 0), h), *c)
    pts = []
    for k in range(N + 1):
        t = TAU * k / N; q = qmul(q0, (math.cos(t), math.sin(t), 0, 0))
        d = 1 - q[3]                         # stereographic projection from (0,0,0,1)
        pts.append((q[0] / d, q[1] / d, q[2] / d) if abs(d) > 1e-6 else None)
    return pts
def fig_hopf():
    svg = SVG(940, 520, "The Hopf fibration")
    cam = Camera(azim=-50, elev=28); sc = Scene(cam)
    lats = [(62, 12), (12, 16)]
    bases = []
    for li, (lat, n) in enumerate(lats):
        for k in range(n):
            lon = 360 * k / n + li * 7
            b = (math.sin(math.radians(lat)), math.cos(math.radians(lat)) * math.cos(math.radians(lon)), math.cos(math.radians(lat)) * math.sin(math.radians(lon)))
            bases.append((b, CYCLE[k % len(CYCLE)], li))
    for b, col, li in bases:
        pts = hopf_fibre(b)
        for a, c_ in zip(pts, pts[1:]):
            if a is None or c_ is None or norm(a) > 2.1 or norm(c_) > 2.1: continue
            sc.seg(a, c_, stroke=col, sw=2.4, bias=0.0)
    sc.render(svg, 330, 262, 120)
    # inset: the base sphere with the chosen points
    cam2 = Camera(azim=-50, elev=20); sc2 = Scene(cam2)
    for q4 in param_mesh(lambda u, v: (math.cos(v) * math.sin(u), math.sin(v) * math.sin(u), math.cos(u)), 0, math.pi, 18, 0, TAU, 36, lambda *a: "paper"):
        *P4, c_, n = q4; sc2.poly(P4, "faint", n, two_sided=False)
    sc2.render(svg, 800, 200, 85)
    for b, col, li in bases:
        p = (b[1], b[2], b[0])  # display the base sphere with the 'i' direction vertical
        if dot(p, cam2.d) > 0:
            x, y = cam2.proj(p, 800, 200, 85); svg.circle(x, y, 4.5, fill=col, stroke="paper", sw=1)
    svg.text(800, 318, "points on the sphere…", size=13, fill="muted", cls="lab")
    svg.text(330, 505, "…and the circle of quaternions above each one, seen through stereographic projection", size=13, fill="muted", cls="lab")
    svg.save(os.path.join(OUT, "ch05-hopf.svg"))

# ---------- 5.5 layers of the 120 ----------
def fig_layers():
    G = binary_icosahedral()
    from collections import Counter
    L = sorted(Counter(round(g[0], 6) for g in G).items(), reverse=True)
    svg = SVG(900, 330, "The 120 quaternions sorted by their real part")
    names = {1.0: "1", 0.809017: "φ/2", 0.5: "1/2", 0.309017: "1/(2φ)", 0.0: "0"}
    x0, base, W = 70, 250, 84
    for k, (v, n) in enumerate(L):
        x = x0 + k * W; h = n * 6
        col = ["teal", "indigo", "plum", "gold", "coral", "gold", "plum", "indigo", "teal"][k]
        svg.add(f'<rect x="{x}" y="{base - h}" width="{W - 22}" height="{h}" rx="4" style="fill:{shade(col, .45)}"/>')
        svg.text(x + (W - 22) / 2, base - h - 10, str(n), size=18, weight=600)
        lab = names.get(abs(v), f"{v:.3f}")
        svg.text(x + (W - 22) / 2, base + 24, ("−" if v < 0 else "") + lab, size=15, italic=True)
    svg.text(450, 308, "real part a of q = a + bi + cj + dk:  1 + 12 + 20 + 12 + 30 + 12 + 20 + 12 + 1 = 120", size=13, fill="muted", cls="lab")
    svg.save(os.path.join(OUT, "ch05-layers.svg"))

# ---------- 5.6 the 120 points, seen from 1 ----------
def fig_shells():
    G = binary_icosahedral()
    pts = []
    for g in G:
        if g[0] < -1e-9: continue                   # keep the half nearest to 1 (real part ≥ 0)
        d = 1 + g[0]; pts.append(((g[1] / d, g[2] / d, g[3] / d), round(g[0], 6)))
    cam = Camera(azim=-55, elev=18); sc = Scene(cam)
    layer_col = {1.0: "ink", 0.809017: "teal", 0.5: "indigo", 0.309017: "plum", 0.0: "coral"}
    # edges between nearest neighbours in the 3-sphere (distance 1/φ), drawn after projection
    full = [g for g in G if g[0] > -1e-9]
    for a, b in itertools.combinations(range(len(full)), 2):
        if abs(qnorm(tuple(x - y for x, y in zip(full[a], full[b]))) - 1 / PHI) < 1e-6:
            pa, pb = pts[a][0], pts[b][0]
            sc.seg(pa, pb, stroke="faint", sw=1.1, bias=-0.01)
    svg = SVG(900, 520, "Shells of the 120 quaternions")
    for p, lv in pts:
        sc.items.append((cam.depth(p) + 0.02, "flat", ([p], None, None, 0)))
    # render manually so points get proper circles
    P = lambda p: cam.proj(p, 330, 260, 205)
    for depth, kind, d in sorted(sc.items, key=lambda x: x[0]):
        if kind == "seg":
            p, q, stroke, sw, dash = d; svg.line(*P(p), *P(q), stroke=stroke, sw=sw)
        else:
            p = d[0][0]; lv = next(l for pp, l in pts if pp == p)
            r = 5 + 2.5 * (cam.depth(p) + 1)
            svg.circle(*P(p), r, fill=layer_col[lv], stroke="paper", sw=1.2)
    rows = [("ink", "1: the centre"), ("teal", "12 at real part φ/2: an icosahedron"), ("indigo", "20 at 1/2: a dodecahedron"),
            ("plum", "12 at 1/(2φ): a bigger icosahedron"), ("coral", "30 at 0: an icosidodecahedron")]
    for k, (c_, t) in enumerate(rows):
        svg.circle(640, 150 + 34 * k, 7, fill=c_); svg.text(656, 155 + 34 * k, t, size=15, anchor="start")
    svg.text(640, 350, "grey lines join nearest neighbours", size=13, fill="muted", anchor="start", cls="lab")
    svg.save(os.path.join(OUT, "ch05-shells.svg"))

for fn in [fig_rules, fig_spheres, fig_double, fig_hopf, fig_layers, fig_shells]:
    fn(); print("ok", fn.__name__)
