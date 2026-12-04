"""Verify every number and formula stated in Chapter 3 (The Riemann Sphere)."""
import os, sys, cmath, math, random, itertools
sys.path.insert(0, os.path.dirname(__file__))
from cplx import *
from geom import dot, sub, norm, unit, cross, apply, matmul, rot_axis
out = []; random.seed(1)

# multiplication: lengths multiply, angles add; |zw|^2 identity
for _ in range(100):
    z, w = complex(random.uniform(-3, 3), random.uniform(-3, 3)), complex(random.uniform(-3, 3), random.uniform(-3, 3))
    assert abs(abs(z * w) - abs(z) * abs(w)) < 1e-12
    a, b, c, d = z.real, z.imag, w.real, w.imag
    assert abs((a*c - b*d)**2 + (a*d + b*c)**2 - (a*a + b*b)*(c*c + d*d)) < 1e-9
    d_ang = (cmath.phase(z) + cmath.phase(w) - cmath.phase(z * w)) / (2 * math.pi)
    assert abs(d_ang - round(d_ang)) < 1e-12
out.append("|zw| = |z||w| and angles add: OK")
assert 1j * 1j == -1 and (1 + 1j) * (1 - 1j) == 2
# roots of unity
for n in (4, 5, 6):
    roots = [cmath.exp(2j * math.pi * k / n) for k in range(n)]
    assert all(abs(r ** n - 1) < 1e-12 for r in roots)
assert abs(cmath.exp(2j*math.pi/4) - 1j) < 1e-15
e = EPS5
assert abs(1 + e + e**2 + e**3 + e**4) < 1e-12
assert abs((e + e**4) - 1 / PHI) < 1e-12 and abs((e**2 + e**3) + PHI) < 1e-12
out.append(f"eps+eps^4 = 2cos72° = 1/phi = {1/PHI:.6f};  eps^2+eps^3 = -phi")

# stereographic projection
assert to_plane((0, 0, -1)) == 0 and to_plane((0, 0, 1)) == INF
for _ in range(200):
    P = unit((random.gauss(0, 1), random.gauss(0, 1), random.gauss(0, 1)))
    z = to_plane(P); Q = to_sphere(z)
    assert norm(sub(P, Q)) < 1e-9
    if abs(P[2]) < 1e-9: assert abs(abs(z) - 1) < 1e-9
    # 1/z  <->  (X, -Y, -Z): a half-turn about the X axis
    assert abs(1 / z - to_plane((P[0], -P[1], -P[2]))) < 1e-8
    # eps*z <-> rotation about the vertical axis by 72°
    R = rot_axis((0, 0, 1), 2 * math.pi / 5)
    assert abs(EPS5 * z - to_plane(apply(R, P))) < 1e-8
    # antipodal map  z -> -1/conj(z)
    assert abs(-1 / z.conjugate() - to_plane((-P[0], -P[1], -P[2]))) < 1e-8
out.append("stereographic: S->0, N->oo, equator->|z|=1; 1/z = half-turn about real axis; eps*z = 72° spin; -1/conj z = antipode")

# circles/lines -> circles under 1/z (lines x = c map to circles through 0)
for c_ in (0.5, 1.0, 2.0):
    pts = [1 / complex(c_, t) for t in (-3.0, -1.0, 0.4, 2.0, 5.0)]
    centre = 1 / (2 * c_)  # circle centre (1/(2c), 0), radius 1/(2c)
    assert all(abs(abs(p - centre) - 1 / (2 * c_)) < 1e-12 for p in pts)
out.append("1/z maps the line x=c to the circle through 0 with centre 1/(2c), radius 1/(2c)")

# composition of Möbius maps = matrix product
for _ in range(50):
    M = tuple(complex(random.gauss(0, 1), random.gauss(0, 1)) for _ in range(4))
    N = tuple(complex(random.gauss(0, 1), random.gauss(0, 1)) for _ in range(4))
    z = complex(random.gauss(0, 1), random.gauss(0, 1))
    assert abs(mob(M, mob(N, z)) - mob(compose(M, N), z)) < 1e-7 * (1 + abs(mob(M, mob(N, z))))
out.append("composition of Möbius maps = 2x2 matrix multiplication: OK")

# Klein's icosahedron
V = klein_vertices(); P = [to_sphere(z) for z in V]
dists = sorted(norm(sub(p, q)) for p, q in itertools.combinations(P, 2))
edge = dists[0]
nbrs = [sum(1 for q in P if abs(norm(sub(p, q)) - edge) < 1e-9) for p in P]
assert nbrs == [5] * 12 and sum(1 for d in dists if abs(d - edge) < 1e-9) == 30
assert all(abs(norm(p) - 1) < 1e-12 for p in P)
lat = [p[2] for p in P]
out.append(f"Klein vertices form a regular icosahedron (30 equal edges); ring heights {sorted(set(round(z,6) for z in lat))}; 1/sqrt5={1/5**.5:.6f}")
assert abs(abs(V[2]) - 1 / PHI) < 1e-12 and abs(abs(V[3]) - PHI) < 1e-12
# polynomial whose roots are the 11 finite vertices
f = lambda z: z ** 11 + 11 * z ** 6 - z
assert all(abs(f(z)) < 1e-9 for z in V if z != INF)
out.append("the 11 finite vertices are exactly the roots of z^11 + 11 z^6 - z = z(z^10 + 11 z^5 - 1)")

# The icosahedral rotation group as Möbius maps
Pk = {tuple(round(x, 6) for x in p) for p in P}
rots = []
a0, b0 = P[0], P[2]
def frame(x, y):
    e1 = unit(x); e2 = unit(sub(y, tuple(v * dot(y, e1) for v in e1))); return e1, e2, cross(e1, e2)
for a in P:
    for b in P:
        if abs(dot(a, b) - dot(a0, b0)) > 1e-9: continue
        f1, f2 = frame(a0, b0), frame(a, b)
        M = tuple(tuple(sum(f2[k][i] * f1[k][j] for k in range(3)) for j in range(3)) for i in range(3))
        if {tuple(round(x, 6) for x in apply(M, p)) for p in P} == Pk: rots.append(M)
assert len(rots) == 60
mobs = []
probe = [0.3 + 0.1j, -0.7 + 0.4j, 1.3 - 0.9j]
for R in rots:
    w = [to_plane(apply(R, to_sphere(z))) for z in probe]
    M = through_three(probe, w)
    a, b, c, d = M
    # rotation form: c = -conj(b), d = conj(a), |a|^2+|b|^2 = 1  (up to an overall sign)
    assert abs(c + b.conjugate()) < 1e-8 and abs(d - a.conjugate()) < 1e-8 and abs(abs(a)**2 + abs(b)**2 - 1) < 1e-8
    # it really permutes the 12 vertices
    imgs = [mob(M, z) for z in V]
    for zi in imgs:
        assert any((zi == INF and v == INF) or (zi != INF and v != INF and abs(zi - v) < 1e-7) for v in V)
    mobs.append(M)
out.append("all 60 icosahedral rotations have the form (a z + b)/(-conj(b) z + conj(a)) with |a|^2+|b|^2=1")
mats = set()
for M in mobs:
    for s in (1, -1):
        mats.add(tuple(round(x.real, 6) + 0.0 for x in (s*M[0], s*M[1], s*M[2], s*M[3])) +
                 tuple(round(x.imag, 6) + 0.0 for x in (s*M[0], s*M[1], s*M[2], s*M[3])))
assert len(mats) == 120
out.append("60 rotations <-> 120 normalised matrices (each rotation has two: M and -M)")

# specific symmetries
def is_sym(M):
    for v in V:
        w = mob(M, v)
        if not any((w == INF and u == INF) or (w != INF and u != INF and abs(w - u) < 1e-9) for u in V): return False
    return True
assert is_sym((EPS5, 0, 0, 1))             # z -> eps z
assert is_sym((0, -1, 1, 0))               # z -> -1/z
T = (-(EPS5 - EPS5**4), EPS5**2 - EPS5**3, EPS5**2 - EPS5**3, EPS5 - EPS5**4)
assert is_sym(T)
s72, s36 = math.sin(math.radians(72)), math.sin(math.radians(36))
assert is_sym((-s72, s36, s36, s72))  # the same T with real coefficients
assert abs(PHI**5 - (11 + 5 * 5**.5) / 2) < 1e-12
assert abs(math.degrees(math.acos(1 / 5**.5)) - 63.4349) < 1e-3
out.append("z->eps z, z->-1/z and Klein's T(z) = (-(e-e^4)z + (e^2-e^3)) / ((e^2-e^3)z + (e-e^4)) are symmetries")
# group generated by eps z, -1/z only has order 10; adding T gives 60
def gen(gens):
    key = lambda M: tuple(round(v, 6) for x in normalise(M) for v in (x.real, x.imag))
    seen = {}; frontier = [(1, 0, 0, 1)]
    while frontier:
        nxt = []
        for A in frontier:
            for g in gens:
                B = normalise(compose(g, A)); k1 = key(B); k2 = key(tuple(-x for x in B))
                if k1 not in seen and k2 not in seen: seen[k1] = B; nxt.append(B)
        frontier = nxt
    return len(seen)
assert gen([(EPS5, 0, 0, 1), (0, -1, 1, 0)]) == 10
assert gen([(EPS5, 0, 0, 1), (0, -1, 1, 0), T]) == 60
assert gen([(EPS5, 0, 0, 1), T]) == 60
out.append("<eps z, -1/z> has order 10 (dihedral); <eps z, T> has order 60")
# T is a half-turn: T∘T = identity map
TT = normalise(compose(T, T)); assert abs(TT[1]) < 1e-9 and abs(TT[2]) < 1e-9
out.append("T is a half-turn (T∘T = identity)")
print("\n".join(out))
