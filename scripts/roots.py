"""Root systems from Cartan matrices / Dynkin diagrams (stdlib only)."""
from fractions import Fraction
import itertools, math

def cartan_simply_laced(n, edges):
    A = [[2 if i == j else 0 for j in range(n)] for i in range(n)]
    for i, j in edges: A[i][j] = A[j][i] = -1
    return A

def diagram(kind, n=None, arms=None):
    """Edges of A_n, D_n, E_n (n = 6,7,8) and T_{p,q,r} (arm lengths counting the centre)."""
    if kind == "A": return n, [(i, i + 1) for i in range(n - 1)]
    if kind == "D": return n, [(i, i + 1) for i in range(n - 2)] + [(n - 3, n - 1)]
    if kind == "E": return diagram("T", arms=(2, 3, n - 3))
    if kind == "T":
        p, q, r = arms; edges = []; nodes = 1; centre = 0
        for L in (p, q, r):
            prev = centre
            for _ in range(L - 1):
                edges.append((prev, nodes)); prev = nodes; nodes += 1
        return nodes, edges

def roots_from_cartan(A):
    """All roots, in simple-root coordinates, by reflecting the simple roots (works for finite types)."""
    n = len(A)
    simple = [tuple(1 if i == j else 0 for j in range(n)) for i in range(n)]
    def pair(v, i):  # <v, alpha_i^vee> = sum_j v_j A[j][i]
        return sum(v[j] * A[j][i] for j in range(n))
    R = set(simple); frontier = list(simple)
    while frontier:
        new = []
        for v in frontier:
            for i in range(n):
                w = list(v); w[i] -= pair(v, i); w = tuple(w)
                if w not in R:
                    R.add(w); new.append(w)
                    if len(R) > 20000: raise RuntimeError("infinite type")
        frontier = new
    return R

def det(M):
    M = [[Fraction(x) for x in row] for row in M]; n = len(M); d = Fraction(1)
    for c in range(n):
        p = next((r for r in range(c, n) if M[r][c] != 0), None)
        if p is None: return Fraction(0)
        if p != c: M[c], M[p] = M[p], M[c]; d = -d
        d *= M[c][c]
        for r in range(c + 1, n):
            f = M[r][c] / M[c][c]
            for k in range(c, n): M[r][k] -= f * M[c][k]
    return d

def positive_definite(A):
    return all(det([row[:k] for row in A[:k]]) > 0 for k in range(1, len(A) + 1))
