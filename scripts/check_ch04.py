"""Verify every number and claim stated in Chapter 4 (The Mandelbrot Set)."""
import cmath, math, random
random.seed(4); out = []

def orbit(c, n, z=0):
    zs = [z]
    for _ in range(n):
        z = z * z + c; zs.append(z)
        if abs(z) > 1e6: break
    return zs
def escapes(c, n=5000, z=0):
    for k in range(n):
        z = z * z + c
        if abs(z) > 2: return k + 1
    return None

# Real orbits quoted in the text
assert orbit(0, 5) == [0] * 6
assert orbit(-1, 6) == [0, -1, 0, -1, 0, -1, 0]
assert orbit(1, 4) == [0, 1, 2, 5, 26]
assert orbit(-2, 5) == [0, -2, 2, 2, 2, 2]
o = orbit(0.25, 20000); assert abs(o[-1] - 0.5) < 1e-3 and all(x < 0.5 for x in o)
assert escapes(0.26) is not None and escapes(0.3) is not None
assert escapes(-2.0001, 20000) is not None and escapes(-1.9999, 20000) is None
out.append(f"real slice: c=0.26 escapes after {escapes(0.26)} steps, c=0.3 after {escapes(0.3)}; c=-2.0001 escapes, c=-1.9999 doesn't")
# c = i: 0, i, -1+i, -i, -1+i, ...
o = orbit(1j, 6); assert o[1] == 1j and o[2] == -1 + 1j and o[3] == -1j and o[4] == -1 + 1j and o[5] == -1j
out.append("c = i: 0, i, -1+i, -i, -1+i, -i, ... (bounded)")
# escape lemma: |z|>2 and |z|>=|c| implies |z^2+c| > |z| and growth
for _ in range(20000):
    c = cmath.rect(random.uniform(0, 2), random.uniform(0, 6.3))
    z = cmath.rect(random.uniform(max(2, abs(c)) + 1e-9, 5), random.uniform(0, 6.3))
    w = z * z + c
    assert abs(w) >= abs(z) ** 2 - abs(c) - 1e-9 and abs(w) >= abs(z) * (abs(z) - 1) - 1e-9 and abs(w) > abs(z)
out.append("escape lemma |z^2+c| >= |z|(|z|-1) when |z|>2, |z|>=|c|: OK on random tests")
# |c| > 2 escapes
for _ in range(2000):
    c = cmath.rect(random.uniform(2.0001, 4), random.uniform(0, 6.3)); assert escapes(c, 200) is not None

# Main cardioid: c = lam/2 - lam^2/4, |lam|<1 has attracting fixed point lam/2 with multiplier lam
for _ in range(2000):
    lam = cmath.rect(random.uniform(0, .97), random.uniform(0, 6.3)); c = lam / 2 - lam * lam / 4
    zs = orbit(c, 4000); assert abs(zs[-1] - lam / 2) < 1e-6
assert abs((1 / 2 - 1 / 4) - 0.25) < 1e-15  # cusp at lam=1 gives c = 1/4
assert abs((-1 / 2 - 1 / 4) + 0.75) < 1e-15  # lam=-1 gives c = -3/4 (where the 2-bulb attaches)
out.append("main cardioid c = lam/2 - lam^2/4: cusp at 1/4, meets the 2-bulb at -3/4")
# Period-2 bulb: multiplier 4(c+1); disc |c+1| < 1/4
for _ in range(2000):
    c = -1 + cmath.rect(random.uniform(0, .245), random.uniform(0, 6.3))
    zs = orbit(c, 6000); a, b = zs[-1], zs[-2]
    assert abs(a - b) > 1e-6 and abs(orbit(c, 6002)[-1] - a) < 1e-6
    assert abs(a + b + 1) < 1e-6 and abs(a * b - (c + 1)) < 1e-6
out.append("2-cycle points satisfy z^2 + z + (c+1) = 0; multiplier 4(c+1); bulb |c+1| < 1/4")
# Period-3 centres: c^3 + 2c^2 + c + 1 = 0
def roots3():
    # Durand–Kerner
    r = [complex(.4, .9) ** k for k in range(3)]
    for _ in range(500):
        r = [x - (x**3 + 2*x**2 + x + 1) / math.prod(x - y for y in r if y is not x) for x in r]
    return sorted(r, key=lambda z: (z.real, z.imag))
R3 = roots3()
out.append("period-3 centres: " + ", ".join(f"{z.real:.4f}{z.imag:+.4f}i" for z in R3))
assert abs(R3[0] + 1.7549) < 1e-4 and abs(R3[1] - complex(-0.1226, -0.7449)) < 1e-4
for c in R3:
    zs = orbit(c, 3); assert abs(zs[3]) < 1e-9
# Bulb periods: bulb attached at lam = e^{2 pi i p/q} has period q. Test points just outside the cardioid.
def period_of(c, n=20000):
    zs = orbit(c, n)
    if abs(zs[-1]) > 2: return None
    z = zs[-1]
    for p in range(1, 40):
        if abs(orbit(c, p, z)[-1] - z) < 1e-6: return p
    return None
per = {}
for p, q in [(1, 2), (1, 3), (1, 4), (1, 5), (2, 5), (3, 8), (1, 6), (3, 7)]:
    lam = cmath.exp(2j * math.pi * p / q); c0 = lam / 2 - lam * lam / 4
    outward = c0 - (lam / 2 - lam * lam / 4) * 0  # placeholder
    # move a little outward, perpendicular to the cardioid: normal direction = d/dθ rotated
    th = 2 * math.pi * p / q; dc = (1j * lam / 2 - 1j * lam * lam / 2)
    nrm = -1j * dc / abs(dc)
    for s in (1e-3, 3e-3, 6e-3):
        got = period_of(c0 + s * nrm)
        if got: per[(p, q)] = got; break
out.append("bulb periods p/q -> " + ", ".join(f"{p}/{q}:{v}" for (p, q), v in per.items()))
assert all(v == q for (p, q), v in per.items()) and len(per) == 8
# a minibrot: real period-3 centre near -1.7549
assert period_of(-1.7549) == 3
# Cantor-dust Julia sets: c outside M, e.g. 0.3: orbit of 0 escapes
assert escapes(0.3 + 0j) is not None and escapes(-1 + 0j) is None and escapes(1j) is None
assert escapes(complex(-0.1226, 0.7449)) is None
# Julia gallery: c values in M are bounded, the "dust" one escapes
assert escapes(complex(-0.52, 0.57), 200000) is None and period_of(complex(-0.52, 0.57)) == 5
assert escapes(complex(0.35, 0.5)) == 20
# Infinity is a super-attracting fixed point: in w = 1/z the map is w -> w^2 / (1 + c w^2)
for _ in range(100):
    c = complex(random.uniform(-2, 2), random.uniform(-2, 2)); w = complex(random.uniform(-.1, .1), random.uniform(-.1, .1))
    z = 1 / w; assert abs(1 / (z * z + c) - w * w / (1 + c * w * w)) < 1e-9
out.append("at infinity (w = 1/z) the map is w -> w^2/(1 + c w^2): a super-attracting fixed point")
print("\n".join(out))
