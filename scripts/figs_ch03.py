"""All figures for Chapter 3 (The Riemann Sphere)."""
import cmath, math, os, sys, subprocess, tempfile
sys.path.insert(0, os.path.dirname(__file__))
from geom import *
from cplx import to_plane, to_sphere, klein_vertices, INF, PHI, EPS5
from svgkit import SVG, shade, fmt, arc_path, c as cvar
from render3d import Camera, Scene, param_mesh

OUT = os.path.join(os.path.dirname(__file__), "..", "figures")
TAU = 2 * math.pi

def axes(svg, cx, cy, s, R, labels=True, unit_circle=False):
    svg.line(cx - R * s, cy, cx + R * s, cy, stroke="muted", sw=1)
    svg.line(cx, cy + R * s, cx, cy - R * s, stroke="muted", sw=1)
    if unit_circle: svg.add(f'<circle cx="{cx}" cy="{cy}" r="{s}" style="fill:none;stroke:{cvar("faint")}" stroke-width="1.2" stroke-dasharray="3 4"/>')

def arrow(svg, x0, y0, x1, y1, col, sw=2.4):
    svg.line(x0, y0, x1, y1, stroke=col, sw=sw)
    a = math.atan2(y1 - y0, x1 - x0); L = 10
    svg.poly([(x1, y1), (x1 - L * math.cos(a - .35), y1 - L * math.sin(a - .35)), (x1 - L * math.cos(a + .35), y1 - L * math.sin(a + .35))], fill=col, stroke=None)

# ---------- 3.1 numbers as arrows ----------
def fig_arrows():
    svg = SVG(940, 330, "Complex numbers as arrows")
    # (a) multiplying by i is a quarter turn
    cx, cy, s = 150, 160, 95
    axes(svg, cx, cy, s, 1.45, unit_circle=True)
    pts = [(1, "1"), (1j, "i"), (-1, "−1"), (-1j, "−i")]
    for k, (z, lab) in enumerate(pts):
        x, y = cx + s * z.real, cy - s * z.imag
        svg.circle(x, y, 5.5, fill="indigo")
        dx = 16 if z.real >= 0 else -16; dy = -12 if z.imag >= 0 else 22
        svg.text(x + (dx if z.imag == 0 else 14), y + (dy if z.real == 0 else -10), lab, size=16, italic=True)
        a0 = 90 * k + 8; a1 = 90 * (k + 1) - 8
        svg.path(arc_path(cx, cy, s * .62, a0, a1), stroke="coral", sw=1.6, extra='marker-end="url(#arrow)"')
    svg.text(cx, 300, "× i turns every arrow a quarter turn", size=13, fill="muted", cls="lab")
    # (b) lengths multiply, angles add
    cx, cy, s = 420, 245, 72
    svg.line(cx - 20, cy, cx + 3.2 * s, cy, stroke="muted", sw=1); svg.line(cx, cy + 20, cx, cy - 3 * s, stroke="muted", sw=1)
    z = cmath.rect(1.6, math.radians(25)); w = cmath.rect(1.4, math.radians(45)); zw = z * w
    for v, col, lab in [(z, "teal", "z"), (w, "gold", "w"), (zw, "coral", "zw")]:
        arrow(svg, cx, cy, cx + s * v.real, cy - s * v.imag, col)
        svg.text(cx + s * v.real * 1.08 + 8, cy - s * v.imag * 1.08, lab, size=17, italic=True, fill=col, anchor="start")
    for v, r, col, lab in [(z, 1.02, "teal", "25°"), (w, 0.72, "gold", "45°"), (zw, 1.32, "coral", "70°")]:
        svg.path(arc_path(cx, cy, s * r, 0, math.degrees(cmath.phase(v))), stroke=col, sw=1.2)
    svg.text(cx + 90, 300, "lengths 1.6 × 1.4 = 2.24, angles 25° + 45° = 70°", size=13, fill="muted", cls="lab")
    # (c) fifth roots of unity
    cx, cy, s = 790, 160, 100
    axes(svg, cx, cy, s, 1.4, unit_circle=True)
    R = [cmath.exp(2j * math.pi * k / 5) for k in range(5)]
    svg.poly([(cx + s * r.real, cy - s * r.imag) for r in R], fill=shade("plum", .9), stroke="plum", sw=1.6, opacity=.35)
    labs = ["1", "ε", "ε²", "ε³", "ε⁴"]
    for r, lab in zip(R, labs):
        x, y = cx + s * r.real, cy - s * r.imag
        svg.circle(x, y, 5.5, fill="plum")
        svg.text(x + 18 * r.real + (6 if r.real > 0 else -2), y - 18 * r.imag + 5, lab, size=16, italic=True)
    svg.text(cx, 300, "the five solutions of z⁵ = 1", size=13, fill="muted", cls="lab")
    svg.save(os.path.join(OUT, "ch03-arrows.svg"))

# ---------- 3.2 stereographic projection, side view ----------
def fig_stereo():
    svg = SVG(900, 380, "Stereographic projection seen from the side")
    cx, cy, s = 450, 215, 120
    svg.add(f'<circle cx="{cx}" cy="{cy}" r="{s}" style="fill:{shade("teal", .85)};stroke:{cvar("ink")}" stroke-width="1.5"/>')
    svg.line(30, cy, 870, cy, stroke="ink", sw=1.5)
    svg.text(845, cy + 22, "the plane", size=12, fill="muted", cls="lab")
    N = (cx, cy - s)
    svg.circle(*N, 6, fill="ink"); svg.text(cx, cy - s - 14, "N  ↦  ∞", size=16, italic=True)
    svg.circle(cx, cy + s, 6, fill="ink"); svg.text(cx + 14, cy + s + 22, "S  ↦  0", size=16, italic=True, anchor="start")
    cols = ["coral", "gold", "indigo", "plum", "sage"]
    for k, ang in enumerate([-60, -20, 15, 50]):  # angle of P measured from the centre, degrees below horizontal negative
        a = math.radians(ang)
        P = (cx + s * math.cos(a), cy - s * math.sin(a))
        # ray from N through P meets y=cy at:
        t = (cy - N[1]) / (P[1] - N[1]); Z = (N[0] + t * (P[0] - N[0]), cy)
        col = cols[k]
        end = Z if t >= 1 else P
        svg.line(*N, *(Z if t > 1 else P), stroke=col, sw=1.6)
        if t < 1: svg.line(*P, *Z, stroke=col, sw=1.6, dash="4 4")
        svg.circle(*P, 5, fill=col); svg.circle(*Z, 5, fill=col, stroke="paper", sw=1.5)
        svg.text(Z[0], Z[1] + 24, f"z{'₁₂₃₄'[k]}", size=15, italic=True, fill=col)
        svg.text(P[0] + (12 if P[0] > cx else -12), P[1] - 6, f"P{'₁₂₃₄'[k]}", size=15, italic=True, fill=col,
                 anchor="start" if P[0] > cx else "end")
    svg.text(cx, 368, "southern half → inside the unit circle · equator stays put · northern half → outside", size=13, fill="muted", cls="lab")
    svg.save(os.path.join(OUT, "ch03-stereographic.svg"))

# ---------- 3.3 polar grid on the plane and on the sphere ----------
def cell_colour(z):
    r = abs(z); k = math.floor(2 * math.log(r, 2)) if r > 0 else -99
    j = math.floor(cmath.phase(z) / (TAU / 12))
    return ["teal", "gold"][(k + j) % 2]
def fig_polar():
    svg = SVG(900, 380, "A polar grid on the plane and on the sphere")
    cx, cy, s = 200, 190, 55
    # draw cells as polygons in the plane window
    rings = [2 ** (k / 2) for k in range(-6, 6)]
    for k in range(len(rings) - 1):
        for j in range(12):
            r0, r1 = rings[k], rings[k + 1]; a0, a1 = TAU * j / 12, TAU * (j + 1) / 12
            pts = [cmath.rect(r0, a0 + (a1 - a0) * t / 6) for t in range(7)] + [cmath.rect(r1, a1 - (a1 - a0) * t / 6) for t in range(7)]
            col = cell_colour(cmath.rect((r0 * r1) ** .5, (a0 + a1) / 2))
            svg.poly([(cx + s * p.real, cy - s * p.imag) for p in pts], fill=shade(col, .45), stroke=None)
    svg.add(f'<rect x="{cx - 170}" y="{cy - 170}" width="340" height="340" style="fill:none;stroke:{cvar("faint")}"/>')
    svg.add(f'<circle cx="{cx}" cy="{cy}" r="{s}" style="fill:none;stroke:{cvar("ink")}" stroke-width="1.4" stroke-dasharray="4 3"/>')
    svg.text(cx, 372, "the plane (rings grow by ×√2)", size=13, fill="muted", cls="lab")
    # clip the plane picture to its frame
    svg.parts.insert(0, f'<clipPath id="pc"><rect x="{cx - 170}" y="{cy - 170}" width="340" height="340"/></clipPath>')
    body = svg.parts[1:]; svg.parts = [svg.parts[0], '<g clip-path="url(#pc)">'] + body[:-3] + ['</g>'] + body[-3:]
    # sphere
    cam = Camera(azim=-70, elev=25); sc = Scene(cam)
    def f(u, v):  # u: latitude-ish via z radius, v: angle
        return (math.cos(v) * math.sin(u), math.sin(v) * math.sin(u), -math.cos(u))
    for q4 in param_mesh(f, 0.0005, math.pi - 0.0005, 64, 0, TAU, 72,
                         lambda i, j, u, v: cell_colour(to_plane(f(u, v)))):
        *P4, col, n = q4; sc.poly(P4, col, n, two_sided=False)
    # equator
    for i in range(120):
        a, b = (math.cos(TAU * i / 120), math.sin(TAU * i / 120), 0), (math.cos(TAU * (i + 1) / 120), math.sin(TAU * (i + 1) / 120), 0)
        sc.seg(mul(a, 1.003), mul(b, 1.003), stroke="ink", sw=1.4, bias=0.01, dash="4 3")
    sc.render(svg, 650, 190, 150, quant=20)
    svg.text(650, 372, "the same cells on the sphere", size=13, fill="muted", cls="lab")
    svg.save(os.path.join(OUT, "ch03-polar-grid.svg"))

# ---------- 3.4 z -> 1/z on lines ----------
def fig_inverse():
    svg = SVG(900, 400, "The map z ↦ 1/z turns lines into circles")
    W = 2.4
    def panel(cx, cy, s, curves, title):
        svg.parts.append(f'<clipPath id="cl{cx}"><rect x="{cx - W * s}" y="{cy - W * s}" width="{2 * W * s}" height="{2 * W * s}"/></clipPath>')
        svg.add(f'<g clip-path="url(#cl{cx})">')
        axes(svg, cx, cy, s, W, unit_circle=True)
        for pts, col in curves:
            seg = []
            for p in pts + [None]:
                if p is None or abs(p) > 50:
                    if len(seg) > 1:
                        svg.poly([(cx + s * q.real, cy - s * q.imag) for q in seg], stroke=col, sw=1.8, closed=False)
                    seg = []; continue
                seg.append(p)
        svg.add("</g>")
        svg.add(f'<rect x="{cx - W * s}" y="{cy - W * s}" width="{2 * W * s}" height="{2 * W * s}" style="fill:none;stroke:{cvar("faint")}"/>')
        svg.text(cx, cy + W * s + 26, title, size=13, fill="muted", cls="lab")
    ts = [math.sinh(u / 40) for u in range(-400, 401)]
    lines, images = [], []
    for c_, col in [(0.5, "coral"), (1.0, "gold"), (1.6, "plum")]:
        L = [complex(c_, t) for t in ts]; lines.append((L, col)); images.append(([1 / z for z in L], col))
        L = [complex(t, c_) for t in ts]; lines.append((L, "teal" if col == "coral" else "indigo" if col == "gold" else "sage"))
        images.append(([1 / z for z in L], "teal" if col == "coral" else "indigo" if col == "gold" else "sage"))
    panel(215, 180, 62, lines, "vertical and horizontal lines")
    panel(685, 180, 62, images, "after z ↦ 1/z: circles through 0")
    arrow(svg, 420, 180, 478, 180, "ink", sw=1.4)
    svg.text(449, 166, "1/z", size=16, italic=True)
    svg.save(os.path.join(OUT, "ch03-inverse.svg"))

# ---------- 3.5 Klein's icosahedron on the plane ----------
def great_arc(p, q, n=60):
    w = math.acos(max(-1, min(1, dot(p, q))))
    return [add(mul(p, math.sin((1 - t / n) * w) / math.sin(w)), mul(q, math.sin(t / n * w) / math.sin(w))) for t in range(n + 1)]
def fig_klein_plane():
    V = klein_vertices(); P = [to_sphere(z) for z in V]
    edge = min(norm(sub(p, q)) for i, p in enumerate(P) for q in P[i + 1:])
    E = [(i, j) for i in range(12) for j in range(i + 1, 12) if abs(norm(sub(P[i], P[j])) - edge) < 1e-9]
    assert len(E) == 30
    svg = SVG(900, 520, "The icosahedron drawn on the Riemann sphere and on the plane")
    cx, cy, s, Wd = 250, 255, 92, 2.6
    svg.parts.append(f'<clipPath id="kp"><rect x="{cx - Wd * s}" y="{cy - Wd * s}" width="{2 * Wd * s}" height="{2 * Wd * s}"/></clipPath>')
    svg.add('<g clip-path="url(#kp)">')
    axes(svg, cx, cy, s, Wd, unit_circle=True)
    for i, j in E:
        pts = [to_plane(p) for p in great_arc(P[i], P[j])]
        pts = [p for p in pts if p != INF and abs(p) < 40]
        svg.poly([(cx + s * z.real, cy - s * z.imag) for z in pts], stroke="indigo", sw=1.8, closed=False)
    svg.add("</g>")
    svg.add(f'<rect x="{cx - Wd * s}" y="{cy - Wd * s}" width="{2 * Wd * s}" height="{2 * Wd * s}" style="fill:none;stroke:{cvar("faint")}"/>')
    for z in V:
        if z == INF: continue
        col = "coral" if abs(z) < 1e-9 else ("gold" if abs(z) < 1 else "teal")
        svg.circle(cx + s * z.real, cy - s * z.imag, 6, fill=col, stroke="paper", sw=1.5)
    svg.text(cx + 10, cy - 10, "0", size=15, italic=True, anchor="start")
    svg.text(cx, cy + Wd * s + 26, "edges to ∞ run off as straight rays", size=13, fill="muted", cls="lab")
    # sphere view
    cam = Camera(azim=-80, elev=22); sc = Scene(cam)
    for q4 in param_mesh(lambda u, v: (math.cos(v) * math.sin(u), math.sin(v) * math.sin(u), math.cos(u)), 0, math.pi, 24, 0, TAU, 48, lambda *a: "faint"):
        *P4, col, n = q4; sc.poly(P4, "paper", n, two_sided=False)
    for i, j in E:
        arc = great_arc(P[i], P[j], 30)
        for a, b in zip(arc, arc[1:]):
            sc.seg(mul(a, 1.004), mul(b, 1.004), stroke="indigo", sw=1.8, bias=0.06)
    sc.render(svg, 690, 235, 155, quant=20)
    for z, p in zip(V, P):
        if dot(p, cam.d) <= 0.02: continue
        col = "coral" if (z == 0 or z == INF) else ("gold" if abs(z) < 1 else "teal")
        x, y = cam.proj(p, 690, 235, 155); svg.circle(x, y, 6, fill=col, stroke="paper", sw=1.5)
    north = cam.proj((0, 0, 1), 690, 235, 155); svg.text(north[0] + 12, north[1] - 8, "∞", size=18, anchor="start")
    lines = [("0 and ∞: the two poles", "coral"), ("εᵏ/φ: five corners on |z| = 1/φ", "gold"), ("−εᵏφ: five corners on |z| = φ", "teal")]
    for k, (t, col) in enumerate(lines):
        svg.circle(560, 438 + 24 * k, 6, fill=col); svg.text(574, 443 + 24 * k, t, size=14, anchor="start")
    svg.save(os.path.join(OUT, "ch03-klein-icosahedron.svg"))

# ---------- 3.6 the tiled plane (raster) ----------
def fig_tiled_plane():
    tmp = os.path.join(tempfile.gettempdir(), "ch03-tiling.ppm")
    subprocess.run(["node", os.path.join(os.path.dirname(__file__), "raster_ch03.js"), tmp, "1800", "3.0"], check=True)
    from PIL import Image
    Image.open(tmp).resize((900, 900), Image.LANCZOS).save(os.path.join(OUT, "ch03-tiled-plane.png"), optimize=True)
    os.remove(tmp)

for fn in [fig_arrows, fig_stereo, fig_polar, fig_inverse, fig_klein_plane, fig_tiled_plane]:
    fn(); print("ok", fn.__name__)
