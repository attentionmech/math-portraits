"""Verify every number and claim in Chapter 6 (The tesseract and its siblings)."""
import os, sys, math, itertools
from collections import Counter
sys.path.insert(0, os.path.dirname(__file__))
from poly4 import *
from quat import qmul, qkey, PHI
out = []

# Dimension ladder: counts of k-dimensional pieces of the n-cube = coefficients of (x + 2)^n
def cube_counts(n): return [math.comb(n, k) * 2 ** (n - k) for k in range(n + 1)]
assert cube_counts(4) == [16, 32, 24, 8, 1]
out.append("n-cube pieces = coefficients of (2+x)^n; tesseract: 16 vertices, 32 edges, 24 squares, 8 cubes")

def hull4(V, normals=None):
    """Faces of all dimensions of a 4-polytope with few vertices, by brute force over facet hyperplanes."""
    if normals is None:
        normals = {}; c = [sum(x) / len(V) for x in zip(*V)]
        for quad in itertools.combinations(range(len(V)), 4):
            P = [V[i] for i in quad]; M = [[P[k][j] - P[0][j] for j in range(4)] for k in (1, 2, 3)]
            # normal = generalised cross product (cofactors)
            n = []
            for col in range(4):
                sub = [[r[j] for j in range(4) if j != col] for r in M]
                det = (sub[0][0]*(sub[1][1]*sub[2][2]-sub[1][2]*sub[2][1]) - sub[0][1]*(sub[1][0]*sub[2][2]-sub[1][2]*sub[2][0])
                       + sub[0][2]*(sub[1][0]*sub[2][1]-sub[1][1]*sub[2][0]))
                n.append((-1) ** col * det)
            L = math.sqrt(sum(t * t for t in n))
            if L < 1e-9: continue
            n = [t / L for t in n]; d = dot4(n, P[0])
            s = [dot4(n, v) - d for v in V]
            if all(t <= 1e-7 for t in s) or all(t >= -1e-7 for t in s):
                if all(t >= -1e-7 for t in s): n = [-t for t in n]
                normals[tuple(round(t, 5) for t in n)] = n
    F3 = [frozenset(f) for f in facets_by_normals(V, list(normals.values()))]
    F3 = list(set(F3))
    return F3

def counts(V, F3):
    E = edges(V)
    # 2-faces: intersections of pairs of facets that span a polygon (>=3 vertices, not contained in an edge)
    F2 = set()
    for a, b in itertools.combinations(F3, 2):
        s = a & b
        if len(s) >= 3:
            # must be a genuine 2-face: not all collinear, and maximal
            F2.add(s)
    F2 = {s for s in F2 if not any(s < t for t in F2)}
    return len(V), len(E), len(F2), len(F3)

polys = {}
polys["5-cell"] = (cell5(), None)
polys["tesseract"] = (tesseract(), None)
polys["16-cell"] = (cell16(), None)
polys["24-cell"] = (cell24(), None)
table = {}
for name, (V, nm) in polys.items():
    F3 = hull4(V); table[name] = counts(V, F3)
# 600-cell: tetrahedral cells = 4-cliques of the edge graph; triangles = 3-cliques
V600 = cell600(); E600 = edges(V600)
T3 = cliques(V600, E600, 3); T4 = cliques(V600, E600, 4)
table["600-cell"] = (len(V600), len(E600), len(T3), len(T4))
# 120-cell: dual of the 600-cell (vertices = centres of the 600 tetrahedra)
cent = [tuple(sum(V600[i][k] for i in t) / 4 for k in range(4)) for t in T4]
E120 = edges(cent)
# pentagonal faces <-> edges of the 600-cell, dodecahedral cells <-> vertices of the 600-cell
F120 = len(E600); C120 = len(V600)
table["120-cell"] = (len(cent), len(E120), F120, C120)
expect = {"5-cell": (5, 10, 10, 5), "tesseract": (16, 32, 24, 8), "16-cell": (8, 24, 32, 16), "24-cell": (24, 96, 96, 24),
          "120-cell": (600, 1200, 720, 120), "600-cell": (120, 720, 1200, 600)}
for name, c in table.items():
    out.append(f"{name:10s} V,E,F,C = {c}   V-E+F-C = {c[0]-c[1]+c[2]-c[3]}")
    assert c == expect[name] and c[0] - c[1] + c[2] - c[3] == 0, name
# cell types: 24-cell cells are octahedra (6 vertices), 600-cell cells tetrahedra, 120-cell cells have 20 vertices
F24 = hull4(cell24()); assert Counter(len(f) for f in F24) == Counter({6: 24})
Ft = hull4(tesseract()); assert Counter(len(f) for f in Ft) == Counter({8: 8})
F16 = hull4(cell16()); assert Counter(len(f) for f in F16) == Counter({4: 16})
# each vertex of the 120-cell has 4 neighbours (cells: dodecahedra); each 600-cell vertex in 20 tetrahedra
deg120 = Counter(i for e in E120 for i in e); assert set(deg120.values()) == {4}
assert set(Counter(i for t in T4 for i in t).values()) == {20}
out.append("cells: 5-cell tetrahedra, tesseract cubes, 16-cell tetrahedra, 24-cell octahedra, 120-cell dodecahedra, 600-cell tetrahedra")

# Dihedral angles of the Platonic solids and the 'around an edge' rule
dih = {"tetrahedron": math.degrees(math.acos(1 / 3)), "cube": 90.0, "octahedron": math.degrees(math.acos(-1 / 3)),
       "dodecahedron": math.degrees(math.acos(-1 / 5 ** .5)), "icosahedron": math.degrees(math.acos(-5 ** .5 / 3))}
out.append("dihedral angles: " + ", ".join(f"{k} {v:.2f}°" for k, v in dih.items()))
ok = [(k, r) for k, v in dih.items() for r in range(3, 8) if r * v < 360 - 1e-9]
assert ok == [("tetrahedron", 3), ("tetrahedron", 4), ("tetrahedron", 5), ("cube", 3), ("octahedron", 3), ("dodecahedron", 3)]
out.append(f"cells around an edge with angle sum < 360°: {ok}")
# check the dihedral angles by computation on actual solids (angle between adjacent face normals)
from geom import solids, faces, unit, cross, sub, dot, mean
for nm, P in solids().items():
    F = faces(P); c0 = mean(P)
    ns = []
    for f in F:
        n = unit(cross(sub(P[f[1]], P[f[0]]), sub(P[f[2]], P[f[0]])))
        if dot(n, sub(mean([P[i] for i in f]), c0)) < 0: n = tuple(-x for x in n)
        ns.append((set(f), n))
    a = next(180 - math.degrees(math.acos(dot(n1, n2))) for (f1, n1), (f2, n2) in itertools.combinations(ns, 2) if len(f1 & f2) == 2)
    assert abs(a - dih[nm]) < 1e-6

# Tesseract slices perpendicular to the long diagonal (1,1,1,1)
sums = Counter(int(round(sum(v))) for v in tesseract())
assert sums == Counter({-4: 1, -2: 4, 0: 6, 2: 4, 4: 1})
out.append("tesseract corners by x1+x2+x3+x4: -4:1, -2:4, 0:6, 2:4, 4:1 (slice at 0 is an octahedron)")
# 24-cell vertices are the 24 Hurwitz units (a group); 600-cell vertices the 120 icosians
H = cell24(); Hk = {qkey(h) for h in H}; assert all(qkey(qmul(a, b)) in Hk for a in H for b in H)
assert len(edges(H)) == 96 and abs(d4(*[H[i] for i in edges(H)[0]]) - 1) < 1e-9
assert abs(d4(*[V600[i] for i in E600[0]]) - 1 / PHI) < 1e-9
out.append("24-cell = 24 Hurwitz units (edge length 1); 600-cell = 120 icosians (edge length 1/φ)")

# Coxeter-plane projections
def rings(V, e1, e2, nd=4):
    r = Counter(round(math.hypot(dot4(v, e1), dot4(v, e2)), nd) for v in V); return sorted(r.items())
# B4 for the tesseract (h = 8)
B4 = [(1, -1, 0, 0), (0, 1, -1, 0), (0, 0, 1, -1), (0, 0, 0, 1)]
e1, e2, C = coxeter_plane(B4, 8); R = rings(tesseract(), e1, e2)
out.append(f"tesseract in the B4 Coxeter plane: rings {R}"); assert [n for _, n in R] == [8, 8]
# F4 for the 24-cell (h = 12)
F4 = [(0, 1, -1, 0), (0, 0, 1, -1), (0, 0, 0, 1), (.5, -.5, -.5, -.5)]
e1, e2, C = coxeter_plane(F4, 12); R = rings(H, e1, e2)
out.append(f"24-cell in the F4 Coxeter plane: rings {R}"); assert [n for _, n in R] == [12, 12]
# H4 for the 600-cell (h = 30): simple roots found among the vertices
def find_h4():
    c5 = math.cos(math.pi / 5)
    for r1 in V600:
        for r2 in V600:
            if abs(dot4(r1, r2) + c5) > 1e-9: continue
            for r3 in V600:
                if abs(dot4(r2, r3) + .5) > 1e-9 or abs(dot4(r1, r3)) > 1e-9: continue
                for r4 in V600:
                    if abs(dot4(r3, r4) + .5) < 1e-9 and abs(dot4(r1, r4)) < 1e-9 and abs(dot4(r2, r4)) < 1e-9:
                        return [r1, r2, r3, r4]
H4 = find_h4()
e1, e2, C = coxeter_plane(H4, 30); R = rings(V600, e1, e2)
out.append(f"600-cell in the H4 Coxeter plane: {len(R)} rings of sizes {[n for _, n in R]}"); assert [n for _, n in R] == [30, 30, 30, 30]
# the Coxeter element has order 30
v = (0.3, 0.1, -0.7, 0.2); w = v
for _ in range(30): w = C(w)
assert max(abs(a - b) for a, b in zip(v, w)) < 1e-9
w = v
for k in range(1, 30):
    w = C(w); assert max(abs(a - b) for a, b in zip(v, w)) > 1e-6
out.append("the H4 Coxeter element has order exactly 30")
print("\n".join(out))
