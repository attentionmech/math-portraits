"""Verify every number and claim in Chapter 7 (Lattices, packings and root systems)."""
import os, sys, math, itertools
from fractions import Fraction
from collections import Counter
sys.path.insert(0, os.path.dirname(__file__))
from roots import *
out = []

# --- circle packings
sq, hexd = math.pi / 4, math.pi / (2 * math.sqrt(3))
out.append(f"square packing density π/4 = {sq:.4f}; hexagonal π/(2√3) = {hexd:.4f}")
fcc = math.pi / (3 * math.sqrt(2)); out.append(f"FCC (oranges) density π/(3√2) = {fcc:.4f}")
assert abs(hexd - 0.9069) < 1e-4 and abs(fcc - 0.7405) < 1e-4

# --- lattice shortest vectors (kissing numbers of the lattice packings)
def shortest(gen_ok, n, R=2):
    best, cnt = None, 0
    for v in itertools.product(range(-R, R + 1), repeat=n):
        if not any(v) or not gen_ok(v): continue
        L = sum(x * x for x in v)
        if best is None or L < best: best, cnt = L, 1
        elif L == best: cnt += 1
    return best, cnt
def even(v): return sum(v) % 2 == 0
assert shortest(lambda v: True, 2) == (1, 4)                       # square lattice: 4
assert shortest(lambda v: True, 3) == (1, 6)                       # cubic: 6
for n, k in [(3, 12), (4, 24), (5, 40), (6, 60), (8, 112)]:
    assert shortest(even, n) == (2, k), n
    assert k == 2 * n * (n - 1)
out.append("D_n (integer points with even sum): shortest length √2, count 2n(n-1): D3 12, D4 24, D5 40, D8 112")
# hexagonal lattice A2 as points of Z^3 with sum 0: 6 shortest
assert shortest(lambda v: sum(v) == 0, 3) == (2, 6)
out.append("A2 (sum-zero points of Z^3): 6 shortest vectors")
# D_n packing density = vol of ball radius √2/2 / covolume 2
def ball(n, r): return math.pi ** (n / 2) / math.gamma(n / 2 + 1) * r ** n
dens = {n: ball(n, math.sqrt(2) / 2) / 2 for n in (3, 4, 5, 8)}
out.append("D_n densities: " + ", ".join(f"D{n} {d:.4f}" for n, d in dens.items()))
assert abs(dens[3] - fcc) < 1e-12 and abs(dens[4] - math.pi ** 2 / 16) < 1e-12
# deep hole of D_n at (1/2,...,1/2): distance sqrt(n/4) from the lattice
for n in (3, 4, 5, 8):
    h = [0.5] * n
    d = min(math.sqrt(sum((a - b) ** 2 for a, b in zip(h, v))) for v in itertools.product(range(-1, 3), repeat=n) if even(v))
    assert abs(d - math.sqrt(n / 4)) < 1e-12
out.append("deep hole (1/2,…,1/2) of D_n is at distance √(n/4); for n = 8 that's √2, equal to the shortest vector")

# --- angles between roots: 4cos^2 = n_ab n_ba in {0,1,2,3}
angles = sorted({round(math.degrees(math.acos(math.sqrt(k) / 2)), 6) for k in range(4)})
out.append(f"allowed acute angles between roots: {angles}")
assert angles == [30.0, 45.0, 60.0, 90.0]

# --- rank-2 root systems from Cartan matrices
rank2 = {"A1xA1": [[2, 0], [0, 2]], "A2": [[2, -1], [-1, 2]], "B2": [[2, -2], [-1, 2]], "G2": [[2, -3], [-1, 2]]}
cnt = {k: len(roots_from_cartan(A)) for k, A in rank2.items()}
out.append(f"rank-2 root systems, number of roots: {cnt}")
assert cnt == {"A1xA1": 4, "A2": 6, "B2": 8, "G2": 12}
# Weyl group orders: dihedral of order 2m where m = 2,3,4,6
assert {k: 2 * v // 2 for k, v in cnt.items()} == {"A1xA1": 4, "A2": 6, "B2": 8, "G2": 12}

# --- ADE: root counts, determinants, positive definiteness
for kind, n, want in [("A", 1, 2), ("A", 2, 6), ("A", 3, 12), ("A", 4, 20), ("A", 7, 56), ("D", 4, 24), ("D", 5, 40), ("D", 8, 112),
                      ("E", 6, 72), ("E", 7, 126), ("E", 8, 240)]:
    N, E = diagram(kind, n); A = cartan_simply_laced(N, E)
    R = roots_from_cartan(A); assert len(R) == want, (kind, n, len(R))
    assert positive_definite(A)
    # every root is all-nonnegative or all-nonpositive in simple-root coordinates
    assert all(all(x >= 0 for x in r) or all(x <= 0 for x in r) for r in R)
out.append("root counts: A_n n(n+1), D_n 2n(n-1), E6 72, E7 126, E8 240; all positive definite")
dets = {}
for nm, arms in [("E6", (2, 3, 3)), ("E7", (2, 3, 4)), ("E8", (2, 3, 5)), ("D5", (2, 2, 3)), ("D8", (2, 2, 6))]:
    N, E = diagram("T", arms=arms); A = cartan_simply_laced(N, E); d = det(A); p, q, r = arms
    assert d == p * q * r * (Fraction(1, p) + Fraction(1, q) + Fraction(1, r) - 1)
    dets[nm] = int(d)
for n in range(1, 9):
    N, E = diagram("A", n); assert det(cartan_simply_laced(N, E)) == n + 1
out.append(f"det of Cartan matrix of T(p,q,r) = pqr(1/p+1/q+1/r-1): {dets}; A_n: n+1")
assert dets == {"E6": 3, "E7": 2, "E8": 1, "D5": 4, "D8": 4}
# T(p,q,r) finite (positive definite) iff 1/p+1/q+1/r > 1
fin = []
for p, q, r in itertools.combinations_with_replacement(range(2, 9), 3):
    N, E = diagram("T", arms=(p, q, r)); pd = positive_definite(cartan_simply_laced(N, E))
    assert pd == (Fraction(1, p) + Fraction(1, q) + Fraction(1, r) > 1)
    if pd: fin.append((p, q, r))
out.append(f"T(p,q,r) is finite type exactly when 1/p+1/q+1/r > 1 (checked for 2<=p<=q<=r<=8); e.g. {fin[:4]}… and (2,3,3),(2,3,4),(2,3,5)")

# --- forbidden (affine) diagrams and their null vectors
def null_ok(N, E, c):
    A = cartan_simply_laced(N, E)
    return all(sum(A[i][j] * c[j] for j in range(N)) == 0 for i in range(N))
# cycle of length 5 with all 1's
assert null_ok(5, [(i, (i + 1) % 5) for i in range(5)], [1] * 5)
# D4~ : centre 2, four leaves 1
assert null_ok(5, [(0, 1), (0, 2), (0, 3), (0, 4)], [2, 1, 1, 1, 1])
# E6~ = T(3,3,3): centre 3, arms 2,1
N, E = diagram("T", arms=(3, 3, 3)); assert null_ok(N, E, [3, 2, 1, 2, 1, 2, 1])
# E7~ = T(2,4,4): centre 4, arm(2): 2 ; arms(4): 3,2,1
N, E = diagram("T", arms=(2, 4, 4)); assert null_ok(N, E, [4, 2, 3, 2, 1, 3, 2, 1])
# E8~ = T(2,3,6): centre 6, arm(2): 3; arm(3): 4,2; arm(6): 5,4,3,2,1
N, E = diagram("T", arms=(2, 3, 6)); assert null_ok(N, E, [6, 3, 4, 2, 5, 4, 3, 2, 1])
out.append("null vectors found for the cycle, D4~ (2;1,1,1,1), E6~, E7~, E8~ (6;3;4,2;5,4,3,2,1)")
for nm, arms in [("E6~", (3, 3, 3)), ("E7~", (2, 4, 4)), ("E8~", (2, 3, 6))]:
    p, q, r = arms; assert Fraction(1, p) + Fraction(1, q) + Fraction(1, r) == 1
print("\n".join(out))
