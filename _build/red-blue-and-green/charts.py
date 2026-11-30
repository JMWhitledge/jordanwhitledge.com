"""Chart builder for "Red, Blue, and Green". Imported by build.py.
Data: annual U.S. large-cap total returns and 3-month T-bill returns, Aswath Damodaran (NYU Stern, histretSP),
1928-2025. Party coding and drawdowns come from source-chart-data.svg <metadata>; T-bills from calc.json."""
import json, math, re, html
meta = json.loads(html.unescape(re.search(r'<metadata>(.*)</metadata>', open('source-chart-data.svg').read()).group(1)))
# Damodaran's current histretSP.xls (checked 2026-11-29) reports 2025 at 17.72%; the transcribed series had 17.78%.
for r in meta['annual_stock_data']:
    if r[0] == 2025: r[3] = 0.1772
for g in meta['congress_year_groups']:
    g['returns'] = [[y, 0.1772 if y == 2025 else v] for y, v in g['returns']]
rows = meta['annual_stock_data']
tb = {int(k): v for k, v in json.load(open('calc.json'))['tb'].items()}
groups = meta['congress_year_groups']

# site tokens (from jordanwhitledge.com :root)
PAPER, CHAR, SLATE, NAVY, GOLD = '#F8F3EA', '#46403A', '#6F675C', '#1B2A4A', '#B5823F'
GRID, GRID2 = '#E4DBCB', '#ECE2CE'
BLUE, RED, GREEN = '#1A5FC4', '#D23B2A', '#1E9E4F'   # brighter set; >=3:1 on #FBF8F2, separation checked for deut/prot/trit
PC = {'D': BLUE, 'R': RED}
PNAME = {'D': 'Democratic', 'R': 'Republican'}
SANS = "'Source Sans 3', -apple-system, sans-serif"
esc = html.escape

def money(v):
    if v >= 1e6: return f'${v/1e6:.2f} million'
    if v >= 1e4: return f'${round(v, -3):,.0f}'
    return f'${round(v, -2):,.0f}' if v >= 1000 else f'${v:,.0f}'

class S:
    def __init__(self, w, h, label):
        self.w, self.h, self.p = w, h, []
        self.label = label
    def t(self, x, y, s, size=13, fill=SLATE, anchor='start', weight=400, extra=''):
        self.p.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" font-weight="{weight}"{extra}>{esc(s)}</text>')
    def l(self, x1, y1, x2, y2, c=GRID, w=1):
        self.p.append(f'<path d="M{x1:.1f},{y1:.1f}L{x2:.1f},{y2:.1f}" stroke="{c}" stroke-width="{w}" fill="none"/>')
    def raw(self, s): self.p.append(s)
    def out(self):
        return (f'<svg viewBox="0 0 {self.w} {self.h}" role="img" aria-label="{esc(self.label)}" '
                f'font-family="{SANS}" xmlns="http://www.w3.org/2000/svg">' + ''.join(self.p) + '</svg>')

n = len(rows)
stay, donly, ronly = [100.0], [100.0], [100.0]
for y, pres, party, r, v in rows:
    stay.append(stay[-1] * (1 + r))
    donly.append(donly[-1] * (1 + (r if party == 'D' else tb[y])))
    ronly.append(ronly[-1] * (1 + (r if party == 'R' else tb[y])))
cagr = lambda a: (a[-1] / a[0]) ** (1 / n) - 1

def log_frame(s, x0, x1, top, bottom):
    px = lambda i: x0 + (x1 - x0) * i / n
    py = lambda v: bottom - (bottom - top) * (math.log10(v) - 1) / 6
    for k, lab in [(1, '$10'), (2, '$100'), (3, '$1,000'), (4, '$10,000'), (5, '$100,000'), (6, '$1M'), (7, '$10M')]:
        yy = py(10 ** k); s.l(x0, yy, x1, yy, GRID); s.t(x0 - 8, yy + 4, lab, 12, SLATE, 'end')
    for yr in (1928, 1950, 1975, 2000, 2025):
        i = yr - 1928 + (1 if yr == 2025 else 0)
        s.t(px(i), bottom + 20, str(yr), 12, SLATE, 'middle')
    return px, py

def hover_years(s, px, top, bottom, fmt):
    for i, row in enumerate(rows):
        s.raw(f'<rect x="{px(i):.1f}" y="{top}" width="{px(i+1)-px(i):.2f}" height="{bottom-top}" fill="transparent">'
              f'<title>{esc(fmt(i, row))}</title></rect>')

# ---------- Chart 1: growth shaded by party (from GROWTH_START) ----------
GROWTH_START = 1953


def chart_growth():
    rs = [r for r in rows if r[0] >= GROWTH_START]
    m = len(rs)
    vals = [100.0]
    for r in rs: vals.append(vals[-1] * (1 + r[3]))
    s = S(720, 330, f'Growth of $100 in U.S. stocks from {GROWTH_START} through 2025, colored by the party of the president')
    x0, x1, top, bottom = 72, 590, 12, 292
    lo, hi = 2, 6   # $100 to $1M, log scale
    px = lambda i: x0 + (x1 - x0) * i / m
    py = lambda v: bottom - (bottom - top) * (math.log10(v) - lo) / (hi - lo)
    for k, lab in [(2, '$100'), (3, '$1,000'), (4, '$10,000'), (5, '$100,000'), (6, '$1,000,000')]:
        yy = py(10 ** k); s.l(x0, yy, x1, yy, GRID); s.t(x0 - 8, yy + 4, lab, 12, SLATE, 'end')
    for yr in (1953, 1975, 2000, 2025):
        i = yr - GROWTH_START + (1 if yr == 2025 else 0)
        s.t(px(i), bottom + 20, str(yr), 12, SLATE, 'middle')
    i = 0
    while i < m:
        j = i
        while j + 1 < m and rs[j + 1][2] == rs[i][2]: j += 1
        pts = [(px(k), py(vals[k])) for k in range(i, j + 2)]
        poly = ' '.join(f'{a:.1f},{b:.1f}' for a, b in pts)
        s.raw(f'<polygon points="{px(i):.1f},{bottom} {poly} {px(j+1):.1f},{bottom}" fill="{PC[rs[i][2]]}" fill-opacity="0.36"/>')
        s.raw(f'<path d="M' + 'L'.join(f'{a:.1f},{b:.1f}' for a, b in pts) + f'" stroke="{PC[rs[i][2]]}" stroke-width="2.5" fill="none" stroke-linejoin="round"/>')
        i = j + 1
    ex, ey = px(m), py(vals[-1])
    s.raw(f'<circle cx="{ex:.1f}" cy="{ey:.1f}" r="4" fill="{NAVY}" stroke="{PAPER}" stroke-width="2"/>')
    s.t(ex + 10, ey - 3, f'About {money(vals[-1])}', 14, NAVY, weight=600)
    s.t(ex + 10, ey + 14, f'{((vals[-1] / 100) ** (1 / m) - 1) * 100:.1f}% a year', 13, SLATE)
    for i, r in enumerate(rs):
        s.raw(f'<rect x="{px(i):.1f}" y="{top}" width="{px(i+1)-px(i):.2f}" height="{bottom-top}" fill="transparent">'
              f'<title>{esc(f"{r[0]}: {r[1]} ({r[2]}). Return {r[3]*100:+.1f}%. $100 grew to {money(vals[i+1])}.")}</title></rect>')
    return s.out()

# ---------- Chart 2: worst peak-to-trough decline in each presidency (daily S&P 500 closes) ----------
def chart_losses():
    dd = [x for x in json.load(open('presidential_drawdowns_daily.json')) if x[2] >= f'{GROWTH_START}']
    short = {'Franklin Roosevelt': 'F. Roosevelt', 'George H.W. Bush': 'G.H.W. Bush', 'George W. Bush': 'G.W. Bush'}
    s = S(720, 318, 'Largest peak-to-trough decline in the S&P 500 during each presidency, Eisenhower through 2025')
    x0, x1, zero, sc = 48, 712, 14, 3.6
    for k in (0, -20, -40, -60):
        yy = zero - k * sc
        s.l(x0, yy, x1, yy, CHAR if k == 0 else GRID, 1.2 if k == 0 else 1)
        s.t(x0 - 6, yy + 4, f'{k}%', 12, SLATE, 'end')
    slot = (x1 - x0) / len(dd)
    ly = zero + 60 * sc + 14
    for i, (nm, party, start, end, val, pk, tr) in enumerate(dd):
        cx = x0 + slot * (i + 0.5); h = -val * 100 * sc; c = PC[party]
        a, b = int(start[:4]), int(end[:4])
        yrs = f'{a}' if a == b or i == len(dd) - 1 else f'{a}-{str(b)[2:]}'
        tip = f'{nm} ({party}), {yrs}: {val*100:.1f}% from {pk} to {tr}'
        w2 = 11
        s.raw(f'<path d="M{cx-w2:.1f},{zero}L{cx+w2:.1f},{zero}L{cx+w2:.1f},{zero+h-3:.1f}Q{cx+w2:.1f},{zero+h:.1f} {cx+w2-3:.1f},{zero+h:.1f}'
              f'L{cx-w2+3:.1f},{zero+h:.1f}Q{cx-w2:.1f},{zero+h:.1f} {cx-w2:.1f},{zero+h-3:.1f}Z" fill="{c}"><title>{esc(tip)}</title></path>')
        s.t(cx, zero + h + 15, f'{val*100:.0f}%', 11.5, CHAR, 'middle')
        s.raw(f'<g transform="translate({cx-4:.1f},{ly:.1f}) rotate(55)"><text font-size="12.5" font-weight="600" fill="{c}">{esc(short.get(nm, nm))}</text>'
              f'<text y="14" font-size="11" fill="{SLATE}">{yrs}</text></g>')
        s.raw(f'<rect x="{cx-slot/2:.1f}" y="0" width="{slot:.1f}" height="{ly-10:.1f}" fill="transparent"><title>{esc(tip)}</title></rect>')
    return s.out()

# ---------- Chart 3: Congress ----------
def chart_congress():
    order = [('D', 'D'), ('D', 'R'), ('D', 'Split'), ('R', 'D'), ('R', 'R'), ('R', 'Split')]
    gmap = {(g['president'], g['congress']): [r for r in g['returns'] if r[0] >= GROWTH_START] for g in groups}
    cn = {'D': 'Democratic Congress', 'R': 'Republican Congress', 'Split': 'Split Congress'}
    s = S(720, 262, 'Average annual stock return by White House and congressional control, 1953 through 2025')
    bx, ppx = 318, 15.5
    y = 8
    for pres, cong in order:
        rs = gmap[(pres, cong)]; vals = [r for _, r in rs]
        avg = sum(vals) / len(vals) * 100; w = avg * ppx
        op = '1' if len(vals) >= 10 else '0.55'
        s.t(0, y + 16, f'{PNAME[pres]} president, {cn[cong]}', 13.5, CHAR)
        tip = f'{PNAME[pres]} president, {cn[cong]}: {avg:.1f}% average over {len(vals)} years (' + ', '.join(str(a) for a, _ in rs) + ')'
        s.raw(f'<path d="M{bx},{y+3}L{bx+w-3:.1f},{y+3}Q{bx+w:.1f},{y+3} {bx+w:.1f},{y+6}L{bx+w:.1f},{y+19}Q{bx+w:.1f},{y+22} {bx+w-3:.1f},{y+22}L{bx},{y+22}Z" '
              f'fill="{PC[pres]}" fill-opacity="{op}"><title>{esc(tip)}</title></path>')
        s.t(bx + w + 8, y + 17, f'{avg:.1f}%', 13.5, CHAR, weight=600)
        s.t(bx + w + 52, y + 17, f'{len(vals)} years', 12.5, SLATE)
        y += 40
    s.l(bx, 4, bx, y - 6, CHAR, 1.2)
    return s.out()

# ---------- Chart 4: what $100 became under each approach (horizontal bars, dollar scale) ----------
COST_START = 1953   # post-war start: leaves the Depression and World War II out of the party comparison


def switching_paths(start):
    st_, dn, rp = [100.0], [100.0], [100.0]
    for y, pres, party, r, v in rows:
        if y < start: continue
        st_.append(st_[-1] * (1 + r))
        dn.append(dn[-1] * (1 + (r if party == 'D' else tb[y])))
        rp.append(rp[-1] * (1 + (r if party == 'R' else tb[y])))
    return st_, dn, rp


def chart_cost():
    s = S(480, 236, f'What $100 invested in {COST_START} grew to by 2025: staying invested versus holding stocks only under one party')
    stay_, donly_, ronly_ = switching_paths(COST_START)
    cagr = lambda a: (a[-1] / a[0]) ** (1 / (len(a) - 1)) - 1
    rows_ = [('Stayed invested', 'no matter who won', stay_, GREEN),
             ('Sold whenever', 'a Republican won', donly_, BLUE),
             ('Sold whenever', 'a Democrat won', ronly_, RED)]
    bx, bw_max, top, gap, bh = 150, 200, 12, 74, 38
    vmax = stay_[-1]
    for i, (l1, l2, arr, c) in enumerate(rows_):
        y = top + i * gap
        v = arr[-1]; w = max(4, bw_max * v / vmax)
        s.t(bx - 12, y + 16, l1, 13.5, CHAR, 'end', 600)
        s.t(bx - 12, y + 33, l2, 13.5, CHAR, 'end', 600)
        s.raw(f'<path d="M{bx},{y}L{bx+w-5:.1f},{y}Q{bx+w:.1f},{y} {bx+w:.1f},{y+5}L{bx+w:.1f},{y+bh-5}Q{bx+w:.1f},{y+bh} {bx+w-5:.1f},{y+bh}L{bx},{y+bh}Z" fill="{c}">'
              f'<title>{esc(l1 + " " + l2)}: $100 grew to {money(v)}, {cagr(arr)*100:.1f}% a year</title></path>')
        s.t(bx + w + 10, y + 17, money(v).replace('About ', ''), 16, c, weight=600)
        s.t(bx + w + 10, y + 34, f'{cagr(arr)*100:.1f}% a year', 13, SLATE)
    s.l(bx, top - 6, bx, top + 2 * gap + bh + 6, CHAR, 1.2)
    return s.out()

def legend(items):
    return '<div class="legend">' + ''.join(f'<span><i style="background:{c}"></i>{esc(t)}</span>' for t, c in items) + '</div>'

FIGS = {
    1: ('Stocks compounded under both parties', 'Growth of $100 invested at the start of 1953, dividends reinvested, log scale',
        legend([('Democratic president', BLUE), ('Republican president', RED)]), chart_growth(),
        'Hover over the chart for each year. Before taxes, fees, and inflation. Data: Aswath Damodaran, NYU Stern.'),
    2: ('Both parties have presided over losses', 'Largest peak-to-trough fall in the S&P 500 during each presidency, daily closes, dividends included',
        legend([('Democratic president', BLUE), ('Republican president', RED)]), chart_losses(),
        'Measured from the close before each inauguration through the day before the next, using actual inauguration dates. Total return, dividends included. The current term runs through 2025. Data: S&P 500 and S&P 500 Total Return daily closes via Yahoo Finance; dividends before 1988 from Robert Shiller.'),
    3: ('Congress muddies the comparison', 'Average calendar-year stock total return by White House and congressional control, 1953 through 2025',
        '', chart_congress(),
        'Lighter bars rest on fewer than 10 years of data. Split Congress means the House and Senate were controlled by different parties. 2001-02 is omitted because Senate control changed mid-Congress.'),
    4: ('Selling after an election cost money, whichever party won', '$100 invested at the start of 1953, value at the end of 2025. Money out of stocks earned interest in Treasury bills.',
        '', chart_cost(),
        'Before taxes, fees, and inflation. Over 30-year stretches since 1953, staying invested beat selling after Republican wins in 43 of 44 and beat selling after Democratic wins in all 44.'),
}

