"""Build the book website (site/) from chapters/*.md. Stdlib only.

Markdown dialect (a small, strict subset):
  front matter between --- lines (number, slug, title, subtitle)
  ## Heading                      section heading
  **Mira:** text                  dialogue (Mira, Theo, Sam)
  ::: scene | compute | found | note <title> | hint <id> | figure <file> | widget <name>
  ...                             block body (Markdown)
  :::
  | a | b |  pipe tables;  1. / - lists;  $..$ and $$..$$ maths (KaTeX)
"""
import html, os, re, shutil, sys, glob, hashlib

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
CH, FIG, SITE = (os.path.join(ROOT, d) for d in ("chapters", "figures", "site"))
ASSETS = os.path.join(ROOT, "scripts", "site_assets")
BOOK = "Math Portraits"
BOOK_SUB = "A conversation from the icosahedron to E8"

OUTLINE = [  # the planned book; chapters not yet written appear as "forthcoming"
    (1, "The Platonic Solids", "sixty ways to leave a die exactly as you found it"),
    (2, "Surfaces", "the torus, the Möbius strip and the Klein bottle"),
    (3, "The Riemann Sphere", "where infinity is just another point"),
    (4, "The Mandelbrot Set", "infinite complexity from one rule"),
    (5, "Quaternions and the 3-Sphere", "rotations, one dimension up"),
    (6, "The Tesseract and Its Siblings", "the six regular solids of four dimensions"),
    (7, "Lattices and Root Systems", "packing oranges in any dimension"),
    (8, "E8", "the most exceptional object"),
]
ACCENT = {1: "indigo", 2: "teal", 3: "plum", 4: "coral", 5: "gold", 6: "sage", 7: "teal", 8: "coral"}
SPEAKERS = ("Mira", "Theo", "Sam", "Scooby")
KATEX = "https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/"

# ---------------------------------------------------------------- inline
def inline(s):
    maths = []
    def keep(m):
        maths.append(m.group(0)); return f"\x00{len(maths) - 1}\x00"
    s = re.sub(r"\$\$.+?\$\$|\$[^$\n]+?\$", keep, s, flags=re.S)
    s = html.escape(s, quote=False)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", s)
    s = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", lambda m: f'<a href="{m.group(2)}"' +
               (' class="hintlink"' if "hints.html" in m.group(2) else "") + f">{m.group(1)}</a>", s)
    s = s.replace(" -- ", " – ").replace("...", "…")
    return re.sub(r"\x00(\d+)\x00", lambda m: html.escape(maths[int(m.group(1))], quote=False), s)

def slugify(s):
    s = re.sub(r"<[^>]+>|\$[^$]*\$", "", s)
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")

# ---------------------------------------------------------------- blocks
class Ctx:
    def __init__(self, number):
        self.number, self.fig, self.sections = number, 0, []

def render_blocks(lines, ctx):
    out, i, para = [], 0, []
    def flush():
        if not para: return
        text = " ".join(x.strip() for x in para); para.clear()
        m = re.match(r"\*\*(%s):\*\*\s*(.*)" % "|".join(SPEAKERS), text)
        if m:
            who = m.group(1)
            out.append(f'<div class="d {who.lower()}"><span class="who">{who}</span><p>{inline(m.group(2))}</p></div>')
        elif text.startswith("$$") and text.endswith("$$"):
            out.append(f'<div class="display">{html.escape(text, quote=False)}</div>')
        else:
            out.append(f"<p>{inline(text)}</p>")
    while i < len(lines):
        ln = lines[i]
        if ln.startswith(":::"):
            flush()
            head = ln[3:].strip(); kind, _, arg = head.partition(" ")
            j = i + 1; body = []
            while j < len(lines) and lines[j].strip() != ":::":
                body.append(lines[j]); j += 1
            out.append(render_special(kind, arg.strip(), body, ctx)); i = j + 1; continue
        if ln.startswith("## "):
            flush(); title = ln[3:].strip(); sid = slugify(title)
            cls = "endsec" if title in ("Try it yourself", "Where this leads") else "part"
            if cls == "part": ctx.sections.append((sid, title))
            out.append(f'<h2 id="{sid}" class="{cls}">{inline(title)}</h2>'); i += 1; continue
        if ln.startswith("|"):
            flush(); rows = []
            while i < len(lines) and lines[i].startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")]); i += 1
            hdr, body = rows[0], [r for r in rows[1:] if not re.match(r"^:?-+:?$", r[0])]
            t = "<thead><tr>" + "".join(f"<th>{inline(c)}</th>" for c in hdr) + "</tr></thead><tbody>"
            t += "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in body)
            out.append(f'<div class="tablewrap"><table>{t}</tbody></table></div>'); continue
        m = re.match(r"^(\d+)\.\s+(.*)|^[-*]\s+(.*)", ln)
        if m:
            flush(); ordered = bool(m.group(1)); items = []
            while i < len(lines):
                m2 = re.match(r"^(\d+)\.\s+(.*)" if ordered else r"^[-*]\s+(.*)", lines[i])
                if m2: items.append(m2.group(2) if ordered else m2.group(1)); i += 1
                elif lines[i].startswith("   ") and items: items[-1] += " " + lines[i].strip(); i += 1
                else: break
            tag = "ol" if ordered else "ul"
            out.append(f"<{tag}>" + "".join(f"<li>{inline(x)}</li>" for x in items) + f"</{tag}>"); continue
        if not ln.strip(): flush()
        else: para.append(ln)
        i += 1
    flush()
    return "\n".join(out)

def render_special(kind, arg, body, ctx):
    inner = lambda: render_blocks(body, ctx)
    if kind == "scene":
        return f'<div class="scene">{inner()}</div>'
    if kind == "compute":
        return f'<div class="card compute"><div class="label">Compute</div>{inner()}</div>'
    if kind == "found":
        return f'<section class="found" id="what-we-found"><h2>What we found</h2>{inner()}</section>'
    if kind == "note":
        return f'<aside class="note"><b>{inline(arg)}</b>{inner()}</aside>'
    if kind == "hint":
        ch, num = arg[1:].split("-")
        return (f'<div class="hint" id="{arg}"><div class="hnum">{ch}.{num}</div><div>{inner()}'
                f'<a class="back" href="ch{int(ch):02d}.html#ex-{ch}-{num}">↩ back to the exercise</a></div></div>')
    if kind == "figure":
        ctx.fig += 1; n = f"{ctx.number}.{ctx.fig}"
        path = os.path.join(FIG, arg)
        if arg.endswith(".svg"):
            media = open(path).read()
        else:
            media = f'<img src="figures/{arg}" alt="Figure {n}" loading="lazy">'
        cap = " ".join(x.strip() for x in body)
        return (f'<figure id="fig-{n.replace(".", "-")}">{media}<figcaption><span class="fn">Figure {n}</span>'
                f"{inline(cap)}</figcaption></figure>")
    if kind == "widget":
        return open(os.path.join(ASSETS, "widgets", arg + ".html")).read()
    raise ValueError(kind)

# ---------------------------------------------------------------- pages
def parse(path):
    src = open(path).read()
    m = re.match(r"---\n(.*?)\n---\n", src, re.S)
    meta = dict(l.split(":", 1) for l in m.group(1).splitlines())
    meta = {k.strip(): v.strip() for k, v in meta.items()}
    return meta, src[m.end():].splitlines()

def asset(name):
    """Asset URL with a content hash, so browsers fetch the new file after each deploy."""
    h = hashlib.sha1(open(os.path.join(ASSETS, name), "rb").read()).hexdigest()[:8]
    return f"{name}?v={h}"

def page(title, body, accent="indigo", extra_head=""):
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,300..700;1,9..144,300..600&family=Newsreader:ital,opsz,wght@0,6..72,300..600;1,6..72,300..600&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{KATEX}katex.min.css">
<link rel="stylesheet" href="{asset('style.css')}">{extra_head}
<script>try{{var t=localStorage.getItem('theme');if(t)document.documentElement.dataset.theme=t}}catch(e){{}}</script>
</head><body style="--accent:var(--{accent})">
<div class="progress" id="progress"></div>
<header class="topbar"><a href="index.html" class="brand">{BOOK}</a>
<nav><a href="index.html#contents">Contents</a><button id="theme" aria-label="Toggle dark mode">◐</button></nav></header>
{body}
<script defer src="{KATEX}katex.min.js"></script>
<script defer src="{KATEX}contrib/auto-render.min.js"></script>
<script defer src="{asset('book.js')}"></script>
</body></html>"""

ORNAMENT = ('<svg class="ornament" viewBox="0 -4 84 20" aria-hidden="true"><path d="M0 6h30M54 6h30" stroke="currentColor"/>'
            '<rect x="37" y="1" width="10" height="10" transform="rotate(45 42 6)" fill="none" stroke="currentColor"/></svg>')
WORDS = ["", "One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight"]

def chapter_page(meta, lines, written):
    n = int(meta["number"]); ctx = Ctx(n)
    body = render_blocks(lines, ctx)
    def number_exercises(m):
        k = [0]
        def li(_):
            k[0] += 1
            return f'<li id="ex-{n}-{k[0]}" data-n="{n}.{k[0]}">'
        return m.group(1) + re.sub(r"<li>", li, m.group(2)) + m.group(3)
    # a margin note directly before a wide element would collide with it: keep it in the text column
    body = re.sub(r'<aside class="note">((?:(?!</aside>).)*</aside>)(\s*(?:<figure|<div class="widget"|<div class="tablewrap"))',
                  r'<aside class="note stay">\1\2', body, flags=re.S)
    body = re.sub(r'(<h2 id="try-it-yourself" class="endsec">.*?</h2>\s*<ol>)(.*?)(</ol>)', number_exercises, body, flags=re.S)
    toc = "".join(f'<li><a href="#{sid}">{inline(t)}</a></li>' for sid, t in ctx.sections)
    prev_ = next((c for c in reversed(written) if c[0] < n), None)
    next_ = next((c for c in written if c[0] > n), None)
    nav = '<nav class="chapnav">'
    nav += (f'<a class="prev" href="{prev_[1]}.html"><small>← Chapter {prev_[0]}</small>{prev_[2]}</a>' if prev_
            else '<a class="prev" href="index.html"><small>← Contents</small>Math Portraits</a>')
    nav += (f'<a class="next" href="{next_[1]}.html"><small>Chapter {next_[0]} →</small>{next_[2]}</a>' if next_
            else '<span class="next soon"><small>Next</small>coming soon</span>')
    nav += "</nav>"
    opener = f"""<header class="opener"><div class="num">{n}</div>
<div class="kicker">Chapter {WORDS[n]}</div><h1>{inline(meta['title'])}</h1>
<div class="sub">{inline(meta['subtitle'])}</div>{ORNAMENT}
<ol class="minitoc">{toc}<li><a href="#what-we-found">What we found</a></li><li><a href="#try-it-yourself">Try it yourself</a></li></ol></header>"""
    main = f'<main class="chapter"><article class="col">{opener}{body}</article>{nav}</main>'
    return page(f"{meta['title']} · {BOOK}", main, ACCENT.get(n, "indigo"))

def hints_page(meta, lines):
    ctx = Ctx(0); body = render_blocks(lines, ctx)
    main = (f'<main class="chapter"><article class="col"><header class="opener small"><div class="kicker">Back matter</div>'
            f'<h1>{meta["title"]}</h1><div class="sub">{meta["subtitle"]}</div>{ORNAMENT}</header>{body}</article></main>')
    return page(f"{meta['title']} · {BOOK}", main, "gold")

def index_page(written):
    have = {c[0]: c for c in written}
    items = []
    for n, t, sub in OUTLINE:
        if n in have:
            items.append(f'<li class="ch" style="--accent:var(--{ACCENT[n]})"><a href="{have[n][1]}.html">'
                         f'<span class="n">{n}</span><span class="t">{t}</span><span class="s">{sub}</span></a></li>')
        else:
            items.append(f'<li class="ch soon"><span><span class="n">{n}</span><span class="t">{t}</span>'
                         f'<span class="s">{sub} · <i>forthcoming</i></span></span></li>')
    back = '<li class="ch back"><a href="hints.html"><span class="n">✦</span><span class="t">Hints to the exercises</span><span class="s">a nudge, not a solution</span></a></li>'
    hero = open(os.path.join(FIG, "cover-sphere.svg")).read()
    main = f"""<main class="cover">
<div class="hero">{hero}</div>
<h1>{BOOK}</h1><p class="tag">{BOOK_SUB}</p>
<p class="blurb">Famous mathematical objects, each met in conversation and built from first principles,
from a twenty-sided die to the 240 roots of E8. Mira asks, Theo asks back, Sam objects, and Scooby sums it up.</p>
<section id="contents"><h2>Contents</h2><ol class="contents">{''.join(items)}{back}</ol></section>
<p class="colophon">Figures computed and drawn by the book's own code · set in Newsreader &amp; Fraunces</p>
</main>"""
    return page(BOOK, main, "indigo")

def build():
    os.makedirs(SITE, exist_ok=True)
    for f in ("style.css", "book.js"):
        shutil.copy(os.path.join(ASSETS, f), os.path.join(SITE, f))
    if os.path.isdir(os.path.join(SITE, "figures")): shutil.rmtree(os.path.join(SITE, "figures"))
    os.makedirs(os.path.join(SITE, "figures"))
    for f in glob.glob(os.path.join(FIG, "*.png")) + glob.glob(os.path.join(FIG, "*.jpg")):
        shutil.copy(f, os.path.join(SITE, "figures"))
    chapters = []
    for path in sorted(glob.glob(os.path.join(CH, "[0-9][0-9]-*.md"))):
        meta, lines = parse(path)
        if meta.get("number", "0") != "0": chapters.append((int(meta["number"]), meta["slug"], meta["title"], meta, lines))
    written = [(n, s, t) for n, s, t, _, _ in chapters]
    for n, slug, t, meta, lines in chapters:
        open(os.path.join(SITE, slug + ".html"), "w").write(chapter_page(meta, lines, written))
        print("built", slug)
    hp = os.path.join(CH, "hints.md")
    if os.path.exists(hp):
        open(os.path.join(SITE, "hints.html"), "w").write(hints_page(*parse(hp)))
    open(os.path.join(SITE, "index.html"), "w").write(index_page(written))
    print("built index, hints")

if __name__ == "__main__":
    build()
