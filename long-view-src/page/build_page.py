"""Rebuild the interactive charts on /long-view.

Splices page/lv.css, page/lv_body.html and page/lv.js (with data/out.json)
into ../../long-view.html between LV markers. The site chrome (head, nav,
subscribe form, disclosures, footer) stays as it is in long-view.html.

Run from anywhere:  python3 long-view-src/page/build_page.py
"""
import json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.dirname(HERE)
PAGE = os.path.join(os.path.dirname(SRC), 'long-view.html')

def read(name):
    return open(os.path.join(HERE, name), encoding='utf-8').read().strip()

raw = json.load(open(os.path.join(SRC, 'data', 'out.json')))
# Bull/bear paths are daily closes; weekly points are plenty at screen size.
# Keep each cycle's first, last and extreme points so peaks and troughs are exact.
for c in raw['cycles']:
    path = c['path']
    ext = max(range(len(path)), key=lambda i: path[i][1]) if c['kind'] == 'bull' else min(range(len(path)), key=lambda i: path[i][1])
    keep = sorted(set(range(0, len(path), 5)) | {0, len(path) - 1, ext})
    c['path'] = [[round(path[i][0], 3), round(path[i][1], 4)] for i in keep]
data = json.dumps(raw, separators=(',', ':'))
parts = {
    'CSS': read('lv.css'),
    'BODY': read('lv_body.html'),
    'JS': read('lv.js').replace('/*DATA*/', data),
}
html = open(PAGE, encoding='utf-8').read()
for key, content in parts.items():
    pat = re.compile(r'(<!-- LV:%s -->\n).*?(<!-- /LV:%s -->)' % (key, key), re.S)
    if not pat.search(html):
        raise SystemExit('marker LV:%s missing in long-view.html' % key)
    html = pat.sub(lambda m: m.group(1) + content + '\n' + m.group(2), html)

# Guard the approved copy: the headline facts must still be on the page.
for phrase in ['Stocks earned 10.0% a year. Treasury bills, 3.3%.',
               'No 20-year stretch in stocks has lost money, even after inflation.',
               'The median bear market lasted 14 months.',
               'At a CAPE of 44, the next decade returned',
               'Treasury bills kept up with inflation, and little more.',
               'For educational purposes only.']:
    assert phrase in html, phrase
open(PAGE, 'w', encoding='utf-8').write(html)
print('wrote', PAGE, len(html), 'bytes')
