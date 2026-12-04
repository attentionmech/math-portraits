"""Quaternions (stdlib only), shared by Chapter 5 and later scripts."""
import math, itertools
PHI = (1 + 5 ** 0.5) / 2

def qmul(p, q):
    a1, b1, c1, d1 = p; a2, b2, c2, d2 = q
    return (a1*a2 - b1*b2 - c1*c2 - d1*d2,
            a1*b2 + b1*a2 + c1*d2 - d1*c2,
            a1*c2 - b1*d2 + c1*a2 + d1*b2,
            a1*d2 + b1*c2 - c1*b2 + d1*a2)
def qconj(q): return (q[0], -q[1], -q[2], -q[3])
def qnorm(q): return math.sqrt(sum(x * x for x in q))
def qkey(q, nd=6): return tuple(round(x, nd) + 0.0 for x in q)
ONE, I, J, K = (1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)

def rotate(q, v):
    """Rotate the 3-vector v by the unit quaternion q: v -> q v q̄."""
    r = qmul(qmul(q, (0, *v)), qconj(q)); return r[1:]

def from_axis_angle(u, theta):
    n = math.sqrt(sum(x * x for x in u)); s = math.sin(theta / 2)
    return (math.cos(theta / 2), *(x / n * s for x in u))

def even_perms4():
    out = []
    for p in itertools.permutations(range(4)):
        inv = sum(1 for i in range(4) for j in range(i + 1, 4) if p[i] > p[j])
        if inv % 2 == 0: out.append(p)
    return out

def binary_icosahedral():
    """The 120 unit icosians: the 24 Hurwitz units and the 96 even permutations of ½(0, ±1, ±1/φ, ±φ)."""
    G = {}
    def add(v): G[qkey(v)] = tuple(float(x) for x in v)
    for i in range(4):
        for s in (1, -1):
            v = [0, 0, 0, 0]; v[i] = s; add(v)
    for signs in itertools.product((1, -1), repeat=4):
        add([s / 2 for s in signs])
    base = (0, 1, 1 / PHI, PHI)
    for p in even_perms4():
        for signs in itertools.product((1, -1), repeat=3):
            v = [0, 0, 0, 0]
            vals = [0, signs[0] * 1, signs[1] / PHI, signs[2] * PHI]
            for pos, val in zip(p, vals): v[pos] = val / 2
            add(v)
    return list(G.values())
