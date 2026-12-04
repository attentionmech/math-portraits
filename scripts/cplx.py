"""Complex-plane helpers shared by Chapter 3 scripts: stereographic projection and Möbius maps."""
import cmath, math, itertools
PHI = (1 + 5 ** 0.5) / 2
EPS5 = cmath.exp(2j * math.pi / 5)
INF = complex("inf")

def to_plane(P):
    """Stereographic projection from the north pole (0,0,1) of the unit sphere onto the equatorial plane."""
    X, Y, Z = P
    if abs(1 - Z) < 1e-12: return INF
    return complex(X, Y) / (1 - Z)

def to_sphere(z):
    if z == INF or abs(z) > 1e12: return (0.0, 0.0, 1.0)
    r2 = abs(z) ** 2
    return (2 * z.real / (1 + r2), 2 * z.imag / (1 + r2), (r2 - 1) / (r2 + 1))

def mob(M, z):
    a, b, c, d = M
    if z == INF: return INF if abs(c) < 1e-14 else a / c
    den = c * z + d
    if abs(den) < 1e-14: return INF
    return (a * z + b) / den

def compose(M, N):
    """Matrix of 'first N, then M'."""
    a, b, c, d = M; e, f, g, h = N
    return (a * e + b * g, a * f + b * h, c * e + d * g, c * f + d * h)

def normalise(M):
    a, b, c, d = M; s = cmath.sqrt(a * d - b * c)
    return (a / s, b / s, c / s, d / s)

def through_three(z, w):
    """Möbius map sending z[0],z[1],z[2] to w[0],w[1],w[2] (all finite)."""
    def to_std(p):  # sends p0,p1,p2 to 0,1,inf
        p0, p1, p2 = p
        return (p1 - p2, -p0 * (p1 - p2), p1 - p0, -p2 * (p1 - p0))
    def inv(M):
        a, b, c, d = M; return (d, -b, -c, a)
    return normalise(compose(inv(to_std(w)), to_std(z)))

def klein_vertices():
    """Klein's coordinates for the icosahedron: 0, oo, eps^k (eps+eps^4), eps^k (eps^2+eps^3)."""
    vs = [0j, INF]
    for k in range(5):
        vs.append(EPS5 ** k * (EPS5 + EPS5 ** 4))
        vs.append(EPS5 ** k * (EPS5 ** 2 + EPS5 ** 3))
    return vs
