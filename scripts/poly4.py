"""Four-dimensional polytopes and Coxeter-plane projections (stdlib only)."""
import math, itertools, cmath
from quat import binary_icosahedral, PHI

def d4(a, b): return math.sqrt(sum((x - y) ** 2 for x, y in zip(a, b)))
def dot4(a, b): return sum(x * y for x, y in zip(a, b))

def tesseract(): return [tuple(float(s) for s in v) for v in itertools.product((-1, 1), repeat=4)]
def cell16():
    out = []
    for i in range(4):
        for s in (-1, 1):
            v = [0.0] * 4; v[i] = float(s); out.append(tuple(v))
    return out
def cell24():  # the 24 Hurwitz units
    out = cell16()
    out += [tuple(s / 2 for s in v) for v in itertools.product((-1, 1), repeat=4)]
    return out
def cell5():   # regular simplex in the hyperplane x1+..+x5 = 1 of R^5, written in 4 orthonormal coordinates
    E = [[1.0 if i == j else 0.0 for j in range(5)] for i in range(5)]
    c = [0.2] * 5
    # orthonormal basis of the hyperplane sum=0 by Gram–Schmidt
    basis = []
    for v in ([1, -1, 0, 0, 0], [1, 1, -2, 0, 0], [1, 1, 1, -3, 0], [1, 1, 1, 1, -4]):
        n = math.sqrt(sum(x * x for x in v)); basis.append([x / n for x in v])
    return [tuple(sum((e[k] - c[k]) * b[k] for k in range(5)) * math.sqrt(2) for b in basis) for e in E]
def cell600(): return binary_icosahedral()

def edges(V):
    dmin = min(d4(a, b) for a, b in itertools.combinations(V, 2))
    return [(i, j) for i, j in itertools.combinations(range(len(V)), 2) if abs(d4(V[i], V[j]) - dmin) < 1e-6]

def cliques(V, E, k):
    adj = {i: set() for i in range(len(V))}
    for i, j in E: adj[i].add(j); adj[j].add(i)
    out = []
    def grow(cl, cand):
        if len(cl) == k: out.append(tuple(cl)); return
        for v in sorted(cand):
            if v > cl[-1]: grow(cl + [v], cand & adj[v])
    for v in range(len(V)): grow([v], adj[v])
    return out

def facets_by_normals(V, normals):
    """For a centrally placed polytope, each facet normal n picks the vertices with maximal n·v."""
    F = []
    for n in normals:
        m = max(dot4(n, v) for v in V)
        F.append([i for i, v in enumerate(V) if abs(dot4(n, v) - m) < 1e-6])
    return F

def reflect(r, v):
    rr = dot4(r, r); k = 2 * dot4(r, v) / rr
    return tuple(x - k * y for x, y in zip(v, r))

def coxeter_plane(simple_roots, h, seed=(0.31, -0.57, 0.83, 0.12, 0.44, -0.29, 0.71, -0.38)):
    """Orthonormal basis (e1, e2) of the plane on which the Coxeter element acts as rotation by 2π/h.
    Uses the Fourier projector P = (1/h) Σ_j ω^{-j} C^j applied to a generic vector."""
    n = len(simple_roots[0])
    def C(v):
        for r in reversed(simple_roots): v = reflect(r, v)
        return v
    x = tuple(seed[:n]); w = cmath.exp(2j * math.pi / h)
    acc = [0j] * n; v = x
    for j in range(h):
        acc = [a + w ** (-j) * c for a, c in zip(acc, v)]; v = C(v)
    re = [a.real for a in acc]; im = [a.imag for a in acc]
    nr = math.sqrt(sum(t * t for t in re)); e1 = [t / nr for t in re]
    im = [b - dot4(im, e1) * a for a, b in zip(e1, im)] if n == 4 else [b - sum(p * q for p, q in zip(im, e1)) * a for a, b in zip(e1, im)]
    ni = math.sqrt(sum(t * t for t in im)); e2 = [t / ni for t in im]
    return e1, e2, C
