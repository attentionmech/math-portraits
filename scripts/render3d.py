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

def draw_mesh(svg, cam, tris, cx, cy, s, colors, sw=0.25, stroke=None):
    """tris: list of (p0,p1,p2, colorname, normal). Painter's algorithm, front-facing only."""
    items = []
    for t in tris:
        a, b, c_, col, n = t
        if dot(n, cam.d) <= 0: continue
        items.append((cam.depth(mean([a, b, c_])), t))
    items.sort(key=lambda x: x[0])
    for _, (a, b, c_, col, n) in items:
        lam = round(dot(n, cam.light) * 25) / 25
        k = svg.cls_fill(shade(col, lam))
        pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in (cam.proj(p, cx, cy, s) for p in (a, b, c_)))
        svg.add(f'<polygon class="{k}" points="{pts}" stroke-width="{sw}" stroke-linejoin="round"/>')
