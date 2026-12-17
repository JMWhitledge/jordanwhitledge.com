#!/usr/bin/env python3
"""Build the site page /asset-class-returns from the chart source in this folder.

Inputs (this folder):
  index.html    the chart, exactly as published on claude.ai (single source of truth)
  returns.json  the data, written by update_returns.py
Site chrome (head, nav, footer, site scripts) is taken from ../../long-view.html so the
page always matches the rest of the site.

Outputs (repo root):
  asset-class-returns.html
  data/asset-class-returns.json

Run from anywhere:  python3 _build/asset-class-returns/build_page.py
"""
import re, shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
SLUG = "asset-class-returns"
DATA_URL = f"/data/{SLUG}.json"

chart = (HERE / "index.html").read_text()
site = (ROOT / "long-view.html").read_text()


def between(text, start, end, inclusive=False):
    i = text.index(start)
    j = text.index(end, i + len(start))
    return text[i:j + len(end)] if inclusive else text[i + len(start):j]


# ---------- chart pieces
css = between(chart, "<style>", "</style>")
h1 = re.search(r'<h1>(.*?)</h1>', chart).group(1)
dek = re.search(r'<p class="dek">(.*?)</p>', chart, re.S).group(1)
main = between(chart, '<main class="page" id="page">', '<footer class="fine">')
fine = between(chart, '<footer class="fine">', '<div class="sign">')
js = between(chart, "<script>", "</script>")
assert "fetch('returns.json')" in js
js = js.replace("fetch('returns.json')", f"fetch('{DATA_URL}')")


def split_rules(block):
    """Split CSS into top-level (prelude, body) pairs; comments dropped."""
    block = re.sub(r"/\*.*?\*/", "", block, flags=re.S)
    out, depth, start, prelude = [], 0, 0, None
    for i, ch in enumerate(block):
        if ch == "{":
            if depth == 0:
                prelude, start = block[:i].rsplit("}", 1)[-1].strip(), i + 1
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth == 0:
                out.append((prelude, block[start:i]))
    return out


DROP = (".band", ".sig", ".page", "footer.fine", ".sign", "*", "body")


def scope(block):
    rules = []
    for prelude, body in split_rules(block):
        if prelude.startswith("@media"):
            inner = scope(body)
            if inner:
                rules.append(f"{prelude}{{{inner}}}")
            continue
        if prelude == ":root":
            rules.append(".acr{" + body.replace("color-scheme: light;", "").strip()
                         + ";color:var(--ink);font-family:var(--sans);font-size:13px}")
            continue
        sels = [s.strip() for s in prelude.split(",")]
        sels = [s for s in sels if not s.startswith(DROP)]
        if sels:
            rules.append(",".join(".acr " + s for s in sels) + "{" + body.strip() + "}")
    return "\n".join(rules)


chart_css = scope(css) + """
/* Site page: the chart sits in the site's 1,200px container, so use the compact grid at every desktop width */
@media (min-width:761px){.acr .quilt.wide{min-width:1060px}.acr .wide .cell{padding:4px 3px}.acr .wide .cell .n{font-size:8.5px}.acr .wide .cell .v{font-size:10px;letter-spacing:-.02em}.acr .wide .ch{font-size:10.5px}}
.acr section{padding:28px 0 30px}
.acr-hero{background:var(--navy-deep);padding:80px 40px 64px}
.acr-hero h1{font-family:var(--heading);font-weight:400;color:var(--white);font-size:clamp(2.1rem,4.4vw,3.2rem);line-height:1.12;max-width:18em;margin:6px 0 18px;text-wrap:balance}
.acr-hero p{color:rgba(255,255,255,0.82);font-size:1.12rem;line-height:1.6;max-width:40em;margin:0;text-wrap:balance}
.acr-hero p{margin-bottom:28px}
.acr-hero .btns{display:flex;flex-wrap:wrap;gap:14px}
.acr-hero p.acr-dl{font-size:0.85rem;color:rgba(255,255,255,0.62);margin:12px 0 0}
.acr-hero p.acr-dl a{color:var(--gold-light)}
.acr-body{padding:24px 40px 8px}
.acr-cta{padding:48px 40px 16px}
.acr-cta p{max-width:40em;line-height:1.65;margin:8px 0 20px}
.acr-fine{padding:8px 40px 80px}
.acr-fine p{font-size:0.85rem;line-height:1.65;color:var(--slate);max-width:62em;margin-top:10px}
.acr-fine strong{color:var(--charcoal);font-weight:600}
/* Laptops: the text column is too narrow for 25 columns, so only the grid widens into the side margins */
@media (min-width:761px) and (max-width:1279px){.acr .scroller{margin-left:-40px;margin-right:-40px}}
@media (max-width:760px){.acr-hero,.acr-body,.acr-cta,.acr-fine{padding-left:16px;padding-right:16px}}
"""

# ---------- site chrome from the Long View page
head = site[:site.index("<style>")]
head = re.sub(r"[ \t]*<!-- /?LV:\w+ -->\n?", "", head)   # the Long View's build markers belong to that page
title = "A Quarter Century of Winners and Losers | Jordan M. Whitledge"
desc = ("Eight asset classes and a simple 60/40 portfolio, ranked by calendar-year return over the last 25 years, "
        "with the cost of chasing last year's winner. A free, sourced chart by Jordan M. Whitledge.")
url = f"https://www.jordanwhitledge.com/{SLUG}"
for pat, val in [
    (r"<title>.*?</title>", f"<title>{title}</title>"),
    (r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{desc}">'),
    (r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{title}">'),
    (r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{desc}">'),
    (r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{url}">'),
    (r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{url}">'),
    (r'<meta property="og:image" content="[^"]*">', f'<meta property="og:image" content="https://www.jordanwhitledge.com/images/{SLUG}-social.jpg">'),
]:
    head, n = re.subn(pat, val.replace("\\", "\\\\"), head, count=1, flags=re.S)
    assert n == 1, pat
nav = between(site, '<body class="subpage">', "</nav>", inclusive=True)
footer = between(site, "<!-- FOOTER -->", '<script src="https://f.convertkit.com', inclusive=False)
footer = "<!-- FOOTER -->" + footer
# The Long View's own chart script sits between its markers at the end of the page; it belongs to that page only.
footer = re.sub(r"<!-- LV:JS -->.*?<!-- /LV:JS -->\s*", "", footer, flags=re.S)
assert "LV:" not in footer

page = f"""{head}<style>
{chart_css}
</style>
</head>
{nav}
<!-- ===================== ASSET CLASS RETURNS (built by _build/{SLUG}/build_page.py; edit the source there) ===================== -->
<section class="acr-hero">
  <div class="container">
    <div class="section-label reveal">Charts</div>
    <h1 class="reveal">{h1}</h1>
    <p class="reveal">{dek}</p>
    <div class="btns reveal">
      <a href="/downloads/{SLUG}.pdf" class="btn-primary" download>Download the poster (PDF) &rarr;</a>
    </div>
    <p class="acr-dl reveal">Free &middot; print-ready at poster size &middot; <a href="/downloads/{SLUG}.png" target="_blank" rel="noopener">full-size image</a></p>
  </div>
</section>
<div class="acr">
  <div class="acr-body"><div class="container">
{main}
  </div></div>
  <div class="tip" id="tip" hidden></div>
</div>
<section class="acr-cta">
  <div class="container">
    <h2 class="section-title reveal" style="font-size:clamp(1.6rem,2.6vw,2.1rem);">One evidence-based email a month.</h2>
    <p class="reveal">The Whitledge Brief covers investing, planning, and better financial decisions, with charts like this one.</p>
    <a href="/subscribe" class="btn-primary reveal">Subscribe to The Brief &rarr;</a>
  </div>
</section>
<section class="acr-fine">
  <div class="container">
{fine.strip()}
  </div>
</section>
{footer}<script>
{js}
</script>
</body>
</html>
"""
(ROOT / f"{SLUG}.html").write_text(page)
(ROOT / "data").mkdir(exist_ok=True)
shutil.copyfile(HERE / "returns.json", ROOT / "data" / f"{SLUG}.json")
print(f"Wrote {SLUG}.html and data/{SLUG}.json")
