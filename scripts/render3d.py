"""Orthographic renderer for convex polyhedra and triangle meshes -> svgkit SVG."""
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from geom import *
from svgkit import shade

class Camera:
    def __init__(self, azim=-60, elev=22, up=(0, 0, 1)):
        a, e = math.radians(azim), math.radians(elev)
        self.d = (math.cos(e) * math.cos(a), math.cos(e) * math.sin(a), math.sin(e))
        self.right = unit(cross(up, self.d)); self.up = cross(self.d, self.right)
        self.light = unit(add(add(mul(self.right, -0.45), mul(self.up, 0.75)), mul(self.d, 0.6)))
    def proj(self, p, cx, cy, s):
        return (cx + s * dot(p, self.right), cy - s * dot(p, self.up))
    def depth(self, p): return dot(p, self.d)

def draw_solid(svg, cam, P, F, cx, cy, s, color="indigo", edge_sw=1.1, back_edges=True,
               fill=True, front_edges=True, opacity=1.0, edge_color="ink"):
    c0 = mean(P)
    vis, hid = [], []
    for f in F:
        n = unit(cross(sub(P[f[1]], P[f[0]]), sub(P[f[2]], P[f[0]])))
        if dot(n, sub(mean([P[i] for i in f]), c0)) < 0: n = mul(n, -1)
        (vis if dot(n, cam.d) > 1e-9 else hid).append((f, n))
    if back_edges:
        for f, n in hid:
            for a, b in zip(f, f[1:] + f[:1]):
                svg.line(*cam.proj(P[a], cx, cy, s), *cam.proj(P[b], cx, cy, s), stroke="muted", sw=0.7, dash="2 3")
    for f, n in sorted(vis, key=lambda fn: cam.depth(mean([P[i] for i in fn[0]]))):
        pts = [cam.proj(P[i], cx, cy, s) for i in f]
        svg.poly(pts, fill=shade(color, dot(n, cam.light)) if fill else None,
                 stroke=edge_color if front_edges else None, sw=edge_sw, opacity=opacity)
    return vis

def draw_mesh(svg, cam, tris, cx, cy, s, colors, sw=0.25, stroke=None, cull=True, back=None):
    """tris: list of (p0,p1,...,colorname, normal) polygons. Painter's algorithm.
    cull=False draws both sides (for open or one-sided surfaces); back = colour used for the far side."""
    items = []
    for t in tris:
        *pts, col, n = t
        if dot(n, cam.d) <= 0:
            if cull: continue
            n = mul(n, -1)
            if back: col = back
        items.append((cam.depth(mean(pts)), (pts, col, n)))
    items.sort(key=lambda x: x[0])
    for _, (P3, col, n) in items:
        lam = round(dot(n, cam.light) * 25) / 25
        k = svg.cls_fill(shade(col, lam))
        pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in (cam.proj(p, cx, cy, s) for p in P3))
        svg.add(f'<polygon class="{k}" points="{pts}" stroke-width="{sw}" stroke-linejoin="round"/>')


def param_mesh(f, u0, u1, nu, v0, v1, nv, color_fn):
    """Quads of a parametric surface f(u,v)->(x,y,z). color_fn(i,j,u,v) -> palette name."""
    quads = []
    for i in range(nu):
        for j in range(nv):
            ua, ub = u0 + (u1 - u0) * i / nu, u0 + (u1 - u0) * (i + 1) / nu
            va, vb = v0 + (v1 - v0) * j / nv, v0 + (v1 - v0) * (j + 1) / nv
            P = [f(ua, va), f(ub, va), f(ub, vb), f(ua, vb)]
            n = cross(sub(P[2], P[0]), sub(P[3], P[1]))
            if norm(n) < 1e-12: continue
            quads.append((*P, color_fn(i, j, (ua + ub) / 2, (va + vb) / 2), unit(n)))
    return quads

class Scene:
    """Depth-sorted mix of shaded polygons, flat polygons and line segments (painter's algorithm)."""
    def __init__(self, cam):
        self.cam, self.items = cam, []
    def poly(self, pts, col, n=None, two_sided=True, back=None, bias=0.0, stroke=None, sw=0.3):
        if n is None: n = unit(cross(sub(pts[1], pts[0]), sub(pts[2], pts[0])))
        if dot(n, self.cam.d) <= 0:
            if not two_sided: return
            n = mul(n, -1); col = back or col
        self.items.append((self.cam.depth(mean(pts)) + bias, "poly", (pts, col, n, stroke, sw)))
    def flat(self, pts, fill, bias=0.02, stroke=None, sw=1.0):
        self.items.append((self.cam.depth(mean(pts)) + bias, "flat", (pts, fill, stroke, sw)))
    def seg(self, p, q, stroke="ink", sw=1.5, bias=0.02, dash=None):
        self.items.append((self.cam.depth(mean([p, q])) + bias, "seg", (p, q, stroke, sw, dash)))
    def render(self, svg, cx, cy, s, quant=25):
        P = lambda p: self.cam.proj(p, cx, cy, s)
        for _, kind, d in sorted(self.items, key=lambda x: x[0]):
            if kind == "poly":
                pts, col, n, stroke, sw = d
                lam = round(dot(n, self.cam.light) * quant) / quant
                k = svg.cls_fill(shade(col, lam))
                xy = " ".join(f"{x:.1f},{y:.1f}" for x, y in map(P, pts))
                extra = f' style="stroke:var(--{stroke})"' if stroke else ""
                svg.add(f'<polygon class="{k}" points="{xy}" stroke-width="{sw}" stroke-linejoin="round"{extra}/>')
            elif kind == "flat":
                pts, fill, stroke, sw = d
                svg.poly(list(map(P, pts)), fill=fill, stroke=stroke, sw=sw)
            else:
                p, q, stroke, sw, dash = d
                svg.line(*P(p), *P(q), stroke=stroke, sw=sw, dash=dash)
