"""Tiny stdlib-only SVG toolkit shared by all figure scripts.

Colours are CSS variables with fallbacks, so figures look right both as
standalone files and when inlined into the themed (light/dark) book pages.
"""
import math, zlib

PALETTE = {
    "ink": "#1f2430", "paper": "#fbf8f1", "muted": "#8a8577", "faint": "#d9d3c4",
    "teal": "#2a7f87", "coral": "#d2603f", "gold": "#c3922a", "indigo": "#3d4a8f",
    "plum": "#8a4a7d", "sage": "#6f8f5a",
}

def c(name):
    if name not in PALETTE:
        return name  # raw CSS colour expression
    return f"var(--{name}, {PALETTE[name]})"

def shade(name, lam):
    """Mix a palette colour toward white (lit) or black (shadow). lam ~ cosine of light angle."""
    s = lam - 0.3
    if s >= 0:
        return f"color-mix(in srgb, {c(name)} {100 - min(60, s * 75):.0f}%, white)"
    return f"color-mix(in srgb, {c(name)} {100 - min(55, -s * 45):.0f}%, black)"

def fmt(x):
    return f"{x:.2f}".rstrip("0").rstrip(".")

class SVG:
    def __init__(self, w, h, title=""):
        self.w, self.h, self.title, self.parts = w, h, title, []
        self.classes = {}  # fill expression -> class name
    def add(self, s):
        self.parts.append(s); return self
    def line(self, x1, y1, x2, y2, stroke="ink", sw=1.5, dash=None, extra=""):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        return self.add(f'<line x1="{fmt(x1)}" y1="{fmt(y1)}" x2="{fmt(x2)}" y2="{fmt(y2)}" '
                        f'style="stroke:{c(stroke)}" stroke-width="{sw}"{d} stroke-linecap="round" {extra}/>')
    def poly(self, pts, fill=None, stroke="ink", sw=1.5, opacity=1, dash=None, closed=True, join="round"):
        tag = "polygon" if closed else "polyline"
        p = " ".join(f"{fmt(x)},{fmt(y)}" for x, y in pts)
        f = c(fill) if fill else "none"
        s = c(stroke) if stroke else "none"
        d = f' stroke-dasharray="{dash}"' if dash else ""
        return self.add(f'<{tag} points="{p}" style="fill:{f};stroke:{s}" stroke-width="{sw}" '
                        f'fill-opacity="{opacity}" stroke-linejoin="{join}"{d}/>')
    def circle(self, x, y, r, fill="ink", stroke=None, sw=1):
        s = f"stroke:{c(stroke)}" if stroke else "stroke:none"
        return self.add(f'<circle cx="{fmt(x)}" cy="{fmt(y)}" r="{fmt(r)}" style="fill:{c(fill) if fill else "none"};{s}" stroke-width="{sw}"/>')
    def path(self, d, fill=None, stroke="ink", sw=1.5, opacity=1, extra=""):
        f = c(fill) if fill else "none"
        s = c(stroke) if stroke else "none"
        return self.add(f'<path d="{d}" style="fill:{f};stroke:{s}" stroke-width="{sw}" fill-opacity="{opacity}" '
                        f'stroke-linecap="round" stroke-linejoin="round" {extra}/>')
    def text(self, x, y, s, size=13, fill="ink", anchor="middle", italic=False, weight=400, cls="t"):
        st = "font-style:italic;" if italic else ""
        return self.add(f'<text x="{fmt(x)}" y="{fmt(y)}" class="{cls}" font-size="{size}" text-anchor="{anchor}" '
                        f'style="fill:{c(fill)};{st}font-weight:{weight}">{s}</text>')
    def render(self):
        defs = ('<defs><marker id="arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" '
                'orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" style="fill:var(--ink,#1f2430)"/></marker></defs>')
        style = ('<style>.t{font-family:"Newsreader","Iowan Old Style","Palatino",Georgia,serif}'
                 '.lab{font-family:"Inter","Helvetica Neue",Arial,sans-serif;letter-spacing:.04em}'
                 + "".join(f".{k}{{fill:{v};stroke:{v}}}" for v, k in self.classes.items()) + '</style>')
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" role="img" '
                f'aria-label="{self.title}">{style}{defs}' + "".join(self.parts) + "</svg>")
    def cls_fill(self, expr):
        if expr not in self.classes:
            self.classes[expr] = f"k{zlib.crc32(self.title.encode()) % 99991}-{len(self.classes)}"
        return self.classes[expr]
    def save(self, path):
        with open(path, "w") as f:
            f.write(self.render())

def arc_path(cx, cy, r, a0, a1):
    """SVG arc from angle a0 to a1 (degrees, counter-clockwise in math sense; y flipped)."""
    x0, y0 = cx + r*math.cos(math.radians(a0)), cy - r*math.sin(math.radians(a0))
    x1, y1 = cx + r*math.cos(math.radians(a1)), cy - r*math.sin(math.radians(a1))
    large = 1 if (a1 - a0) % 360 > 180 else 0
    return f"M{fmt(x0)},{fmt(y0)} A{fmt(r)},{fmt(r)} 0 {large} 0 {fmt(x1)},{fmt(y1)}"
