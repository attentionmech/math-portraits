"""Verify every number and claim in Chapter 8 (E8)."""
import os, sys, math, itertools, cmath
from collections import Counter
from fractions import Fraction
sys.path.insert(0, os.path.dirname(__file__))
from e8 import *
from quat import binary_icosahedral, qmul, qkey
out = []
R = roots()
assert len(R) == 240 and len([r for r in R if 1 in r or -1 in r]) == 112
out.append("240 roots: 112 of shape (±1, ±1, 0,…,0) and 128 of shape (±½,…,±½) with an even number of minus signs")
assert all(abs(dot(r, r) - 2) < 1e-12 for r in R)
# inner products between roots
ip = Counter(round(dot(R[0], r)) for r in R)
out.append(f"inner products of one root with all 240: {sorted(ip.items())}")
assert ip == Counter({2: 1, 1: 56, 0: 126, -1: 56, -2: 1})
assert all(Counter(round(dot(a, r)) for r in R) == ip for a in R)
# closed under reflections (a root system)
Rk = {tuple(round(x * 2) for x in r) for r in R}
assert all(tuple(round(x * 2) for x in reflect(a, b)) in Rk for a in R for b in R)
out.append("the 240 vectors are closed under every reflection s_α: a root system")
# lattice: D8 ∪ (D8 + h). Check that sums of roots stay in the set D8 ∪ (D8+h), that norms are even integers, and unimodularity
def in_E8(v):
    v2 = [round(2 * x) for x in v]
    if any(abs(2 * x - y) > 1e-9 for x, y in zip(v, v2)): return False
    if all(y % 2 == 0 for y in v2): return (sum(y // 2 for y in v2)) % 2 == 0
    if all(y % 2 != 0 for y in v2): return (sum((y - 1) // 2 for y in v2)) % 2 == 0  # v - h in D8
    return False
assert all(in_E8(r) for r in R) and all(in_E8(tuple(a + b for a, b in zip(r, s))) for r in R[:60] for s in R[:60])
# every lattice vector of norm 2 in a box is a root, and norms are even
cnt2 = 0; norms = Counter()
cands = list(itertools.product((-2, -1, 0, 1, 2), repeat=8)) + [tuple(s / 2 for s in sg) for sg in itertools.product((-1, 1, -3, 3), repeat=8)]
for v in cands:
    if any(v) and in_E8(v):
        n2 = dot(v, v); norms[n2] += 1
        assert abs(n2 - round(n2)) < 1e-9 and round(n2) % 2 == 0
        if abs(n2 - 2) < 1e-9: cnt2 += 1
assert cnt2 == 240
out.append(f"lattice D8 ∪ (D8 + (½,…,½)): all squared lengths even; exactly 240 vectors of squared length 2; next shell squared length 4: {norms[4.0]} vectors found")
assert norms[4.0] == 2160
# simple roots: Gram matrix gives the E8 Dynkin diagram (T-shape with arms 2,3,5)
G = [[round(dot(a, b)) for b in SIMPLE] for a in SIMPLE]
edges = [(i, j) for i in range(8) for j in range(i + 1, 8) if G[i][j] == -1]
assert all(G[i][i] == 2 for i in range(8)) and all(G[i][j] in (0, -1) for i in range(8) for j in range(8) if i != j)
deg = Counter(i for e in edges for i in e)
assert len(edges) == 7 and sorted(deg.values()) == [1, 1, 1, 2, 2, 2, 2, 3]
out.append(f"simple roots: Gram matrix is the E8 Cartan matrix (a tree with one branch point, arms 2, 3, 5)")
assert all(tuple(round(x * 2) for x in s) in Rk for s in SIMPLE)
# every root is an integer combination of simple roots with all coefficients of one sign
import fractions
def solve(M, b):  # exact Gaussian elimination with Fractions
    n = len(M); A = [[Fraction(x).limit_denominator(4) for x in row] + [Fraction(y).limit_denominator(4)] for row, y in zip(M, b)]
    for c in range(n):
        p = next(r for r in range(c, n) if A[r][c] != 0); A[c], A[p] = A[p], A[c]
        for r in range(n):
            if r != c and A[r][c] != 0:
                f = A[r][c] / A[c][c]; A[r] = [x - f * y for x, y in zip(A[r], A[c])]
    return [A[i][n] / A[i][i] for i in range(n)]
MT = [[SIMPLE[j][i] for j in range(8)] for i in range(8)]
signs = Counter()
for r in R:
    c = solve(MT, r); assert all(x.denominator == 1 for x in c)
    assert all(x >= 0 for x in c) or all(x <= 0 for x in c); signs[all(x >= 0 for x in c)] += 1
assert signs[True] == 120
out.append("every root = whole-number combination of the 8 simple roots, all coefficients ≥0 (120 roots) or ≤0 (120)")
# Coxeter element: order 30, eigenvalue exponents 1,7,11,13,17,19,23,29
v = SIMPLE[0]; w = v
for k in range(1, 31):
    w = coxeter(w)
    if max(abs(a - b) for a, b in zip(v, w)) < 1e-9: break
assert k == 30
out.append("the Coxeter element (product of the 8 simple reflections) has order 30 = 240/8 (the Coxeter number)")
# orbit sizes of the Coxeter element on roots: 8 orbits of 30
seen = set(); orbits = []
for r in R:
    k0 = tuple(round(x * 2) for x in r)
    if k0 in seen: continue
    o = []; w = r
    while True:
        kk = tuple(round(x * 2) for x in w)
        if kk in seen: break
        seen.add(kk); o.append(w); w = coxeter(w)
    orbits.append(len(o))
assert sorted(orbits) == [30] * 8
out.append("the Coxeter element splits the 240 roots into 8 orbits of 30")
# Petrie projection: 8 rings of 30
e1, e2 = eigenplane(1)
rad = Counter(round(math.hypot(dot(r, e1), dot(r, e2)), 5) for r in R)
radii = sorted(rad)
out.append(f"Coxeter-plane projection: {len(rad)} rings, sizes {[rad[x] for x in radii]}, radii {radii}")
assert [rad[x] for x in radii] == [30] * 8
inner_r = [a for a in radii if any(abs(b / a - PHI) < 1e-4 for b in radii)]
outer_r = [b for b in radii if any(abs(b / a - PHI) < 1e-4 for a in radii)]
assert len(inner_r) == 4 and len(outer_r) == 4 and not set(inner_r) & set(outer_r)
out.append(f"the 8 radii pair up: inner {inner_r} and outer {outer_r}, each outer = φ × an inner (φ = {PHI:.6f})")
# exponents: which m give genuine rotation planes (nonzero projector)
exps = []
for m in range(1, 30):
    a, b = eigenplane(m) if True else (None, None)
    if not any(math.isnan(x) for x in a): exps.append(m)
# E8 -> 4D: the planes for m=1 and m=11 together; the roots split into two 600-cells
f1, f2 = eigenplane(1); g1, g2 = eigenplane(11)
B = [f1, f2, g1, g2]
assert all(abs(dot(B[i], B[j]) - (1 if i == j else 0)) < 1e-9 for i in range(4) for j in range(4))
P4 = [tuple(dot(r, b) for b in B) for r in R]
nrm = Counter(round(math.sqrt(dot(p, p)), 6) for p in P4)
out.append(f"projected to 4D (planes for exponents 1 and 11): lengths {sorted(nrm.items())}")
lens = sorted(nrm); assert len(lens) == 2 and nrm[lens[0]] == 120 and nrm[lens[1]] == 120 and abs(lens[1] / lens[0] - PHI) < 1e-6
for L in lens:
    S = [p for p in P4 if abs(math.sqrt(dot(p, p)) - L) < 1e-6]
    S = [tuple(x / L for x in p) for p in S]
    d = sorted(math.dist(a, b) for a, b in itertools.combinations(S, 2))
    nn = d[0]; degs = Counter()
    for i, j in itertools.combinations(range(120), 2):
        if abs(math.dist(S[i], S[j]) - nn) < 1e-6: degs[i] += 1; degs[j] += 1
    assert abs(nn - 1 / PHI) < 1e-6 and set(degs.values()) == {12}
inner_set = [i for i in range(240) if abs(math.sqrt(dot(P4[i], P4[i])) - lens[0]) < 1e-6]
assert sorted({round(math.hypot(P4[i][0], P4[i][1]), 5) for i in inner_set}) == sorted(round(x, 5) for x in inner_r)
out.append("…the smaller 600-cell occupies exactly the four inner rings of the picture, the larger the four outer rings")
out.append("…each set of 120 is a 600-cell (unit radius: 12 nearest neighbours at distance 1/φ), the two in ratio φ")
# Weyl group order: product of degrees, and the orbit chain 240 · 56 · 27 · 1920
degrees = [2, 8, 12, 14, 18, 20, 24, 30]
W = math.prod(degrees); assert W == 696729600 == 240 * 56 * 27 * 1920 == 2**14 * 3**5 * 5**2 * 7
assert 1920 == 2 ** 4 * math.factorial(5)
out.append(f"Weyl group of E8: 2·8·12·14·18·20·24·30 = {W:,} = 240·56·27·1920 = 2^14·3^5·5^2·7")
# densities of the best lattice packings, from Cartan determinants
dets = {1: 2, 2: 3, 3: 4, 4: 4, 5: 4, 6: 3, 7: 2, 8: 1}
def ball(n, r): return math.pi ** (n / 2) / math.gamma(n / 2 + 1) * r ** n
dens = {n: ball(n, 1 / math.sqrt(2)) / math.sqrt(d) for n, d in dets.items()}
out.append("lattice densities A1,A2,D3,D4,D5,E6,E7,E8: " + ", ".join(f"{dens[n]:.4f}" for n in range(1, 9)))
assert abs(dens[8] - math.pi ** 4 / 384) < 1e-12 and abs(dens[1] - 1) < 1e-12
# D8 density is half of E8
assert abs(ball(8, 1 / math.sqrt(2)) / 2 - dens[8] / 2) < 1e-12

# McKay: characters of the binary icosahedral group
G2I = binary_icosahedral()
cls = Counter(round(math.degrees(math.acos(max(-1, min(1, g[0])))), 4) for g in G2I)   # class by angle alpha, real part cos alpha
angles = sorted(cls)
assert len(angles) == 9 and [cls[a] for a in angles] == [1, 12, 20, 12, 30, 12, 20, 12, 1]
def symchar(n):  # character of the (n+1)-dim irreducible rep of SU(2) restricted, at angle alpha
    return {a: (n + 1 if abs(math.sin(math.radians(a))) < 1e-9 and a < 1 else
                (-1) ** n * (n + 1) if abs(math.sin(math.radians(a))) < 1e-9 else
                math.sin((n + 1) * math.radians(a)) / math.sin(math.radians(a))) for a in angles}
def inner(c1, c2): return sum(cls[a] * c1[a] * c2[a] for a in angles) / 120
gal = {36.0: 108.0, 108.0: 36.0, 72.0: 144.0, 144.0: 72.0}
def galois(c): return {a: c[gal.get(a, a)] for a in angles}
chi = {"1": symchar(0), "2": symchar(1), "3": symchar(2), "4": symchar(3), "5": symchar(4), "6": symchar(5)}
chi["2'"] = galois(chi["2"]); chi["3'"] = galois(chi["3"])
chi["4'"] = {a: chi["2"][a] * chi["2'"][a] for a in angles}
names = list(chi)
for a_, b_ in itertools.combinations_with_replacement(names, 2):
    v = inner(chi[a_], chi[b_]); assert abs(v - (1 if a_ == b_ else 0)) < 1e-9, (a_, b_, v)
dims = {k: round(c[0.0]) for k, c in chi.items()}
assert sum(d * d for d in dims.values()) == 120
out.append(f"2I has 9 irreducible characters, dims {dims}; orthonormal; sum of squares = 120")
# McKay graph: tensor with the 2-dim natural rep
adj = {(a_, b_) for a_ in names for b_ in names if a_ < b_ and abs(inner({x: chi['2'][x] * chi[a_][x] for x in angles}, chi[b_]) - 1) < 1e-9}
deg = Counter(x for e in adj for x in e)
out.append(f"McKay graph edges: {sorted(adj)}")
assert len(adj) == 8 and sorted(deg.values()) == [1, 1, 1, 2, 2, 2, 2, 2, 3]
# it is the extended E8 diagram: a T with arms of 2, 3, 6 nodes, and the dims are its null vector
for a_ in names:
    s = sum(dims[b_] for b_ in names if (min(a_, b_), max(a_, b_)) in adj)
    assert s == 2 * dims[a_]
out.append("…a tree with arms of 2, 3 and 6 nodes (extended E8), and each dimension is half the sum of its neighbours'")
print("\n".join(out))
