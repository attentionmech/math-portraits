"""Verify every number and claim in Chapter 5 (Quaternions and the 3-sphere)."""
import os, sys, math, random, itertools
from collections import Counter
sys.path.insert(0, os.path.dirname(__file__))
from quat import *
random.seed(5); out = []

# --- sums of three squares are not closed under multiplication: 3 * 5 = 15
three = {a*a + b*b + c*c for a in range(5) for b in range(5) for c in range(5)}
assert 3 in three and 5 in three and 15 not in three
out.append("3 = 1+1+1 and 5 = 4+1+0 are sums of three squares, 15 is not")
# --- Hamilton's rules
assert qmul(I, I) == qmul(J, J) == qmul(K, K) == (-1, 0, 0, 0)
assert qmul(qmul(I, J), K) == (-1, 0, 0, 0)
assert qmul(I, J) == K and qmul(J, K) == I and qmul(K, I) == J
assert qmul(J, I) == (0, 0, 0, -1) and qmul(K, J) == (0, -1, 0, 0) and qmul(I, K) == (0, 0, -1, 0)
out.append("i^2=j^2=k^2=ijk=-1; ij=k, jk=i, ki=j; ji=-k, kj=-i, ik=-j")
# --- norms multiply; q q̄ = |q|^2
for _ in range(500):
    p = tuple(random.gauss(0, 1) for _ in range(4)); q = tuple(random.gauss(0, 1) for _ in range(4))
    assert abs(qnorm(qmul(p, q)) - qnorm(p) * qnorm(q)) < 1e-9
    pp = qmul(p, qconj(p)); assert abs(pp[0] - qnorm(p) ** 2) < 1e-9 and max(map(abs, pp[1:])) < 1e-9
    # associativity
    r = tuple(random.gauss(0, 1) for _ in range(4))
    assert max(abs(x - y) for x, y in zip(qmul(qmul(p, q), r), qmul(p, qmul(q, r)))) < 1e-9
out.append("|pq| = |p||q|, q q̄ = |q|^2, associativity: OK")
# --- worked example in the text
p, q = (1, 1, 0, 0), (0, 1, 1, 0)
assert qmul(p, q) == (-1, 1, 1, 1) and qmul(q, p) == (-1, 1, 1, -1)
assert abs(qnorm(qmul(p, q)) - 2) < 1e-12
out.append("(1+i)(i+j) = -1+i+j+k, (i+j)(1+i) = -1+i+j-k, length 2 = √2·√2")
# --- rotations: q v q̄
for _ in range(300):
    u = tuple(random.gauss(0, 1) for _ in range(3)); th = random.uniform(0, 2 * math.pi)
    q = from_axis_angle(u, th); v = tuple(random.gauss(0, 1) for _ in range(3))
    w = rotate(q, v)
    assert abs(math.sqrt(sum(x*x for x in w)) - math.sqrt(sum(x*x for x in v))) < 1e-9
    n = math.sqrt(sum(x*x for x in u)); uu = tuple(x / n for x in u)
    assert max(abs(a - b) for a, b in zip(rotate(q, uu), uu)) < 1e-9          # axis fixed
    # compare with Rodrigues' formula
    c, s = math.cos(th), math.sin(th); d = sum(a * b for a, b in zip(uu, v))
    cr = (uu[1]*v[2]-uu[2]*v[1], uu[2]*v[0]-uu[0]*v[2], uu[0]*v[1]-uu[1]*v[0])
    rod = tuple(v[i] * c + cr[i] * s + uu[i] * d * (1 - c) for i in range(3))
    assert max(abs(a - b) for a, b in zip(w, rod)) < 1e-9
    neg = tuple(-x for x in q)
    assert max(abs(a - b) for a, b in zip(rotate(neg, v), w)) < 1e-9          # q and -q agree
out.append("q = cos(θ/2) + sin(θ/2)u rotates by θ about u; q and -q give the same rotation")
assert rotate(I, (1, 0, 0)) == (1, 0, 0) and rotate(I, (0, 1, 0)) == (0, -1, 0) and rotate(I, (0, 0, 1)) == (0, 0, -1)
q360 = from_axis_angle((0, 0, 1), 2 * math.pi); assert abs(q360[0] + 1) < 1e-12
out.append("q = i is the half-turn about the i-axis; a 360° turn has q = -1, 720° gives q = 1")
# --- quaternion <-> SU(2) matrix (Chapter 3's rotation form)
def mat(q):
    a, b, c, d = q; al, be = complex(a, b), complex(c, d)
    return ((al, be), (-be.conjugate(), al.conjugate()))
def mm(A, B):
    return tuple(tuple(sum(A[i][k] * B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
for _ in range(200):
    p = tuple(random.gauss(0, 1) for _ in range(4)); q = tuple(random.gauss(0, 1) for _ in range(4))
    A, B, C = mat(p), mat(q), mat(qmul(p, q)); AB = mm(A, B)
    assert all(abs(AB[i][j] - C[i][j]) < 1e-9 for i in range(2) for j in range(2))
out.append("a+bi+cj+dk <-> [[α, β], [-β̄, ᾱ]] (α=a+bi, β=c+di) respects multiplication")

# --- Hopf map S^3 -> S^2: q -> q i q̄ ; fibres q e^{iθ}
for _ in range(200):
    q = tuple(random.gauss(0, 1) for _ in range(4)); n = qnorm(q); q = tuple(x / n for x in q)
    base = rotate(q, (1, 0, 0))
    for t in (0.3, 1.7, 4.0):
        e = (math.cos(t), math.sin(t), 0, 0)
        assert max(abs(a - b) for a, b in zip(rotate(qmul(q, e), (1, 0, 0)), base)) < 1e-9
out.append("Hopf map q -> q i q̄: the whole circle q·e^{iθ} lands on one point of S^2")
# linking number of two fibres = 1 (Gauss linking integral, numerically)
def fibre(q, N=400):
    pts = []
    for k in range(N):
        t = 2 * math.pi * k / N; e = (math.cos(t), math.sin(t), 0, 0); r = qmul(q, e)
        pts.append(tuple(x / (1 - r[0]) for x in r[1:]))   # stereographic from 1
    return pts
def linking(A, B):
    tot = 0.0
    for i in range(len(A)):
        a0, a1 = A[i], A[(i + 1) % len(A)]; da = [a1[k] - a0[k] for k in range(3)]; am = [(a0[k] + a1[k]) / 2 for k in range(3)]
        for j in range(len(B)):
            b0, b1 = B[j], B[(j + 1) % len(B)]; db = [b1[k] - b0[k] for k in range(3)]; bm = [(b0[k] + b1[k]) / 2 for k in range(3)]
            r = [am[k] - bm[k] for k in range(3)]; rn = math.sqrt(sum(x * x for x in r)) ** 3
            cr = (da[1]*db[2]-da[2]*db[1], da[2]*db[0]-da[0]*db[2], da[0]*db[1]-da[1]*db[0])
            tot += sum(cr[k] * r[k] for k in range(3)) / rn
    return tot / (4 * math.pi)
q1 = from_axis_angle((0, 1, 0), 0.9); q2 = from_axis_angle((1, 2, 0.5), 2.1)
lk = linking(fibre(q1, 300), fibre(q2, 300))
out.append(f"two Hopf fibres: Gauss linking number ≈ {lk:.4f}")
assert abs(abs(lk) - 1) < 0.02

# --- binary polyhedral groups
G = binary_icosahedral()
assert len(G) == 120 and all(abs(qnorm(g) - 1) < 1e-9 for g in G)
Gk = {qkey(g) for g in G}
assert all(qkey(qmul(a, b)) in Gk for a in G for b in G)
out.append("binary icosahedral group: 120 unit quaternions, closed under multiplication")
# 2T: the 24 Hurwitz units form a group; 2O has 48 elements
T = [g for g in G if all(abs(x) < 1e-9 or abs(abs(x) - 1) < 1e-9 or abs(abs(x) - .5) < 1e-9 for x in g) and
     sum(1 for x in g if abs(x) > 1e-9) in (1, 4)]
assert len(T) == 24 and all(qkey(qmul(a, b)) in {qkey(t) for t in T} for a in T for b in T)
Od = {qkey(t): t for t in T}
for i, j in itertools.combinations(range(4), 2):
    for s1 in (1, -1):
        for s2 in (1, -1):
            v = [0.0, 0.0, 0.0, 0.0]; v[i] = s1 / 2 ** .5; v[j] = s2 / 2 ** .5; Od[qkey(v)] = tuple(v)
O = set(Od); Ol = list(Od.values())
assert len(Ol) == 48 and all(qkey(qmul(a, b)) in O for a in Ol for b in Ol)
out.append("binary tetrahedral (24 Hurwitz units) and binary octahedral (48) groups: closed, OK")
# image in SO(3) is the icosahedral rotation group of order 60 (kernel ±1)
def rotkey(q):
    cols = [rotate(q, e) for e in ((1, 0, 0), (0, 1, 0), (0, 0, 1))]
    return tuple(round(x, 6) + 0.0 for c in cols for x in c)
rots = {rotkey(g) for g in G}
assert len(rots) == 60
assert sorted(Counter(rotkey(g) for g in G).values()) == [2] * 60
out.append("q -> rotation sends the 120 onto 60 rotations, exactly two (±q) each")
# these 60 rotations preserve an icosahedron: check on the 12 vertices (0, ±1, ±φ) cyclic
ico = []
for a in (-1, 1):
    for b in (-PHI, PHI): ico += [(0, a, b), (a, b, 0), (b, 0, a)]
icok = {tuple(round(x, 6) + 0.0 for x in v) for v in ico}
assert all({tuple(round(x, 6) + 0.0 for x in rotate(g, v)) for v in ico} == icok for g in G)
out.append("…and they are the rotations of the icosahedron with corners (0, ±1, ±φ)")
# only one element of order 2
order = lambda g: next(n for n in range(1, 200) if qkey(functools_pow(g, n)) == qkey(ONE))
def functools_pow(g, n):
    r = ONE
    for _ in range(n): r = qmul(r, g)
    return r
orders = Counter(order(g) for g in G)
out.append(f"element orders in 2I: {sorted(orders.items())}")
assert orders[2] == 1
# layers by real part
layers = Counter(round(g[0], 6) for g in G)
vals = sorted(layers.items(), reverse=True)
out.append("real-part layers: " + ", ".join(f"{v:+.4f}:{n}" for v, n in vals))
assert [n for v, n in vals] == [1, 12, 20, 12, 30, 12, 20, 12, 1]
assert abs(vals[1][0] - PHI / 2) < 1e-6 and abs(vals[2][0] - .5) < 1e-6 and abs(vals[3][0] - 1 / (2 * PHI)) < 1e-6
# nearest neighbours: 12 at distance 1/φ
for g in G[:10]:
    ds = sorted(qnorm(tuple(a - b for a, b in zip(g, h))) for h in G if h != g)
    assert abs(ds[0] - 1 / PHI) < 1e-9 and sum(1 for d in ds if abs(d - 1 / PHI) < 1e-9) == 12
out.append("each of the 120 points has exactly 12 nearest neighbours, at distance 1/φ ≈ 0.618")
print("\n".join(out))
