"""Stdlib-only 3D geometry helpers: vectors, matrices, Platonic solids, convex faces, group closure."""
import math, itertools

PHI = (1 + 5 ** 0.5) / 2
EPS = 1e-9

def add(a, b): return tuple(x + y for x, y in zip(a, b))
def sub(a, b): return tuple(x - y for x, y in zip(a, b))
def mul(a, s): return tuple(x * s for x in a)
def dot(a, b): return sum(x * y for x, y in zip(a, b))
def cross(a, b): return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])
def norm(a): return math.sqrt(dot(a, a))
def unit(a): n = norm(a); return tuple(x / n for x in a)
def mean(pts): return tuple(sum(c) / len(pts) for c in zip(*pts))

def matmul(A, B): return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(3)) for j in range(3)) for i in range(3))
def apply(M, v): return tuple(sum(M[i][k]*v[k] for k in range(3)) for i in range(3))
I3 = ((1, 0, 0), (0, 1, 0), (0, 0, 1))

def rot_axis(axis, angle):
    x, y, z = unit(axis); c, s = math.cos(angle), math.sin(angle); C = 1 - c
    return ((c + x*x*C, x*y*C - z*s, x*z*C + y*s),
            (y*x*C + z*s, c + y*y*C, y*z*C - x*s),
            (z*x*C - y*s, z*y*C + x*s, c + z*z*C))

def key(M, nd=6): return tuple(round(v, nd) + 0.0 for row in M for v in row)

def closure(gens):
    G = {key(I3): I3}; frontier = [I3]
    while frontier:
        new = []
        for A in frontier:
            for g in gens:
                B = matmul(g, A); k = key(B)
                if k not in G: G[k] = B; new.append(B)
        frontier = new
    return list(G.values())

def solids():
    s = {}
    s["tetrahedron"] = [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]
    s["cube"] = list(itertools.product((-1, 1), repeat=3))
    s["octahedron"] = [p for i in range(3) for sgn in (-1, 1) for p in [tuple(sgn if j == i else 0 for j in range(3))]]
    ico = []
    for a in (-1, 1):
        for b in (-PHI, PHI):
            ico += [(0, a, b), (a, b, 0), (b, 0, a)]
    s["icosahedron"] = ico
    dod = list(itertools.product((-1, 1), repeat=3))
    for a in (-1/PHI, 1/PHI):
        for b in (-PHI, PHI):
            dod += [(0, a, b), (a, b, 0), (b, 0, a)]
    s["dodecahedron"] = dod
    return s

def faces(pts):
    """Faces of a convex polytope: index lists ordered counter-clockwise seen from outside."""
    c = mean(pts); found = {}
    for i, j, k in itertools.combinations(range(len(pts)), 3):
        n = cross(sub(pts[j], pts[i]), sub(pts[k], pts[i]))
        if norm(n) < EPS: continue
        n = unit(n); d = dot(n, pts[i])
        side = [dot(n, p) - d for p in pts]
        if all(x <= EPS for x in side) or all(x >= -EPS for x in side):
            if dot(n, sub(c, pts[i])) > 0: n = mul(n, -1)
            on = frozenset(m for m, x in enumerate(side) if abs(x) < 1e-7)
            found[on] = n
    out = []
    for on, n in found.items():
        idx = list(on); fc = mean([pts[m] for m in idx])
        u = unit(sub(pts[idx[0]], fc)); v = cross(n, u)
        idx.sort(key=lambda m: math.atan2(dot(sub(pts[m], fc), v), dot(sub(pts[m], fc), u)))
        out.append(idx)
    return out

def edges(fs):
    E = set()
    for f in fs:
        for a, b in zip(f, f[1:] + f[:1]): E.add(frozenset((a, b)))
    return [tuple(e) for e in E]
