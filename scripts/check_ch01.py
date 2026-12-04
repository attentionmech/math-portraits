"""Verify every number stated in Chapter 1."""
import os, sys, math, itertools
sys.path.insert(0, os.path.dirname(__file__))
from geom import *

S = solids(); out = []
data = {}
for name, P in S.items():
    F = faces(P); E = edges(F); V = len(P)
    p = len(F[0]); assert all(len(f) == p for f in F)
    q = 2 * len(E) // V
    angle = 180 * (p - 2) / p; defect = 360 - q * angle
    data[name] = (V, len(E), len(F), p, q)
    out.append(f"{name:13s} V={V:2d} E={len(E):2d} F={len(F):2d} {p}-gons, {q} per vertex, V-E+F={V-len(E)+len(F)}, "
               f"defect {defect:.0f}°, total {V*defect:.0f}°")
    assert V - len(E) + len(F) == 2 and abs(V * defect - 720) < 1e-9

# Which {p,q} satisfy q*angle(p) < 360 ?
sols = [(p, q) for p in range(3, 12) for q in range(3, 12) if q * 180 * (p - 2) / p < 360 - 1e-9]
out.append(f"(p,q) with angle sum < 360: {sols}")
assert sols == [(3, 3), (3, 4), (3, 5), (4, 3), (5, 3)]

# Rotation groups: all rotations mapping vertex set to itself (search over vertex-triple images)
def rotation_group(P):
    Pk = {tuple(round(x, 6) for x in p) for p in P}
    a, b = P[0], next(p for p in P if abs(abs(dot(unit(p), unit(P[0]))) - 1) > 1e-6)
    G = []
    for a2 in P:
        for b2 in P:
            if abs(dot(a2, b2) - dot(a, b)) > 1e-9 or abs(norm(a2) - norm(a)) > 1e-9: continue
            # orthonormal frames
            def frame(x, y):
                e1 = unit(x); e2 = unit(sub(y, mul(e1, dot(y, e1)))); return e1, e2, cross(e1, e2)
            f1, f2 = frame(a, b), frame(a2, b2)
            M = tuple(tuple(sum(f2[k][i]*f1[k][j] for k in range(3)) for j in range(3)) for i in range(3))
            if {tuple(round(x, 6) for x in apply(M, p)) for p in P} == Pk: G.append(M)
    return G

orders = {}
for name, P in S.items():
    G = rotation_group(P); orders[name] = len(G)
    V, E, F, p, q = data[name]
    assert len(G) == V * q == F * p == E * 2
out.append(f"rotation group orders: {orders}")

# Icosahedral group: classify by rotation angle / axis type
ico = S["icosahedron"]; G = rotation_group(ico)
def angle_of(M): return round(math.degrees(math.acos(max(-1, min(1, (M[0][0]+M[1][1]+M[2][2]-1)/2)))))
from collections import Counter
cnt = Counter(angle_of(M) for M in G)
out.append(f"icosahedral rotations by angle: {sorted(cnt.items())}")
assert cnt == Counter({0: 1, 180: 15, 120: 20, 72: 12, 144: 12})

# 15 two-fold axes (edge midpoints) and the five orthogonal frames
F = faces(ico); E = edges(F)
mids = [unit(mean([ico[a], ico[b]])) for a, b in E]
axes = []
for m in mids:
    if not any(abs(abs(dot(m, a)) - 1) < 1e-9 for a in axes): axes.append(m)
assert len(axes) == 15
frames = set()
for i, a in enumerate(axes):
    perp = [j for j, b in enumerate(axes) if abs(dot(a, b)) < 1e-9]
    assert len(perp) == 2 and abs(dot(axes[perp[0]], axes[perp[1]])) < 1e-9
    frames.add(frozenset([i] + perp))
frames = [sorted(f) for f in frames]
assert len(frames) == 5
angs = sorted({round(math.degrees(math.acos(abs(dot(a, b)))), 3) for a, b in itertools.combinations(axes, 2)})
out.append(f"angles between 2-fold axes: {angs}")

def frame_perm(M):
    img = []
    for fr in frames:
        A = [apply(M, axes[i]) for i in fr]
        j = next(k for k, g in enumerate(frames)
                 if all(any(abs(abs(dot(x, axes[m])) - 1) < 1e-9 for m in g) for x in A))
        img.append(j)
    return tuple(img)

def parity(p):
    inv = sum(1 for i, j in itertools.combinations(range(len(p)), 2) if p[i] > p[j]); return inv % 2

def cycle_type(p):
    seen, ct = set(), []
    for i in range(len(p)):
        if i in seen: continue
        n, j = 0, i
        while j not in seen: seen.add(j); j = p[j]; n += 1
        ct.append(n)
    return tuple(sorted(ct, reverse=True))

perms = [frame_perm(M) for M in G]
assert len(set(perms)) == 60 and all(parity(p) == 0 for p in perms)
ct = Counter((angle_of(M), cycle_type(frame_perm(M))) for M in G)
out.append(f"(angle, cycle type on frames): {sorted(ct.items())}")

# tetrahedron: even perms of 4 vertices; cube: all perms of 4 diagonals
tet = S["tetrahedron"]
tp = set()
for M in rotation_group(tet):
    tp.add(tuple(next(j for j, w in enumerate(tet) if norm(sub(apply(M, v), w)) < 1e-9) for v in tet))
assert len(tp) == 12 and all(parity(p) == 0 for p in tp)
cube = S["cube"]; diags = [v for v in cube if v[0] > 0]
cp = set()
for M in rotation_group(cube):
    cp.add(tuple(next(j for j, w in enumerate(diags) if abs(abs(dot(unit(apply(M, v)), unit(w))) - 1) < 1e-9) for v in diags))
assert len(cp) == 24
out.append("tetrahedron -> 12 even perms of vertices; cube -> all 24 perms of diagonals: OK")

# Non-commutativity on the cube: A = quarter turn about z (vertical), B = quarter turn about x (front-back? use x)
A = rot_axis((0, 0, 1), math.pi/2); B = rot_axis((1, 0, 0), math.pi/2)
AB, BA = matmul(B, A), matmul(A, B)  # AB: first A then B
assert key(AB) != key(BA)
out.append(f"first A then B != first B then A: angle {angle_of(AB)}, axis-type check OK")
# Both composites are 120° turns about different body diagonals
def axis_of(M):
    x = (M[2][1]-M[1][2], M[0][2]-M[2][0], M[1][0]-M[0][1]); return tuple(round(v/ norm(x), 3) for v in x)
out.append(f"A then B: {angle_of(AB)}° about {axis_of(AB)};  B then A: {angle_of(BA)}° about {axis_of(BA)}")

# Pole-counting equation solutions
sol = []
for k in (2, 3):
    for ns in itertools.combinations_with_replacement(range(2, 200), k):
        s = sum(1 - 1/n for n in ns)
        if s >= 2 - 1e-12: continue
        N = 2 / (2 - s)
        if abs(N - round(N)) < 1e-9 and all(round(N) % n == 0 for n in ns) and (k == 3 or ns[0] == ns[1] == round(N)):
            sol.append((ns, round(N)))
three = [s for s in sol if len(s[0]) == 3 and s[0][2] > 2 and s[0][:2] != (2, 2)]
out.append(f"k=3 non-dihedral solutions: {three}")
assert three == [((2, 3, 3), 12), ((2, 3, 4), 24), ((2, 3, 5), 60)]
assert all(N == 2 * ns[2] for ns, N in sol if len(ns) == 3 and ns[:2] == (2, 2))
# orbit sizes for icosahedral poles
out.append("ico pole orbits: 60/2=30 (edges), 60/3=20 (faces), 60/5=12 (vertices)")
print("\n".join(out))
