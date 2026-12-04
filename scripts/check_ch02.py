"""Verify every number stated in Chapter 2 (Surfaces)."""
import os, sys, math, itertools
sys.path.insert(0, os.path.dirname(__file__))
from geom import *
out = []

# ---- Gluing words on a polygon: Euler characteristic and orientability ----
def glue(word):
    """word: list of (label, +1/-1) going round a 2n-gon; label None = free boundary edge.
    Returns V, E, F, chi, orientable, number of boundary edges."""
    n = len(word); parent = list(range(n))
    def find(x):
        while parent[x] != x: parent[x] = parent[parent[x]]; x = parent[x]
        return x
    def union(a, b): parent[find(a)] = find(b)
    ends = {}
    for i, (lab, d) in enumerate(word):
        if lab is None: continue
        s, e = (i, (i + 1) % n) if d > 0 else ((i + 1) % n, i)
        ends.setdefault(lab, []).append((s, e))
    for lab, occ in ends.items():
        assert len(occ) == 2, lab
        (s1, e1), (s2, e2) = occ; union(s1, s2); union(e1, e2)
    V = len({find(i) for i in range(n)})
    E = len(ends) + sum(1 for lab, _ in word if lab is None)
    orientable = all(sorted(d for l, d in word if l == lab) == [-1, 1] for lab in ends)
    return V, E, 1, V - E + 1, orientable

W = {
    "sphere": [("a", 1), ("a", -1), ("b", 1), ("b", -1)],
    "torus": [("a", 1), ("b", 1), ("a", -1), ("b", -1)],
    "Klein bottle": [("a", 1), ("b", 1), ("a", -1), ("b", 1)],
    "projective plane": [("a", 1), ("b", 1), ("a", 1), ("b", 1)],
    "cylinder": [(None, 1), ("b", 1), (None, 1), ("b", -1)],
    "Möbius strip": [(None, 1), ("b", 1), (None, 1), ("b", 1)],
    "two-holed torus": [("a",1),("b",1),("a",-1),("b",-1),("c",1),("d",1),("c",-1),("d",-1)],
}
expect = {"sphere": (2, True), "torus": (0, True), "Klein bottle": (0, False), "projective plane": (1, False),
          "cylinder": (0, True), "Möbius strip": (0, False), "two-holed torus": (-2, True)}
for name, w in W.items():
    V, E, F, chi, ori = glue(w)
    out.append(f"{name:17s} V={V} E={E} F={F} chi={chi} orientable={ori}")
    assert (chi, ori) == expect[name], name
# genus g: word a1 b1 a1^-1 b1^-1 ... gives chi = 2-2g
for g in range(1, 6):
    w = []
    for k in range(g): w += [(f"a{k}", 1), (f"b{k}", 1), (f"a{k}", -1), (f"b{k}", -1)]
    assert glue(w)[3] == 2 - 2 * g
# k crosscaps: c1 c1 c2 c2 ... gives chi = 2-k
for k in range(1, 6):
    w = []
    for j in range(k): w += [(f"c{j}", 1), (f"c{j}", 1)]
    V, E, F, chi, ori = glue(w); assert chi == 2 - k and not ori
out.append("genus g -> 2-2g (g=1..5), k crosscaps -> 2-k (k=1..5): OK")

# ---- Torus grid: m x n grid on the glued square ----
for m, n in [(1, 1), (3, 4), (6, 10)]:
    V, E, F = m * n, 2 * m * n, m * n
    assert V - E + F == 0
out.append("m x n grid on torus: V=mn, E=2mn, F=mn, chi=0")
# naive count without gluing: (m+1)(n+1) - (m(n+1)+n(m+1)) + mn = 1
m, n = 3, 4
assert (m + 1) * (n + 1) - (m * (n + 1) + n * (m + 1)) + m * n == 1

# ---- Picture-frame polyhedron: 3x3x1 block with a 1x1 square hole ----
outer = [(x, y) for x in (0, 3) for y in (0, 3)]
inner = [(x, y) for x in (1, 2) for y in (1, 2)]
verts = [(x, y, z) for (x, y) in outer + inner for z in (0, 1)]
def ring(pts):  # order corners of a square counter-clockwise
    c = (sum(p[0] for p in pts) / 4, sum(p[1] for p in pts) / 4)
    return sorted(pts, key=lambda p: math.atan2(p[1] - c[1], p[0] - c[0]))
O, I = ring(outer), ring(inner)
faces = []
for z in (0, 1):  # top and bottom annuli, each split into 4 trapezoids
    for k in range(4):
        q = [O[k], O[(k + 1) % 4], I[(k + 1) % 4], I[k]]
        faces.append([verts.index((x, y, z)) for x, y in q])
for R in (O, I):  # outer and inner walls
    for k in range(4):
        a, b = R[k], R[(k + 1) % 4]
        faces.append([verts.index((*a, 0)), verts.index((*b, 0)), verts.index((*b, 1)), verts.index((*a, 1))])
E = set()
for f in faces:
    for a, b in zip(f, f[1:] + f[:1]): E.add(frozenset((a, b)))
V, F = len(verts), len(faces)
out.append(f"picture frame: V={V} E={len(E)} F={F} chi={V - len(E) + F}")
assert V - len(E) + F == 0
def angle_at(f, vi):
    k = f.index(vi); p = verts[vi]; a = verts[f[k - 1]]; b = verts[f[(k + 1) % len(f)]]
    u, w = sub(a, p), sub(b, p); return math.degrees(math.acos(dot(u, w) / norm(u) / norm(w)))
gaps = []
for vi in range(V):
    tot = sum(angle_at(f, vi) for f in faces if vi in f)
    gaps.append(round(360 - tot, 6))
from collections import Counter
out.append(f"picture-frame gaps: {sorted(Counter(gaps).items())}, total {sum(gaps):.0f}")
# Note: with trapezoid faces, the angles at a vertex are summed over all faces meeting there.
assert abs(sum(gaps)) < 1e-6
assert Counter(gaps) == Counter({90.0: 8, -90.0: 8})

# ---- Smooth torus: Gauss-Bonnet numerically ----
R_, r_ = 2.0, 0.8
def K(v): return math.cos(v) / (r_ * (R_ + r_ * math.cos(v)))
def dA(v): return r_ * (R_ + r_ * math.cos(v))
N = 2000
tot = outer_ = inner_ = 0.0
for i in range(N):
    v = -math.pi + (i + .5) * 2 * math.pi / N
    val = K(v) * dA(v) * (2 * math.pi) * (2 * math.pi / N)
    tot += val
    if math.cos(v) > 0: outer_ += val
    else: inner_ += val
out.append(f"torus total curvature {tot:.2e}; outer half {outer_/math.pi:.4f}π; inner half {inner_/math.pi:.4f}π")
assert abs(tot) < 1e-9 and abs(outer_ - 4 * math.pi) < 1e-3 and abs(inner_ + 4 * math.pi) < 1e-3
# sphere of radius rho: K = 1/rho^2, area 4 pi rho^2 -> 4 pi = 720 degrees
out.append("sphere total curvature 4π = 720°; 2π·χ with χ=2")
print("\n".join(out))
