#!/usr/bin/env python3
"""Build the site page /sp500-returns from the chart source in this folder.

Inputs (this folder):
  index.html    the chart, exactly as on claude.ai (single source of truth)
  returns.json  the data (S&P 500 calendar-year total returns, Damodaran)
Site chrome (head, nav, footer, site scripts) is taken from ../../long-view.html so the
page always matches the rest of the site.

Outputs (repo root):
  sp500-returns.html
  data/sp500-returns.json

Run from anywhere:  python3 _build/sp500-returns/build_page.py
"""
import re, shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
SLUG = "sp500-returns"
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


# The site supplies the page frame, header band and letterhead (in the nav), so these chart rules are dropped.
DROP = (".band", ".sig", ".eyebrow", ".dek", ".page", "footer.fine", ".sign", "*", "body", "html")


def scope(block):
    rules = []
    for prelude, body in split_rules(block):
        if prelude.startswith("@media"):
            inner = scope(body)
            if inner:
                rules.append(f"{prelude}{{{inner}}}")
            continue
        if prelude == ":root":
            body = re.sub(r"color-scheme:\s*light;", "", body).strip()
            rules.append(".spx{" + body + ";color:var(--ink);font-family:var(--sans);font-size:15px;line-height:1.55}")
            continue
        sels = [s.strip() for s in prelude.split(",")]
        sels = [s for s in sels if not s.startswith(DROP)]
        if sels:
            rules.append(",".join(".spx " + s for s in sels) + "{" + body.strip() + "}")
    return "\n".join(rules)


chart_css = scope(css) + """
.spx *{box-sizing:border-box;min-width:0}
.spx section{padding:28px 0 30px}
.spx .tip{font-family:var(--sans)}
.spx-hero{background:var(--navy-deep);padding:80px 40px 64px}
.spx-hero h1{font-family:var(--heading);font-weight:400;color:var(--white);font-size:clamp(2.1rem,4.4vw,3.2rem);line-height:1.12;max-width:18em;margin:0 0 18px;text-wrap:balance}
.spx-hero p{color:rgba(255,255,255,0.82);font-size:1.12rem;line-height:1.6;max-width:40em;margin:0;text-wrap:balance}
.spx-body{padding:8px 40px 8px}
.spx-cta{padding:48px 40px 16px}
.spx-cta p{max-width:40em;line-height:1.65;margin:8px 0 20px}
.spx-fine{padding:8px 40px 80px}
.spx-fine p{font-size:0.85rem;line-height:1.65;color:var(--slate);max-width:62em;margin-top:10px}
.spx-fine strong{color:var(--charcoal);font-weight:600}
@media (max-width:760px){.spx-hero,.spx-body,.spx-cta,.spx-fine{padding-left:16px;padding-right:16px}}
"""

# ---------- site chrome from the Long View page
head = site[:site.index("<style>")]
head = re.sub(r"[ \t]*<!-- /?LV:\w+ -->\n?", "", head)   # the Long View's build markers belong to that page
title = "Stocks Rose in Nearly Three of Every Four Years | Jordan M. Whitledge"
desc = ("Every calendar year of the S&P 500 since 1928, placed by its return: how often stocks rose, "
        "the average up year and down year, and what followed a down year. A free, sourced chart by Jordan M. Whitledge.")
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
    head, n = re.subn(pat, val.replace("&", "&amp;").replace("\\", "\\\\"), head, count=1, flags=re.S)
    assert n == 1, pat
nav = between(site, '<body class="subpage">', "</nav>", inclusive=True)
footer = "<!-- FOOTER -->" + between(site, "<!-- FOOTER -->", '<script src="https://f.convertkit.com')
# The Long View's own chart script sits between its markers at the end of the page; it belongs to that page only.
footer = re.sub(r"<!-- LV:JS -->.*?<!-- /LV:JS -->\s*", "", footer, flags=re.S)
assert "LV:" not in footer

page = f"""{head}<style>
{chart_css}
</style>
</head>
{nav}
<!-- ===================== S&P 500 RETURNS BY YEAR (built by _build/{SLUG}/build_page.py; edit the source there) ===================== -->
<section class="spx-hero">
  <div class="container">
    <h1 class="reveal">{h1}</h1>
    <p class="reveal">{dek}</p>
  </div>
</section>
<div class="spx">
  <div class="spx-body"><div class="container">
{main}
  </div></div>
  <div class="tip" id="tip" hidden></div>
</div>
<section class="spx-cta">
  <div class="container">
    <h2 class="section-title reveal" style="font-size:clamp(1.6rem,2.6vw,2.1rem);">One evidence-based email a month.</h2>
    <p class="reveal">The Whitledge Brief covers investing, planning, and better financial decisions, with charts like this one.</p>
    <a href="/subscribe" class="btn-primary reveal">Subscribe to The Brief &rarr;</a>
  </div>
</section>
<section class="spx-fine">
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
