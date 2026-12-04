"""All figures for Chapter 4 (The Mandelbrot Set)."""
import cmath, math, os, sys, subprocess, tempfile
sys.path.insert(0, os.path.dirname(__file__))
from svgkit import SVG, shade, fmt, c as cvar
from PIL import Image

HERE = os.path.dirname(__file__); OUT = os.path.join(HERE, "..", "figures")
def raster(name, W, H, mode, cx, cy, hw, maxi, c=(0, 0), ss=2, norm=70):
    tmp = os.path.join(tempfile.gettempdir(), name + ".ppm")
    subprocess.run(["node", os.path.join(HERE, "raster_ch04.js"), tmp, str(W * ss), str(H * ss), mode,
                    repr(cx), repr(cy), repr(hw), str(maxi), repr(c[0]), repr(c[1]), str(norm)], check=True)
    Image.open(tmp).resize((W, H), Image.LANCZOS).save(os.path.join(OUT, name + ".png"), optimize=True)
    os.remove(tmp)
    return f"figures/{name}.png"

def img(svg, href, x, y, w, h):
    svg.add(f'<image href="{href}" x="{x}" y="{y}" width="{w}" height="{h}" preserveAspectRatio="none"/>')

# 4.1 bifurcation diagram above the Mandelbrot set's real slice
def fig_bif():
    W = 900; c0, c1 = -2.05, 0.45; cx = (c0 + c1) / 2; hw = (c1 - c0) / 2
    a = raster("ch04-bif-top", W, 300, "bif", cx, 0.0, hw, 1200)
    b = raster("ch04-bif-bottom", W, 300, "mandel", cx, 0.0, hw, 400)
    svg = SVG(W, 660, "The bifurcation diagram above the Mandelbrot set")
    img(svg, a, 0, 0, W, 300); img(svg, b, 0, 330, W, 300)
    X = lambda c: (c - c0) / (c1 - c0) * W
    for c, lab in [(-2, "−2"), (-1.75, "−1.75"), (-1.25, "−1.25"), (-0.75, "−3/4"), (0, "0"), (0.25, "1/4")]:
        svg.line(X(c), 296, X(c), 334, stroke="muted", sw=1, dash="2 3")
        svg.text(X(c), 318, lab, size=12, fill="ink", cls="lab")
    svg.text(10, 22, "where the orbit of 0 settles (vertical: −2 to 2), for real c", size=12, fill="muted", anchor="start", cls="lab")
    svg.text(10, 352, "the Mandelbrot set, same horizontal scale", size=12, fill="paper", anchor="start", cls="lab")
    svg.save(os.path.join(OUT, "ch04-bifurcation.svg"))

# 4.2 orbits of 0 for a few values of c
def orbit(c, n):
    z = 0; zs = [0]
    for _ in range(n):
        z = z * z + c; zs.append(z)
        if abs(z) > 4: break
    return zs
def fig_orbits():
    cases = [(complex(-0.2, 0.45), "spirals into a fixed point", "teal"),
             (complex(-1.05, 0.12), "settles into a 2-cycle", "indigo"),
             (complex(-0.12, 0.75), "settles into a 3-cycle", "plum"),
             (complex(0.36, 0.1), "escapes to ∞", "coral")]
    svg = SVG(940, 290, "Orbits of 0 under z ↦ z² + c")
    for k, (c, lab, col) in enumerate(cases):
        cx, cy, s = 117 + 235 * k, 128, 62
        svg.add(f'<circle cx="{cx}" cy="{cy}" r="{2 * s}" style="fill:none;stroke:{cvar("faint")}" stroke-dasharray="3 4"/>')
        svg.line(cx - 1.9 * s, cy, cx + 1.9 * s, cy, stroke="faint", sw=1); svg.line(cx, cy - 1.9 * s, cx, cy + 1.9 * s, stroke="faint", sw=1)
        zs = orbit(c, 60 if k < 3 else 12)
        pts = [(cx + s * z.real, cy - s * z.imag) for z in zs]
        clip = [(x, y) for x, y in pts]
        svg.parts.append(f'<clipPath id="oc{k}"><circle cx="{cx}" cy="{cy}" r="{2.05 * s}"/></clipPath>')
        svg.add(f'<g clip-path="url(#oc{k})">')
        svg.poly(clip, stroke=col, sw=1.2, closed=False, opacity=1)
        for i, (x, y) in enumerate(clip):
            svg.circle(x, y, 3.2 if i < 8 else 2.2, fill=col)
        svg.add('</g>')
        svg.circle(cx, cy, 4, fill="ink")
        svg.text(cx, 266, lab, size=12.5, fill="muted", cls="lab")
        svg.text(cx, 247, f"c = {c.real:g} {'+' if c.imag >= 0 else '−'} {abs(c.imag):g}i".replace("-", "−"), size=15, italic=True)
    svg.save(os.path.join(OUT, "ch04-orbits.svg"))

# 4.3 the whole set
def fig_full():
    raster("ch04-mandelbrot", 1000, 800, "mandel", -0.65, 0.0, 1.55, 600, ss=2)

# 4.4 anatomy: cardioid, 2-bulb, labelled bulbs
def fig_anatomy():
    W, H = 900, 640; cx, cy, hw = -0.55, 0.0, 1.45
    href = raster("ch04-anatomy-bg", W, H, "mandel", cx, cy, hw, 500)
    svg = SVG(W, H, "Anatomy of the Mandelbrot set")
    img(svg, href, 0, 0, W, H)
    s = W / (2 * hw); P = lambda z: (W / 2 + (z.real - cx) * s, H / 2 - (z.imag - cy) * s)
    card = [P(cmath.exp(1j * t) / 2 - cmath.exp(2j * t) / 4) for t in [2 * math.pi * k / 400 for k in range(401)]]
    svg.poly(card, stroke="paper", sw=2.2, closed=False)
    bulb2 = [P(-1 + 0.25 * cmath.exp(2j * math.pi * k / 200)) for k in range(201)]
    svg.poly(bulb2, stroke="paper", sw=2.2, closed=False)
    labels = [((1, 2), "2"), ((1, 3), "3"), ((2, 3), "3"), ((1, 4), "4"), ((3, 4), "4"), ((1, 5), "5"), ((2, 5), "5"), ((3, 5), "5"), ((4, 5), "5")]
    for (p, q), lab in labels:
        lam = cmath.exp(2j * math.pi * p / q); c0 = lam / 2 - lam * lam / 4
        dc = (1j * lam / 2 - 1j * lam * lam / 2); out = -1j * dc / abs(dc)
        r = {2: .25, 3: .095, 4: .045, 5: .028}[q]
        centre = c0 + out * r
        tip = c0 + out * (2 * r + 0.07 + (0.06 if q >= 4 else 0))
        x0, y0 = P(centre); x1, y1 = P(tip)
        svg.line(x0, y0, x1, y1, stroke="paper", sw=1)
        svg.circle(x1, y1, 11, fill="paper", stroke="ink", sw=1)
        svg.text(x1, y1 + 4.5, lab, size=13, weight=600)
    svg.text(P(complex(-0.1, -0.05))[0], P(complex(-0.1, -0.05))[1], "main cardioid", size=15, fill="paper", italic=True)
    svg.text(P(complex(-0.22, -0.18))[0], P(complex(-0.22, -0.18))[1], "period 1", size=12, fill="paper", cls="lab")
    mx, my = P(complex(-1.7549, 0)); svg.circle(mx, my - 2, 16, fill=None, stroke="gold", sw=1.6)
    svg.text(mx, my - 26, "a mini-copy", size=12.5, fill="paper", cls="lab")
    svg.save(os.path.join(OUT, "ch04-anatomy.svg"))

# 4.5 Julia gallery
def fig_julia():
    cases = [((0, 0), "c = 0", "a disc"), ((-1, 0), "c = −1", "the 'basilica'"),
             ((-0.1226, 0.7449), "c ≈ −0.123 + 0.745i", "the 'rabbit'"), ((0, 1), "c = i", "a dendrite"),
             ((-0.52, 0.57), "c = −0.52 + 0.57i", "inside a period-5 bulb"), ((0.35, 0.5), "c = 0.35 + 0.5i", "just outside M: dust")]
    svg = SVG(930, 700, "Six Julia sets")
    for k, (c, t1, t2) in enumerate(cases):
        col, row = k % 3, k // 3
        x, y = 15 + 305 * col, 10 + 345 * row
        href = raster(f"ch04-julia-{k}", 290, 290, "julia", 0, 0, 1.75, 400, c=c)
        img(svg, href, x, y, 290, 290)
        svg.text(x + 145, y + 314, t1, size=15, italic=True)
        svg.text(x + 145, y + 333, t2, size=12, fill="muted", cls="lab")
    svg.save(os.path.join(OUT, "ch04-julia-gallery.svg"))

# 4.6 zoom sequence into seahorse valley
def fig_zoom():
    target = complex(-0.743643887, 0.131825904)
    widths = [1.5, 0.12, 0.012, 0.0012]
    svg = SVG(940, 270, "Zooming into the boundary")
    for k, hw in enumerate(widths):
        c0 = complex(-0.6, 0) if k == 0 else target
        href = raster(f"ch04-zoom-{k}", 220, 220, "mandel", c0.real, c0.imag, hw, 600 + 1500 * k, norm=70 + 110 * k)
        x = 10 + 235 * k
        img(svg, href, x, 8, 220, 220)
        svg.add(f'<rect x="{x}" y="8" width="220" height="220" style="fill:none;stroke:{cvar("faint")}"/>')
        if k < 3:
            nxt = widths[k + 1]; s = 220 / (2 * hw)
            bx = x + 110 + (target.real - c0.real) * s - nxt * s; by = 8 + 110 - (target.imag - c0.imag) * s - nxt * s
            svg.add(f'<rect x="{fmt(bx)}" y="{fmt(by)}" width="{fmt(2 * nxt * s)}" height="{fmt(2 * nxt * s)}" style="fill:none;stroke:{cvar("paper")}" stroke-width="1.5"/>')
            svg.line(bx + 2 * nxt * s, by, x + 235, 8, stroke="muted", sw=.8, dash="2 3")
            svg.line(bx + 2 * nxt * s, by + 2 * nxt * s, x + 235, 228, stroke="muted", sw=.8, dash="2 3")
        svg.text(x + 110, 252, ["the whole set", "×12.5", "×125", "×1250"][k], size=13, fill="muted", cls="lab")
    svg.save(os.path.join(OUT, "ch04-zoom.svg"))

for fn in [fig_bif, fig_orbits, fig_full, fig_anatomy, fig_julia, fig_zoom]:
    fn(); print("ok", fn.__name__)
