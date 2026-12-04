"""All figures for Chapter 2 (Surfaces)."""
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from geom import *
from svgkit import SVG, shade, fmt, c as cvar
from render3d import Camera, Scene, param_mesh

OUT = os.path.join(os.path.dirname(__file__), "..", "figures")
TAU = 2 * math.pi
R0, r0 = 2.0, 0.8  # torus radii (also used in check_ch02.py)

def torus(R=R0, r=r0):
    # x in [0,1] -> small circle (theta), y in [0,1] -> big circle (phi)
    return lambda th, ph: ((R + r * math.cos(th)) * math.cos(ph), (R + r * math.cos(th)) * math.sin(ph), r * math.sin(th))

def arrow_on_edge(svg, a, b, col, k=1, size=12):
    """k arrowheads at the middle of segment a->b (screen coords)."""
    dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy); ux, uy = dx / L, dy / L
    for j in range(k):
        off = (j - (k - 1) / 2) * size * 1.1
        mx, my = (a[0] + b[0]) / 2 + ux * off, (a[1] + b[1]) / 2 + uy * off
        tip = (mx + ux * size * .6, my + uy * size * .6)
        l = (mx - ux * size * .6 - uy * size * .55, my - uy * size * .6 + ux * size * .55)
        r = (mx - ux * size * .6 + uy * size * .55, my - uy * size * .6 - ux * size * .55)
        svg.poly([tip, l, r], fill=col, stroke=None)

def glued_square(svg, x0, y0, S, word, labels=True, grid=0):
    """Draw a square with edge-gluing arrows. word = 4 entries (label, dir) or (None, _) for free edges,
    in the order bottom, right, top, left (counter-clockwise)."""
    C = [(x0, y0 + S), (x0 + S, y0 + S), (x0 + S, y0), (x0, y0)]  # screen coords of c0..c3 (c0 bottom-left)
    svg.poly(C, fill=shade("paper", .2) if False else "paper", stroke=None)
    for g in range(1, grid):
        svg.line(x0 + S * g / grid, y0, x0 + S * g / grid, y0 + S, stroke="faint", sw=.8)
        svg.line(x0, y0 + S * g / grid, x0 + S, y0 + S * g / grid, stroke="faint", sw=.8)
    cols = {"a": "coral", "b": "gold"}
    for i, (lab, d) in enumerate(word):
        a, b = C[i], C[(i + 1) % 4]
        if lab is None:
            svg.line(*a, *b, stroke="muted", sw=1.2, dash="4 4"); continue
        svg.line(*a, *b, stroke=cols[lab], sw=3)
        if d < 0: a, b = b, a
        arrow_on_edge(svg, a, b, cols[lab], k=1 if lab == "a" else 2)

# ---------- 2.1 wrap-around screen and the same path on a doughnut ----------
def fig_screen():
    svg = SVG(860, 380, "A wrap-around screen is a torus")
    x0, y0, S = 40, 30, 280
    glued_square(svg, x0, y0, S, [("a", 1), ("b", 1), ("a", -1), ("b", -1)], grid=0)
    p, q = 3, 1  # path crosses the gold (left/right) edges 3 times, the coral (top/bottom) edges once
    N = 600; prev = None
    for i in range(N + 1):
        t = i / N; x, y = (p * t) % 1, (q * t) % 1
        pt = (x0 + S * x, y0 + S * (1 - y))
        if prev and abs(pt[0] - prev[0]) < S / 2 and abs(pt[1] - prev[1]) < S / 2:
            svg.line(*prev, *pt, stroke="indigo", sw=2.4)
        prev = pt
    # little ship at start, pointing along the path
    ang = math.atan2(q, p); sx, sy = x0 + S * .12, y0 + S * (1 - .18)
    sx, sy = x0 + S * (p * .06 % 1), y0 + S * (1 - q * .06 % 1)
    pts = [(14, 0), (-8, 7), (-4, 0), (-8, -7)]
    svg.poly([(sx + u * math.cos(ang) + v * math.sin(ang), sy - u * math.sin(ang) + v * math.cos(ang)) for u, v in pts], fill="ink", stroke=None)
    svg.text(x0 + S / 2, y0 + S + 30, "glue the coral edges, then the gold ones", size=13, fill="muted", cls="lab")
    # torus with the same path
    cam = Camera(azim=-90, elev=50); sc = Scene(cam); f = torus()
    for q4 in param_mesh(lambda x, y: f(TAU * x, TAU * y), 0, 1, 28, 0, 1, 64, lambda i, j, u, v: "teal"):
        *P4, col, n = q4; sc.poly(P4, col, n, two_sided=False)
    N = 800
    for i in range(N):
        t0, t1 = i / N, (i + 1) / N
        a, b = f(TAU * p * t0, TAU * q * t0), f(TAU * p * t1, TAU * q * t1)
        a, b = mul(a, 1.012), mul(b, 1.012)
        sc.seg(a, b, stroke="coral", sw=3, bias=0.03)
    sc.render(svg, 620, 175, 72)
    svg.text(620, 362, "the same path, drawn on the doughnut", size=13, fill="muted", cls="lab")
    svg.save(os.path.join(OUT, "ch02-wraparound.svg"))

# ---------- 2.2 square -> cylinder -> torus ----------
def fig_glue_steps():
    svg = SVG(900, 330, "Gluing a square into a torus")
    glued_square(svg, 30, 60, 170, [("a", 1), ("b", 1), ("a", -1), ("b", -1)], grid=6)
    svg.text(115, 280, "a square with gluing rules", size=13, fill="muted", cls="lab")
    def colr(x, y):
        if x < 0.06 or x > 0.94: return "gold"   # gold = left/right edges of the square
        if y < 0.04 or y > 0.96: return "coral"  # coral = top/bottom edges
        return "indigo"
    # cylinder: square's left/right (coral) edges glued; height = y
    cam = Camera(azim=-60, elev=22); sc = Scene(cam)
    a0 = math.radians(-60)
    def cyl(x, y): return (math.cos(TAU * y + a0), math.sin(TAU * y + a0), 2.6 * (x - .5))
    for q4 in param_mesh(cyl, 0, 1, 12, 0, 1, 48, lambda i, j, u, v: colr(u, v)):
        *P4, col, n = q4; sc.poly(P4, col, n)
    sc.render(svg, 430, 160, 62)
    svg.text(430, 280, "glue coral to coral: a tube", size=13, fill="muted", cls="lab")
    cam = Camera(azim=-60, elev=35); sc = Scene(cam); f = torus()
    for q4 in param_mesh(lambda x, y: f(TAU * x - math.pi, TAU * y + math.radians(-75)), 0, 1, 24, 0, 1, 56, lambda i, j, u, v: colr(u, v)):
        *P4, col, n = q4; sc.poly(P4, col, n, two_sided=False)
    sc.render(svg, 730, 160, 52)
    svg.text(730, 280, "bend it round, glue gold to gold: a torus", size=13, fill="muted", cls="lab")
    for x in (290, 590):
        svg.line(x - 25, 160, x + 15, 160, stroke="muted", sw=1.4, extra='marker-end="url(#arrow)"')
    svg.save(os.path.join(OUT, "ch02-glue-steps.svg"))

# ---------- 2.3 picture-frame polyhedron ----------
def fig_frame():
    outer = [(0, 0), (3, 0), (3, 3), (0, 3)]; inner = [(1, 1), (2, 1), (2, 2), (1, 2)]
    H = 0.8
    cam = Camera(azim=-58, elev=38); sc = Scene(cam)
    c = (1.5, 1.5, H / 2)
    def P(x, y, z): return (x - c[0], y - c[1], z - c[2])
    faces = []
    for z in (0, H):
        for k in range(4):
            faces.append([P(*outer[k], z), P(*outer[(k + 1) % 4], z), P(*inner[(k + 1) % 4], z), P(*inner[k], z)])
    for ring_, sgn in ((outer, 1), (inner, -1)):
        for k in range(4):
            a, b = ring_[k], ring_[(k + 1) % 4]
            faces.append([P(*a, 0), P(*b, 0), P(*b, H), P(*a, H)])
    for f in faces:
        n = unit(cross(sub(f[1], f[0]), sub(f[2], f[0])))
        m = mean(f)
        # orient normals outward: away from the solid's material (test a point just off the face)
        probe = add(m, mul(n, 0.05)); x, y, z = probe[0] + c[0], probe[1] + c[1], probe[2] + c[2]
        inside = (0 < x < 3 and 0 < y < 3 and 0 < z < H) and not (1 < x < 2 and 1 < y < 2)
        if inside: n = mul(n, -1)
        sc.poly(f, "gold", n, two_sided=False, stroke="ink", sw=1.1)
    svg = SVG(820, 420, "A picture-frame polyhedron")
    sc.render(svg, 300, 215, 88)
    for (x, y), lab, col in [(p, "+90°", "coral") for p in outer] + [(p, "−90°", "teal") for p in inner]:
        p3 = P(x, y, H); sx, sy = cam.proj(p3, 300, 215, 88)
        svg.circle(sx, sy, 7, fill=col, stroke="paper", sw=1.5)
    lines = [("16 corners, 32 edges, 16 faces", 17, "ink"), ("V − E + F = 16 − 32 + 16 = 0", 17, "ink"), ("", 8, "ink"),
             ("each outer corner: 3 right angles,", 14, "ink"), ("gap +90°  (8 of them)", 14, "coral"),
             ("each inner corner: 270° + 90° + 90°,", 14, "ink"), ("gap −90°  (8 of them)", 14, "teal"), ("", 8, "ink"),
             ("total gap: 0°", 17, "ink")]
    y = 120
    for s_, size, col in lines:
        svg.text(560, y, s_, size=size, fill=col, anchor="start"); y += size + 9
    svg.save(os.path.join(OUT, "ch02-picture-frame.svg"))

# ---------- 2.4 curvature of the torus ----------
def fig_curvature():
    cam = Camera(azim=-60, elev=38); sc = Scene(cam); f = torus()
    def col(i, j, th, ph):
        K = math.cos(th) / (r0 * (R0 + r0 * math.cos(th)))
        if abs(math.cos(th)) < 0.13: return "gold"
        return "coral" if K > 0 else "teal"
    for q4 in param_mesh(f, -math.pi, math.pi, 36, 0, TAU, 72, col):
        *P4, c_, n = q4; sc.poly(P4, c_, n, two_sided=False)
    svg = SVG(820, 380, "Curvature on a torus")
    sc.render(svg, 280, 190, 78)
    rows = [("coral", "positive curvature: the outside,", "curved like a ball"), ("teal", "negative curvature: the inside,", "curved like a saddle"),
            ("gold", "zero curvature: the top and", "bottom circles, flat in one direction")]
    y = 120
    for c_, a, b in rows:
        svg.add(f'<rect x="560" y="{y - 13}" width="16" height="16" rx="3" style="fill:{cvar(c_)}"/>')
        svg.text(586, y, a, size=15, anchor="start")
        if b: svg.text(586, y + 20, b, size=15, anchor="start")
        y += 62
    svg.text(560, y + 8, "coral total = +720°,  teal total = −720°", size=14, anchor="start", italic=True)
    svg.save(os.path.join(OUT, "ch02-curvature.svg"))

# ---------- 2.5 Möbius strip with a travelling flag ----------
def mobius(u, s, w=0.5):
    return ((1 + w * s * math.cos(u / 2)) * math.cos(u), (1 + w * s * math.cos(u / 2)) * math.sin(u), w * s * math.sin(u / 2))
def fig_mobius():
    cam = Camera(azim=-75, elev=32); sc = Scene(cam)
    for q4 in param_mesh(lambda u, s: mobius(u, s), 0, TAU, 120, -1, 1, 8, lambda i, j, u, v: "gold"):
        *P4, c_, n = q4; sc.poly(P4, c_, n)
    # centre line
    N = 240
    for i in range(N):
        a, b = mobius(TAU * i / N, 0), mobius(TAU * (i + 1) / N, 0)
        sc.seg(a, b, stroke="ink", sw=1.4, dash="5 4", bias=0.01)
    # flag shape in (along, across) coordinates
    F = [(-.09, -.16), (-.09, .2), (.11, .2), (.11, .13), (-.03, .13), (-.03, .04), (.08, .04), (.08, -.03), (-.03, -.03), (-.03, -.16)]
    def flag(u0, fill, shift=0.0):
        h = 1e-4
        T = unit(sub(mobius(u0 + h, 0), mobius(u0 - h, 0)))
        W = unit(sub(mobius(u0, h), mobius(u0, -h)))
        pts = [add(mobius(u0, 0), add(mul(T, a * 1.4 + shift), mul(W, -b * 1.4))) for a, b in F]
        sc.flat(pts, fill, bias=0.06, stroke="paper", sw=0.8)
    def vis(u):
        h = 1e-4
        T = sub(mobius(u + h, 0), mobius(u - h, 0)); W = sub(mobius(u, h), mobius(u, -h))
        return abs(dot(unit(cross(T, W)), cam.d))
    u_f = math.atan2(cam.d[1], cam.d[0])  # the point of the centre line nearest the viewer
    for u0 in (u_f - 0.25, u_f + math.pi):
        flag(u0, "coral")
    flag(u_f - 0.25 + TAU, "teal", shift=0.42)
    svg = SVG(820, 400, "A Möbius strip reverses orientation")
    sc.render(svg, 300, 200, 150)
    txt = [("Slide the red F along the dashed", 15, "ink"), ("centre line. After one full trip it", 15, "ink"),
           ("comes back as the teal letter:", 15, "ink"), ("its mirror image.", 15, "ink"), ("", 8, "ink"),
           ("No amount of sliding within the", 14, "muted"), ("surface can turn it back.", 14, "muted")]
    y = 140
    for s_, size, col in txt:
        svg.text(560, y, s_, size=size, fill=col, anchor="start"); y += size + 9
    svg.save(os.path.join(OUT, "ch02-mobius.svg"))

# ---------- 2.6 gluing gallery ----------
def fig_gallery():
    items = [("sphere", [("a", 1), ("a", -1), ("b", 1), ("b", -1)], "χ = 2 · two-sided"),
             ("torus", [("a", 1), ("b", 1), ("a", -1), ("b", -1)], "χ = 0 · two-sided"),
             ("Klein bottle", [("a", 1), ("b", 1), ("a", -1), ("b", 1)], "χ = 0 · one-sided"),
             ("projective plane", [("a", 1), ("b", 1), ("a", 1), ("b", 1)], "χ = 1 · one-sided"),
             ("cylinder", [(None, 1), ("b", 1), (None, 1), ("b", -1)], "has two boundary circles"),
             ("Möbius strip", [(None, 1), ("b", 1), (None, 1), ("b", 1)], "one boundary circle · one-sided")]
    svg = SVG(900, 560, "Six surfaces from one square")
    for k, (name, w, note) in enumerate(items):
        col, row = k % 4, k // 4
        if row == 1: col += 1
        x0, y0 = 40 + col * 215, 30 + row * 270
        glued_square(svg, x0 + 15, y0, 140, w)
        svg.text(x0 + 85, y0 + 182, name, size=18, italic=True)
        svg.text(x0 + 85, y0 + 204, note, size=12, fill="muted", cls="lab")
    svg.save(os.path.join(OUT, "ch02-gluing-gallery.svg"))

# ---------- 2.7 Klein bottle ----------
def klein(u, v):
    cu, su, cv, sv = math.cos(u), math.sin(u), math.cos(v), math.sin(v)
    x = -2 / 15 * cu * (3 * cv - 30 * su + 90 * cu ** 4 * su - 60 * cu ** 6 * su + 5 * cu * cv * su)
    y = -1 / 15 * su * (3 * cv - 3 * cu ** 2 * cv - 48 * cu ** 4 * cv + 48 * cu ** 6 * cv - 60 * su + 5 * cu * cv * su
                        - 5 * cu ** 3 * cv * su - 80 * cu ** 5 * cv * su + 80 * cu ** 7 * cv * su)
    z = 2 / 15 * (3 + 5 * cu * su) * sv
    return (x, z, -y)
def fig_klein():
    cam = Camera(azim=-62, elev=12); sc = Scene(cam)
    for q4 in param_mesh(klein, 0, math.pi, 90, 0, TAU, 36, lambda i, j, u, v: "plum" if (j // 3) % 2 else "indigo"):
        *P4, c_, n = q4; sc.poly(P4, c_, n)
    svg = SVG(700, 460, "A Klein bottle, squeezed into three dimensions")
    pts = [klein(math.pi * i / 60, TAU * j / 24) for i in range(61) for j in range(24)]
    xs = [dot(p, cam.right) for p in pts]; ys = [dot(p, cam.up) for p in pts]
    s = 400 / max(max(ys) - min(ys), max(xs) - min(xs) * 1.0)
    cx = 350 - s * (max(xs) + min(xs)) / 2; cy = 230 + s * (max(ys) + min(ys)) / 2
    sc.render(svg, cx, cy, s, quant=30)
    svg.save(os.path.join(OUT, "ch02-klein-bottle.svg"))

# ---------- 2.8 the orientable family ----------
def fig_family():
    svg = SVG(940, 250, "Sphere, torus, two-holed and three-holed torus")
    def hole(x, y, w=24):
        svg.path(f"M{x - w},{y} Q{x},{y + 13} {x + w},{y}", stroke="ink", sw=1.6)
        svg.path(f"M{x - w * .72},{y + 5} Q{x},{y - 7} {x + w * .72},{y + 5}", stroke="ink", sw=1.6)
    fill = shade("teal", .55)
    def ell(x, y, rx, ry, style):
        svg.add(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" style="{style}"/>')
    cy = 105
    svg.circle(90, cy, 60, fill=fill, stroke="ink", sw=1.6)
    svg.path(f"M30,{cy} Q90,{cy + 24} 150,{cy}", stroke="ink", sw=1, extra='stroke-dasharray="3 4"')
    for cx, n in [(275, 1), (490, 2), (770, 3)]:
        xs = [cx + 92 * (k - (n - 1) / 2) for k in range(n)]
        for x in xs: ell(x, cy, 66, 46, f"fill:none;stroke:var(--ink,#1f2430);stroke-width:3.2")
        for x in xs: ell(x, cy, 66, 46, f"fill:{fill};stroke:none")
        for x in xs: hole(x, cy - 3)
    for cx, name, chi in [(90, "sphere", 2), (275, "torus", 0), (490, "two holes", -2), (770, "three holes", -4)]:
        svg.text(cx, 205, name, size=17, italic=True)
        svg.text(cx, 228, f"χ = {chi}".replace("-", "−"), size=14, fill="muted")
    svg.save(os.path.join(OUT, "ch02-family.svg"))

for fn in [fig_screen, fig_glue_steps, fig_frame, fig_curvature, fig_mobius, fig_gallery, fig_klein, fig_family]:
    fn(); print("ok", fn.__name__)
