"""E8: roots, simple roots, Coxeter-plane projections (stdlib only)."""
import itertools, math, cmath
PHI = (1 + 5 ** 0.5) / 2

def dot(a, b): return sum(x * y for x, y in zip(a, b))

def roots():
    R = []
    for i, j in itertools.combinations(range(8), 2):
        for si in (1, -1):
            for sj in (1, -1):
                v = [0.0] * 8; v[i] = float(si); v[j] = float(sj); R.append(tuple(v))
    for signs in itertools.product((1, -1), repeat=8):
        if signs.count(-1) % 2 == 0: R.append(tuple(s / 2 for s in signs))
    return R

# A standard choice of simple roots (Bourbaki-style), forming the E8 diagram.
SIMPLE = [
    (0.5, -0.5, -0.5, -0.5, -0.5, -0.5, -0.5, 0.5),
    (1, 1, 0, 0, 0, 0, 0, 0),
    (-1, 1, 0, 0, 0, 0, 0, 0),
    (0, -1, 1, 0, 0, 0, 0, 0),
    (0, 0, -1, 1, 0, 0, 0, 0),
    (0, 0, 0, -1, 1, 0, 0, 0),
    (0, 0, 0, 0, -1, 1, 0, 0),
    (0, 0, 0, 0, 0, -1, 1, 0),
]

def reflect(r, v):
    k = 2 * dot(r, v) / dot(r, r); return tuple(x - k * y for x, y in zip(v, r))

def coxeter(v, simple=SIMPLE):
    for r in reversed(simple): v = reflect(r, v)
    return v

def eigenplane(m, h=30, seed=(0.31, -0.57, 0.83, 0.12, 0.44, -0.29, 0.71, -0.38), simple=SIMPLE):
    """Orthonormal basis of the plane on which the Coxeter element rotates by 2πm/h."""
    w = cmath.exp(2j * math.pi * m / h); acc = [0j] * 8; v = tuple(seed)
    for j in range(h):
        acc = [a + w ** (-j) * c for a, c in zip(acc, v)]; v = coxeter(v, simple)
    re = [a.real for a in acc]; im = [a.imag for a in acc]
    n = math.sqrt(dot(re, re)); e1 = [x / n for x in re]
    im = [b - dot(im, e1) * a for a, b in zip(e1, im)]; n = math.sqrt(dot(im, im)); e2 = [x / n for x in im]
    return e1, e2
