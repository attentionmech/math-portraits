"""All figures for Chapter 1 (The Platonic Solids)."""
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from geom import *
from svgkit import SVG, shade, arc_path, fmt
from render3d import Camera, draw_solid, draw_mesh

OUT = os.path.join(os.path.dirname(__file__), "..", "figures")
S = solids()
COL = {"tetrahedron": "coral", "cube": "gold", "octahedron": "teal", "dodecahedron": "plum", "icosahedron": "indigo"}
ORDER = ["tetrahedron", "cube", "octahedron", "dodecahedron", "icosahedron"]
def R(name): return max(norm(p) for p in S[name])

# ---------- 1.1 The five solids ----------
TILT = matmul(rot_axis((0.3, 1, 0.15), 0.42), rot_axis((0, 0, 1), 0.33))
def _align(v, target=(0, 0, 1)):
    v = unit(v); ax = cross(v, target)
    return rot_axis(ax, math.acos(dot(v, target))) if norm(ax) > 1e-9 else I3
VIEW_TILT = {"tetrahedron": matmul(rot_axis((0, 0, 1), 1.4), _align((1, 1, 1))),
             "cube": rot_axis((0, 0, 1), 0.12), "octahedron": rot_axis((0, 0, 1), 0.3)}
def fig_five():
    svg = SVG(960, 270, "The five Platonic solids")
    cam = Camera(azim=-62, elev=24)
    for i, name in enumerate(ORDER):
        P = [apply(VIEW_TILT.get(name, TILT), p) for p in S[name]]; F = faces(P); E = edges(F)
        cx = 96 + i * 192; s = 64 / R(name)
        draw_solid(svg, cam, P, F, cx, 112, s, COL[name])
        p, q = len(F[0]), 2 * len(E) // len(P)
        svg.text(cx, 212, name, size=18, italic=True)
        svg.text(cx, 236, f"{len(F)} {['', '', '', 'triangles', 'squares', 'pentagons'][p]} · {q} at each corner",
                 size=11, fill="muted", cls="lab")
    svg.save(os.path.join(OUT, "ch01-five-solids.svg"))

# ---------- 1.2 Vertex fans ----------
def fig_fans():
    cases = [(3, 3), (3, 4), (3, 5), (3, 6), (4, 3), (4, 4), (5, 3), (6, 3)]
    svg = SVG(880, 520, "Regular polygons around a corner")
    for k, (p, q) in enumerate(cases):
        col, row = k % 4, k // 4
        cx, cy = 110 + col * 220, 125 + row * 255
        ang = 180 * (p - 2) / p; total = q * ang
        side = 62 if p == 3 else (52 if p == 4 else 42 if p == 5 else 36)
        start = 90 + total / 2
        for j in range(q):
            a0 = math.radians(start - j * ang)
            # polygon with one vertex at centre, edges along a0 and a0 - ang
            pts = [(0.0, 0.0)]
            x, y, h = 0.0, 0.0, a0
            for _ in range(p - 1):
                x += side * math.cos(h); y += side * math.sin(h); pts.append((x, y))
                h -= math.radians(180 - ang)
            # orientation: polygon turns clockwise from first edge
            colr = ["teal", "indigo", "gold", "plum", "sage", "coral"][j % 6] if total < 360 - 1e-9 else "muted"
            svg.poly([(cx + u, cy - v) for u, v in pts], fill=shade(colr, 0.55), stroke="ink", sw=1, opacity=.9)
        if total < 360 - 1e-9:
            gap = 360 - total
            r = 30
            a_end = start + gap
            x0, y0 = cx + r * math.cos(math.radians(start)), cy - r * math.sin(math.radians(start))
            d = f"M{fmt(cx)},{fmt(cy)} L{fmt(x0)},{fmt(y0)} " + arc_path(cx, cy, r, start, a_end)[arc_path(cx, cy, r, start, a_end).index('A'):] + " Z"
            svg.path(d, fill="coral", stroke="coral", sw=1, opacity=.25)
            svg.text(cx, cy + 108, f"{q} × {ang:.0f}° = {total:.0f}°", size=17)
            svg.text(cx, cy + 128, f"gap {gap:.0f}° → folds into a corner", size=13, fill="coral", cls="lab")
        else:
            svg.text(cx, cy + 108, f"{q} × {ang:.0f}° = 360°", size=17)
            svg.text(cx, cy + 128, "no gap → lies flat", size=13, fill="muted", cls="lab")
    svg.save(os.path.join(OUT, "ch01-vertex-fans.svg"))

# ---------- 1.3 Duality ----------
def fig_dual():
    svg = SVG(760, 330, "Duality: cube and octahedron, icosahedron and dodecahedron")
    cam = Camera(azim=-58, elev=20)
    pairs = [("cube", "octahedron"), ("icosahedron", "dodecahedron")]
    for i, (outer, inner) in enumerate(pairs):
        P = S[outer]; F = faces(P); cx = 190 + i * 380; s = 120 / R(outer)
        centres = [mean([P[j] for j in f]) for f in F]
        draw_solid(svg, cam, P, F, cx, 150, s, COL[outer], fill=False, front_edges=False, back_edges=True)
        draw_solid(svg, cam, centres, faces(centres), cx, 150, s, COL[inner], back_edges=False)
        draw_solid(svg, cam, P, F, cx, 150, s, COL[outer], fill=False, back_edges=False, edge_sw=1.2)
        for m in centres:
            if dot(unit(m), cam.d) > 0: svg.circle(*cam.proj(m, cx, 150, s), 2.6, fill="ink")
        svg.text(cx, 300, f"{outer} (outline) → {inner} (solid)", size=16, italic=True)
    svg.save(os.path.join(OUT, "ch01-duality.svg"))

# ---------- 1.4 Icosahedron and its axes ----------
def fig_axes():
    svg = SVG(760, 420, "The rotation axes of the icosahedron")
    cam = Camera(azim=-70, elev=18)
    P = S["icosahedron"]; F = faces(P); E = edges(F); s = 150 / R("icosahedron"); cx, cy = 230, 205
    draw_solid(svg, cam, P, F, cx, cy, s, "indigo", back_edges=False)
    def front(p): return dot(unit(p), cam.d) > 0.08
    def marker_poly(x, y, n, r, rot, col):
        pts = [(x + r * math.cos(rot + 2 * math.pi * k / n), y - r * math.sin(rot + 2 * math.pi * k / n)) for k in range(n)]
        svg.poly(pts, fill=col, stroke="paper", sw=1.2)
    for v in P:
        if front(v): marker_poly(*cam.proj(v, cx, cy, s), 5, 8, math.pi / 2, "gold")
    for f in F:
        m = mean([P[i] for i in f])
        if front(m): marker_poly(*cam.proj(m, cx, cy, s), 3, 7, math.pi / 2, "coral")
    for a, b in E:
        m = mean([P[a], P[b]])
        if front(m):
            x, y = cam.proj(m, cx, cy, s)
            svg.add(f'<ellipse cx="{fmt(x)}" cy="{fmt(y)}" rx="6.5" ry="3.6" style="fill:var(--teal,#2a7f87);stroke:var(--paper,#fbf8f1)" stroke-width="1.2"/>')
    # one axis of each kind drawn through the solid
    def pick(cands, direction):
        return max(cands, key=lambda q: dot(unit(q), direction))
    up, rt = cam.up, cam.right
    chosen = [(pick(P, add(up, mul(rt, -0.25))), "gold"),
              (pick([mean([P[i] for i in f]) for f in F], add(rt, mul(up, 0.5))), "coral"),
              (pick([mean([P[a], P[b]]) for a, b in E], add(rt, mul(up, -0.6))), "teal")]
    for pt, col in chosen:
        u = unit(pt); L = 1.32 * R("icosahedron")
        svg.line(*cam.proj(mul(u, -L), cx, cy, s), *cam.proj(mul(u, L), cx, cy, s), stroke=col, sw=1.4, dash="5 4")
    rows = [("gold", 5, "5-fold axes, through corners", "12 corners → 6 axes, turns of 72°"),
            ("coral", 3, "3-fold axes, through faces", "20 faces → 10 axes, turns of 120°"),
            ("teal", 2, "2-fold axes, through edges", "30 edges → 15 axes, turns of 180°")]
    for k, (col, n, t1, t2) in enumerate(rows):
        y = 120 + k * 80
        if n == 2:
            svg.add(f'<ellipse cx="482" cy="{y - 5}" rx="9" ry="5" style="fill:var(--teal,#2a7f87)"/>')
        else:
            marker_poly(482, y - 5, n, 10, math.pi / 2, col)
        svg.text(502, y, t1, size=16, anchor="start")
        svg.text(502, y + 20, t2, size=12, fill="muted", anchor="start", cls="lab")
    svg.text(470, 345, "do nothing + 6·4 + 10·2 + 15·1", size=15, anchor="start", italic=True)
    svg.text(470, 368, "= 1 + 24 + 20 + 15 = 60 rotations", size=15, anchor="start", italic=True)
    svg.save(os.path.join(OUT, "ch01-icosahedron-axes.svg"))

# ---------- 1.5 The five frames ----------
def fig_frames():
    P = S["icosahedron"]; F = faces(P); E = edges(F)
    axes = []
    for a, b in E:
        m = unit(mean([P[a], P[b]]))
        if not any(abs(abs(dot(m, x)) - 1) < 1e-9 for x in axes): axes.append(m)
    frames = []
    for i, a in enumerate(axes):
        fr = sorted([i] + [j for j, b in enumerate(axes) if abs(dot(a, b)) < 1e-9])
        if fr not in frames: frames.append(fr)
    assert len(frames) == 5
    cols = ["coral", "gold", "teal", "indigo", "plum"]
    svg = SVG(900, 250, "The fifteen 2-fold axes fall into five perpendicular frames")
    cam = Camera(azim=-70, elev=18); s = 62 / R("icosahedron")
    for k, fr in enumerate(frames):
        cx = 90 + 180 * k
        draw_solid(svg, cam, P, F, cx, 110, s, "indigo", fill=False, back_edges=False, edge_sw=.6, edge_color="faint")
        for i in fr:
            u = axes[i]; L = 1.25 * R("icosahedron")
            a2, b2 = cam.proj(mul(u, -L), cx, 110, s), cam.proj(mul(u, L), cx, 110, s)
            svg.line(*a2, *b2, stroke=cols[k], sw=2.4)
        svg.circle(cx, 110, 3, fill="ink")
        svg.text(cx, 215, f"frame {k + 1}", size=16, italic=True)
    svg.save(os.path.join(OUT, "ch01-five-frames.svg"))

# ---------- 1.6 Order matters (cube) ----------
def fig_order():
    cube = S["cube"]; F = faces(cube)
    def face_col(f):
        n = unit(mean([cube[i] for i in f]))
        if n[2] > .9: return "coral"
        if n[1] < -.9: return "teal"
        if n[0] > .9: return "gold"
        return "faint"
    A = rot_axis((0, 0, 1), math.pi / 2); B = rot_axis((1, 0, 0), math.pi / 2)
    cam = Camera(azim=-62, elev=24)
    svg = SVG(860, 400, "Doing A then B differs from doing B then A")
    def draw(M, cx, cy):
        P = [apply(M, p) for p in cube]
        vis = []
        for f in F:
            n = unit(mean([P[i] for i in f]))
            if dot(n, cam.d) > 1e-9: vis.append((f, n))
        for f, n in sorted(vis, key=lambda fn: cam.depth(mean([P[i] for i in fn[0]]))):
            svg.poly([cam.proj(P[i], cx, cy, 44) for i in f], fill=shade(face_col(f), dot(n, cam.light)), stroke="ink", sw=1.1)
    rows = [("A then B", [I3, A, matmul(B, A)], ["start", "after A", "after B"]),
            ("B then A", [I3, B, matmul(A, B)], ["start", "after B", "after A"])]
    for r, (label, Ms, caps) in enumerate(rows):
        cy = 105 + r * 180
        svg.text(20, cy + 5, label, size=17, italic=True, anchor="start")
        for k, M in enumerate(Ms):
            cx = 250 + k * 230
            draw(M, cx, cy)
            svg.text(cx, cy + 82, caps[k], size=13, fill="muted", cls="lab")
            if k < 2:
                svg.line(cx + 75, cy, cx + 150, cy, stroke="muted", sw=1.3, extra='marker-end="url(#arrow)"')
    svg.text(430, 392, "A = quarter turn about the vertical axis · B = quarter turn about the left–right axis", size=12, fill="muted", cls="lab")
    svg.save(os.path.join(OUT, "ch01-order-matters.svg"))

# ---------- 1.7 The (2,3,5) tiling of the sphere ----------
def fig_tiling():
    P = S["icosahedron"]; F = faces(P); E = edges(F)
    tris = []
    def sph(p): return unit(p)
    def subdiv(a, b, c_, col, depth=2):
        if depth == 0:
            pa, pb, pc = sph(a), sph(b), sph(c_)
            n = unit(mean([pa, pb, pc])); tris.append((pa, pb, pc, col, n)); return
        ab, bc, ca = mean([a, b]), mean([b, c_]), mean([c_, a])
        ab, bc, ca = sph(ab), sph(bc), sph(ca)
        for t in [(a, ab, ca), (ab, b, bc), (ca, bc, c_), (ab, bc, ca)]:
            subdiv(*t, col, depth - 1)
    count = 0
    for f in F:
        fc = sph(mean([P[i] for i in f]))
        for k in range(3):
            v0, v1 = P[f[k]], P[f[(k + 1) % 3]]
            m = sph(mean([v0, v1]))
            subdiv(sph(v0), m, fc, "teal"); subdiv(m, sph(v1), fc, "gold"); count += 2
    assert count == 120
    svg = SVG(760, 400, "The sphere tiled by 120 triangles with angles 90°, 60°, 36°")
    cam = Camera(azim=-70, elev=18)
    draw_mesh(svg, cam, tris, 210, 200, 175, None, sw=0.35)
    # mark one triangle's corners
    f = max(F, key=lambda f: dot(unit(mean([P[i] for i in f])), cam.d)); v0 = P[f[0]]; v1 = P[f[1]]
    fc, m = sph(mean([P[i] for i in f])), sph(mean([v0, v1]))
    pts = {"5": sph(v0), "2": m, "3": fc}
    tri = [cam.proj(pts[k], 210, 200, 175) for k in "523"]
    svg.poly(tri, stroke="ink", sw=1.8, fill=None)
    for lab, p in pts.items():
        if dot(p, cam.d) > 0:
            x, y = cam.proj(p, 210, 200, 175); svg.circle(x, y, 9, fill="paper", stroke="ink", sw=1.2)
            svg.text(x, y + 4, lab, size=11, weight=600)
    txt = [("Each triangle has corners at three kinds of pole:", 17, "ink"),
           ("a 5-fold pole (10 triangles meet: 36° each)", 14, "ink"),
           ("a 3-fold pole (6 meet: 60° each)", 14, "ink"),
           ("a 2-fold pole (4 meet: 90° each)", 14, "ink"),
           ("", 10, "ink"),
           ("Angle sum 36° + 60° + 90° = 186°.", 14, "ink"),
           ("The extra 6°, times 120 triangles, is 720°:", 14, "muted"),
           ("the same total as the corner gaps of Figure 1.1.", 14, "muted")]
    y = 95
    for s_, size, col in txt:
        svg.text(430, y, s_, size=size, fill=col, anchor="start", italic=(size == 17)); y += size + 12
    svg.save(os.path.join(OUT, "ch01-235-tiling.svg"))
    hero = SVG(360, 360, "A sphere tiled by the icosahedral group")
    draw_mesh(hero, Camera(azim=-70, elev=18), tris, 180, 180, 172, None, sw=0.35)
    hero.save(os.path.join(OUT, "cover-sphere.svg"))

for f in [fig_five, fig_fans, fig_dual, fig_axes, fig_frames, fig_order, fig_tiling]:
    f(); print("ok", f.__name__)
