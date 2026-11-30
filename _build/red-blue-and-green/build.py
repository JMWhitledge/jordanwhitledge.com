"""Build /the-brief/red-blue-and-green.html from the essay Markdown and the chart data.

Run from this folder:  python3 build.py
Writes ../../the-brief/red-blue-and-green.html and rbg-chart-1..4.svg (standalone copies for social use).
The page shell (head, nav, footer) is copied from the-cathedral-and-the-casino.html so the two posts stay identical.
"""
import html, re, sys
from charts import FIGS, esc, PAPER

SLUG = 'red-blue-and-green'
TITLE = 'Red, Blue, and Green'
DEK = 'The Conversation I Have Every Election Year'
DESCRIPTION = ('Letting politics drive your portfolio is a costly mistake under either party. '
               'What seven decades of stock returns under both parties show, and what should change after an election.')
CATEGORY = 'Investing Philosophy'
DATE_ISO = '2026-11-30'            # e.g. '2026-12-05'. None keeps the page in draft (noindex, "Draft" in the byline).
DATE_LABEL = 'November 2026'       # e.g. 'December 2026'
ISSUE = 'No. 2'

ROOT = '../..'
VARIANT = sys.argv[1] if len(sys.argv) > 1 else ''   # e.g. 'cut' builds red-blue-and-green-cut.md -> the-brief/red-blue-and-green-cut.html (comparison preview)
SRC = f'{SLUG}-{VARIANT}' if VARIANT else SLUG
shell = open(f'{ROOT}/the-brief/the-cathedral-and-the-casino.html').read()


def inline(s):
    s = esc(s, quote=False)
    s = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', s)
    s = re.sub(r'\*(.+?)\*', r'<em>\1</em>', s)
    s = s.replace("'", '&rsquo;')
    return s


COMPACT = {4}   # charts drawn narrow enough to fit a phone without sideways scrolling
EXTRA_NOTE = {3: 'The highest average rests on just six calendar years, too few to say whether Congress had anything to do with it. '}


def figure(k, num, extra=False):
    title, sub, leg, svg, cap = FIGS[k]
    leg = leg.replace('class="legend"', 'class="chart-legend"')
    label = 'For the curious' if extra else f'Chart {num}'
    if extra: cap = EXTRA_NOTE.get(k, '') + cap
    return (f'    <figure class="article-chart{" article-chart-extra" if extra else ""}">\n      <div class="chart-num">{label}</div>\n'
            f'      <h3>{esc(title)}</h3>\n      <p class="chart-sub">{esc(sub)}</p>\n'
            f'      {leg}<div class="chart-svg{" chart-svg-compact" if k in COMPACT else ""}">{svg}</div>\n'
            f'      <figcaption>{esc(cap)}</figcaption>\n    </figure>')


md = open(f'{SRC}.md').read()
blocks = [b.strip() for b in md.split('\n\n') if b.strip()][1:]   # drop the H1 line
parts, words, nfig = [], 0, 0
for b in blocks:
    if m := re.fullmatch(r'\{\{chart:(\d)\}\}', b):
        nfig += 1; parts.append(figure(int(m.group(1)), nfig))
    elif m := re.fullmatch(r'\{\{extra:(\d)\}\}', b):
        parts.append('    <hr>\n' + figure(int(m.group(1)), None, extra=True))
    elif m := re.fullmatch(r'\{\{placeholder:\s*(.+?)\}\}', b):
        parts.append(f'    <p class="draft-note">[{esc(m.group(1))}]</p>')
    elif re.match(r'^\d+\. ', b):
        items = [re.sub(r'^\d+\.\s+', '', ln) for ln in b.split('\n')]
        parts.append('    <ol>\n' + '\n'.join(f'      <li>{inline(x)}</li>' for x in items) + '\n    </ol>'); words += sum(len(x.split()) for x in items)
    elif b.startswith('## '):
        parts.append(f'    <h2>{inline(b[3:])}</h2>'); words += len(b[3:].split())
    else:
        parts.append(f'    <p>{inline(b)}</p>'); words += len(b.split())
mins = max(1, round(words / 230))
body = '\n'.join(parts)

url = f'https://www.jordanwhitledge.com/the-brief/{SLUG}'
full_title = f'{TITLE} | The Whitledge Brief'
d = esc(DESCRIPTION)

head, rest = shell.split('</head>', 1)
head = re.sub(r'<title>.*?</title>', f'<title>{esc(full_title)}</title>', head)
head = re.sub(r'<meta name="description" content=".*?">', f'<meta name="description" content="{d}">', head)
head = re.sub(r'<meta property="og:title" content=".*?">', f'<meta property="og:title" content="{esc(full_title)}">', head)
head = re.sub(r'<meta property="og:description" content=".*?">', f'<meta property="og:description" content="{d}">', head)
head = re.sub(r'(og:url" content=")[^"]*', rf'\g<1>{url}', head)
head = re.sub(r'(rel="canonical" href=")[^"]*', rf'\g<1>{url}', head)
head = head.replace('og/the-cathedral-and-the-casino.png', f'og/{SLUG}.png')
head = re.sub(r'(og:image:alt" content=")[^"]*', rf'\g<1>The Whitledge Brief, {ISSUE}: {TITLE}', head)
head = re.sub(r'"headline": ".*?"', f'"headline": "{TITLE}"', head)
head = re.sub(r'"description": ".*?"', f'"description": "{DESCRIPTION}"', head)
head = re.sub(r'"mainEntityOfPage": ".*?"', f'"mainEntityOfPage": "{url}"', head)
if DATE_ISO:
    head = re.sub(r'"date(Published|Modified)": ".*?"', rf'"date\1": "{DATE_ISO}"', head)
else:
    head = re.sub(r'\s*"date(Published|Modified)": ".*?",', '', head)
    head = head.replace('<meta name="viewport"', '<meta name="robots" content="noindex"><!-- draft: build.py removes this once DATE_ISO is set -->\n<meta name="viewport"', 1)

article = f'''<article class="article">
  <div class="article-eyebrow">{CATEGORY}</div>
  <h1>{esc(TITLE)}</h1>
  <p class="article-standfirst">{esc(DEK)}</p>
  <div class="article-meta">By Jordan M. Whitledge <span class="sep">&middot;</span> {DATE_LABEL} <span class="sep">&middot;</span> {mins} min read</div>
  <div class="article-rule"></div>

  <div class="article-body">
{body}
  </div>
'''
rest = re.sub(r'<article class="article">.*?(\n  <p class="article-disclaimer">)', lambda m: article + m.group(1), rest, flags=re.S)

out = f'{ROOT}/the-brief/{SRC}.html'
open(out, 'w').write(head + '</head>' + rest)
print(f'wrote {out}: {words} words, {mins} min read')

for k in FIGS:
    open(f'rbg-chart-{k}.svg', 'w').write(FIGS[k][3].replace('<svg ', f'<svg width="720" style="background:{PAPER}" ', 1))
