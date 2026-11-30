"""Build long-view-data.xlsx: the data behind The Long View poster.

Usage: python3 -I build_workbook.py <Yahoo ^GSPC daily chart JSON> <output.xlsx>
Inputs are blue; everything else is a live formula on those inputs.
"""
import json, os, sys, datetime as dt
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter as L

S = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(S + '/data/out.json'))
rows, cycles = D['rows'], D['cycles']
j = json.load(open(sys.argv[1]))['chart']['result'][0]
px = [(dt.datetime.fromtimestamp(t, dt.timezone.utc).date(), p)
      for t, p in zip(j['timestamp'], j['indicators']['quote'][0]['close']) if p]
px = [x for x in px if dt.date(1927, 12, 30) <= x[0] <= dt.date(2025, 12, 31)]

F = 'Arial'
BLUE = Font(name=F, size=10, color='0000FF')
GREEN = Font(name=F, size=10, color='008000')
BODY = Font(name=F, size=10)
BOLD = Font(name=F, size=10, bold=True)
NAVY = '1B2A4A'
TITLE = Font(name=F, size=14, bold=True, color=NAVY)
HEAD = Font(name=F, size=10, bold=True, color='FFFFFF')
HEADFILL = PatternFill('solid', fgColor=NAVY)
NOTE = Font(name=F, size=9, italic=True, color='6B6B6B')
YELLOW = PatternFill('solid', fgColor='FFFF00')
RULE = Border(bottom=Side(style='thin', color='C5A55A'))
PCT = '0.0%;-0.0%;-'
PCT2 = '0.00%;-0.00%;-'
USD = '$#,##0;($#,##0);-'

wb = Workbook()

def header(ws, r, labels, widths=None):
    for i, t in enumerate(labels, 1):
        c = ws.cell(r, i, t); c.font = HEAD; c.fill = HEADFILL
        c.alignment = Alignment(horizontal='center', vertical='center', wrap_text=True)
    ws.row_dimensions[r].height = 30
    if widths:
        for i, w in enumerate(widths, 1): ws.column_dimensions[L(i)].width = w

def put(ws, r, c, v, font=BODY, fmt=None):
    cell = ws.cell(r, c, v); cell.font = font
    if fmt: cell.number_format = fmt
    return cell

# ---------------- README ----------------
ws = wb.active; ws.title = 'README'
ws.column_dimensions['A'].width = 24; ws.column_dimensions['B'].width = 110
put(ws, 1, 1, 'The Long View: data behind the poster', TITLE)
put(ws, 2, 1, 'Jordan M. Whitledge · jordanwhitledge.com · Data through December 31, 2025', NOTE)
info = [
    ('Purpose', 'Backup for every figure on "What $1,000 did across 98 years of markets." Each number on the poster can be traced to a cell here.'),
    ('How to read it', 'Blue text = source data entered as published. Black text = formulas built on that data. Green text = links to another tab. The yellow cell on Annual Returns (60/40 stock weight) is the one assumption.'),
    ('', ''),
    ('Tabs', ''),
    ('Annual Returns', 'Yearly returns 1928-2025 for the S&P 500 (dividends reinvested), 3-month Treasury bills, 10-year Treasury bonds and inflation, plus the Shiller CAPE and growth of $1,000.'),
    ('Summary', 'Compound annual returns over 1, 5, 10, 25, 50 and 98 years; after-inflation return; worst year; volatility. Matches the "Compound annual returns" table.'),
    ('Decades', 'Annualized return by decade. Matches the "Annualized by decade" table.'),
    ('Rolling Periods', 'Every rolling 1-, 5-, 10- and 20-year window and its best, worst, average and share positive. Matches "Time changes the risk."'),
    ('Bull & Bear', 'Each bull and bear market since 1928 with dates, length and change, calculated from the daily closes; plus the six worst declines and years to recover.'),
    ('S&P 500 Daily', 'Daily S&P 500 price closes (no dividends) from December 30, 1927, used for the bull and bear markets and recovery times.'),
    ('Recessions', 'NBER business-cycle peak and trough months, shown as gray bands on the charts.'),
    ('', ''),
    ('Sources', ''),
    ('Annual returns', 'Aswath Damodaran, NYU Stern, "Historical Returns on Stocks, Bonds and Bills: 1928-2025" (histretSP.xls). https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/histret.html'),
    ('CAPE', 'Robert J. Shiller, Yale University, online data (ie_data.xls), December value each year. https://shillerdata.com'),
    ('Daily closes', 'Yahoo Finance, ^GSPC daily closes, including the S&P 90 predecessor index before March 1957.'),
    ('Recessions', 'National Bureau of Economic Research, US Business Cycle Expansions and Contractions. https://www.nber.org/research/data/us-business-cycle-expansions-and-contractions'),
    ('', ''),
    ('Methods', ''),
    ('60/40 portfolio', 'Hypothetical: 60% S&P 500 and 40% 10-year Treasuries, rebalanced each January. No account earned these results.'),
    ('Bull and bear markets', 'A bear market is a close at least 20% below the prior high, ending at the lowest close before a 20% rally. A rally under 12 months that ends in a new low stays inside the bear, and a lower close within 12 months of a trough moves the trough. Price only, without dividends. Other published lists split some periods differently.'),
    ('Recovery time', 'Years from the peak close until the index first closed at or above that peak again. Price only; with dividends reinvested, recoveries came sooner.'),
    ('Rolling periods', 'Calendar-year windows. Annualized returns before inflation unless marked "real." Average is the simple average of the windows. Positive means a gain above zero.'),
    ('', ''),
    ('Disclosure', 'For educational purposes only. This is not personalized investment advice or a recommendation of any security or allocation. Index returns are shown without fees, expenses, or taxes, and you cannot invest directly in an index. Past performance does not guarantee future results.'),
]
for i, (a, b) in enumerate(info, 4):
    put(ws, i, 1, a, BOLD if b == '' or a in ('Disclosure',) else BOLD)
    c = put(ws, i, 2, b); c.alignment = Alignment(wrap_text=True, vertical='top')
    ws.cell(i, 1).alignment = Alignment(vertical='top')

# ---------------- Annual Returns ----------------
ws = wb.create_sheet('Annual Returns')
put(ws, 1, 1, 'Annual returns, 1928-2025', TITLE)
put(ws, 2, 1, '60/40 stock weight', BOLD)
c = put(ws, 2, 2, 0.6, BLUE, '0%'); c.fill = YELLOW
put(ws, 2, 3, 'Assumption: rest in 10-year Treasuries, rebalanced each January.', NOTE)
cols = ['Year', 'S&P 500 total return', '3-month T-bill', '10-year Treasury', 'Inflation (CPI)', '60/40 portfolio',
        'S&P 500 after inflation', 'Shiller CAPE (Dec)', 'Growth of $1,000: Stocks', '60/40', 'Treasuries', 'T-bills',
        'Inflation', 'Stocks after inflation']
header(ws, 4, cols, [9, 13, 12, 13, 12, 12, 13, 12, 16, 14, 13, 12, 12, 14])
B0 = 5  # baseline row (start of 1928)
put(ws, B0, 1, 'Start')
for col in range(9, 15): put(ws, B0, col, 1000, BLUE, USD)
for i, r in enumerate(rows):
    n = B0 + 1 + i
    put(ws, n, 1, r['y'], BODY, '0')
    put(ws, n, 2, r['st'], BLUE, PCT2); put(ws, n, 3, r['bl'], BLUE, PCT2)
    put(ws, n, 4, r['bd'], BLUE, PCT2); put(ws, n, 5, r['inf'], BLUE, PCT2)
    put(ws, n, 6, f'=$B$2*B{n}+(1-$B$2)*D{n}', BODY, PCT2)
    put(ws, n, 7, f'=(1+B{n})/(1+E{n})-1', BODY, PCT2)
    put(ws, n, 8, r['cape'], BLUE, '0.0')
    for col, src in zip(range(9, 15), 'BFDCEG'):
        put(ws, n, col, f'={L(col)}{n-1}*(1+{src}{n})', BODY, USD)
LAST = B0 + len(rows)  # row of 2025
ws.freeze_panes = 'B5'

AR = "'Annual Returns'!"
ASSETS = [('U.S. stocks (S&P 500)', 'B', 'I'), ('60/40 portfolio', 'F', 'J'), ('10-year Treasuries', 'D', 'K'),
          ('Treasury bills', 'C', 'L'), ('Inflation', 'E', 'M')]
FIRST = B0 + 1

# ---------------- Summary ----------------
ws = wb.create_sheet('Summary')
put(ws, 1, 1, 'Compound annual returns through 2025', TITLE)
P = [1, 5, 10, 25, 50, len(rows)]
header(ws, 3, ['Asset'] + [f'{p}-yr' for p in P] + ['After inflation (98-yr)', 'Worst year', 'Volatility', 'Ending value of $1,000'],
       [24, 9, 9, 9, 9, 9, 9, 14, 11, 11, 16])
for i, (name, rc, gc) in enumerate(ASSETS):
    n = 4 + i
    put(ws, n, 1, name, BOLD)
    for k, p in enumerate(P):
        put(ws, n, 2 + k, f'=({AR}{gc}{LAST}/{AR}{gc}{LAST - p})^(1/{p})-1', GREEN, PCT)
    if name != 'Inflation':
        put(ws, n, 8, f'=({AR}{gc}{LAST}/{AR}M{LAST})^(1/{len(rows)})-1', GREEN, PCT)
        put(ws, n, 9, f'=MIN({AR}{rc}{FIRST}:{rc}{LAST})', GREEN, PCT)
        put(ws, n, 10, f'=STDEV({AR}{rc}{FIRST}:{rc}{LAST})', GREEN, PCT)
    put(ws, n, 11, f'={AR}{gc}{LAST}', GREEN, USD)
put(ws, 10, 1, 'After inflation compounds each asset against CPI over all 98 years. Volatility is the standard deviation of yearly returns.', NOTE)

# ---------------- Decades ----------------
ws = wb.create_sheet('Decades')
put(ws, 1, 1, 'Annualized return by decade', TITLE)
header(ws, 3, ['Decade', 'Years', 'Stocks', '60/40', 'Treasuries', 'T-bills', 'Inflation'], [14, 8, 11, 11, 12, 11, 11])
decs = [(f'{d}s', d, d + 9) for d in range(1930, 2020, 10)] + [('2020 to 2025', 2020, 2025)]
for i, (lab, a, b) in enumerate(decs):
    n = 4 + i; ra, rb = B0 + 1 + (a - 1928), B0 + 1 + (b - 1928)
    put(ws, n, 1, lab, BOLD); put(ws, n, 2, f'={rb - ra + 1}', BODY, '0')
    for k, gc in enumerate('IJKLM'):
        put(ws, n, 3 + k, f'=({AR}{gc}{rb}/{AR}{gc}{ra - 1})^(1/$B{n})-1', GREEN, PCT)
put(ws, 4 + len(decs) + 1, 1, '1928 and 1929 fall before the first full decade and are not shown here.', NOTE)

# ---------------- Rolling Periods ----------------
ws = wb.create_sheet('Rolling Periods')
put(ws, 1, 1, 'Rolling-period returns, annualized', TITLE)
put(ws, 2, 1, 'Each row is the window ending in that year. Summary statistics are at the top of each column.', NOTE)
spec = [(1, 'Stocks', 'I'), (1, '60/40', 'J'), (1, 'Treasuries', 'K'), (1, 'T-bills', 'L')]
spec = [(n, lab, gc) for n in (1, 5, 10, 20) for lab, gc in (('Stocks', 'I'), ('60/40', 'J'), ('Treasuries', 'K'), ('T-bills', 'L'))]
spec.append((20, 'Stocks, real', 'N'))
put(ws, 4, 1, 'Worst', BOLD); put(ws, 5, 1, 'Best', BOLD); put(ws, 6, 1, 'Average', BOLD); put(ws, 7, 1, 'Positive', BOLD); put(ws, 8, 1, 'Windows', BOLD)
TOP = 10
header(ws, TOP, ['Window ending'] + [f'{n}-yr {lab}' for n, lab, _ in spec])
ws.column_dimensions['A'].width = 14
for k in range(len(spec)): ws.column_dimensions[L(k + 2)].width = 11
for i, r in enumerate(rows):
    n = TOP + 1 + i; ar = B0 + 1 + i
    put(ws, n, 1, r['y'], BODY, '0')
    for k, (w, lab, gc) in enumerate(spec):
        if ar - w >= B0:
            put(ws, n, 2 + k, f'=({AR}{gc}{ar}/{AR}{gc}{ar - w})^(1/{w})-1', GREEN, PCT)
END = TOP + len(rows)
for k, (w, lab, gc) in enumerate(spec):
    c = L(2 + k); rng = f'{c}{TOP + w}:{c}{END}'
    put(ws, 4, 2 + k, f'=MIN({rng})', BODY, PCT); put(ws, 5, 2 + k, f'=MAX({rng})', BODY, PCT)
    put(ws, 6, 2 + k, f'=AVERAGE({rng})', BODY, PCT)
    put(ws, 7, 2 + k, f'=COUNTIF({rng},">0")/COUNT({rng})', BODY, '0%')
    put(ws, 8, 2 + k, f'=COUNT({rng})', BODY, '0')
ws.freeze_panes = ws.cell(TOP + 1, 2)

# ---------------- S&P 500 Daily ----------------
wd = wb.create_sheet('S&P 500 Daily')
put(wd, 1, 1, 'S&P 500 daily closes (price only)', TITLE)
header(wd, 3, ['Date', 'Close'], [13, 12])
for i, (d, p) in enumerate(px):
    put(wd, 4 + i, 1, d, BLUE, 'yyyy-mm-dd'); put(wd, 4 + i, 2, round(p, 2), BLUE, '#,##0.00')
DL = 3 + len(px)
wd.freeze_panes = 'A4'
DR = f"'S&P 500 Daily'!$A$4:$A${DL}"; PR = f"'S&P 500 Daily'!$B$4:$B${DL}"

# ---------------- Bull & Bear ----------------
ws = wb.create_sheet('Bull & Bear', 4)
put(ws, 1, 1, 'Bull and bear markets since 1928 (S&P 500 price, no dividends)', TITLE)
header(ws, 3, ['Type', 'Start', 'End', 'Start close', 'End close', 'Change', 'Months', 'Years', 'Annualized'],
       [8, 12, 12, 11, 11, 10, 9, 9, 11])
for i, c in enumerate(cycles):
    n = 4 + i
    put(ws, n, 1, c['kind'].title(), BOLD)
    put(ws, n, 2, dt.date.fromisoformat(c['start']), BLUE, 'yyyy-mm-dd')
    put(ws, n, 3, dt.date.fromisoformat(c['end']), BLUE, 'yyyy-mm-dd')
    put(ws, n, 4, f'=INDEX({PR},MATCH(B{n},{DR},0))', GREEN, '#,##0.00')
    put(ws, n, 5, f'=INDEX({PR},MATCH(C{n},{DR},0))', GREEN, '#,##0.00')
    put(ws, n, 6, f'=E{n}/D{n}-1', BODY, PCT)
    put(ws, n, 7, f'=ROUND((C{n}-B{n})/30.4375,0)', BODY, '0')
    put(ws, n, 8, f'=(C{n}-B{n})/365.25', BODY, '0.0')
    put(ws, n, 9, f'=(1+F{n})^(1/H{n})-1', BODY, PCT)
CL = 3 + len(cycles)
s = CL + 2
put(ws, s, 1, 'Summary', BOLD)
put(ws, s + 1, 1, 'Bear markets'); put(ws, s + 1, 2, f'=COUNTIF(A4:A{CL},"Bear")', BODY, '0')
put(ws, s + 2, 1, 'Median bear, months'); put(ws, s + 2, 2, f'=MEDIAN(IF(A4:A{CL}="Bear",G4:G{CL}))', BODY, '0')
put(ws, s + 3, 1, 'Median bull, months'); put(ws, s + 3, 2, f'=MEDIAN(IF(A4:A{CL}="Bull",G4:G{CL}))', BODY, '0')
put(ws, s + 4, 1, 'Median bull, change'); put(ws, s + 4, 2, f'=MEDIAN(IF(A4:A{CL}="Bull",F4:F{CL}))', BODY, PCT)
put(ws, s + 5, 1, 'Median bear, change'); put(ws, s + 5, 2, f'=MEDIAN(IF(A4:A{CL}="Bear",F4:F{CL}))', BODY, PCT)
put(ws, s + 6, 1, 'The last bull (from Oct 2022) was still running at the end of 2025; its end date is the highest close through 2025.', NOTE)
from openpyxl.worksheet.formula import ArrayFormula
for rr in (s + 2, s + 3, s + 4, s + 5):
    ws.cell(rr, 2).value = ArrayFormula(f'B{rr}', ws.cell(rr, 2).value)

# Six worst declines and recovery
t = s + 9
put(ws, t - 1, 1, 'Six worst declines and time to recover', BOLD)
for i, lab in enumerate(['Peak', 'Peak close', 'Trough', 'Drop', 'Recovered (first close at or above peak)', 'Years to recover']):
    c = ws.cell(t, 1 + i, lab); c.font = HEAD; c.fill = HEADFILL; c.alignment = Alignment(wrap_text=True, horizontal='center')
ws.row_dimensions[t].height = 30
bears = sorted([c for c in cycles if c['kind'] == 'bear'], key=lambda c: c['chg'])[:6]
for i, c in enumerate(bears):
    n = t + 1 + i
    pk = dt.date.fromisoformat(c['start']); level = dict(px)[pk]
    rec = next(d for d, p in px if d > pk and p >= level)
    put(ws, n, 1, pk, BLUE, 'yyyy-mm-dd')
    put(ws, n, 2, f'=INDEX({PR},MATCH(A{n},{DR},0))', GREEN, '#,##0.00')
    put(ws, n, 3, dt.date.fromisoformat(c['end']), BLUE, 'yyyy-mm-dd')
    put(ws, n, 4, f'=INDEX({PR},MATCH(C{n},{DR},0))/B{n}-1', GREEN, PCT)
    put(ws, n, 5, rec, BLUE, 'yyyy-mm-dd')
    put(ws, n, 6, f'=(E{n}-A{n})/365.25', BODY, '0.0')
put(ws, t + 8, 1, 'Recovery dates are the first daily close at or above the peak close, found in the S&P 500 Daily tab. Price only; with dividends, recoveries came sooner.', NOTE)
ws.freeze_panes = 'A4'

# ---------------- Recessions ----------------
ws = wb.create_sheet('Recessions')
put(ws, 1, 1, 'U.S. recessions (NBER)', TITLE)
header(ws, 3, ['Peak month', 'Trough month', 'Months'], [14, 14, 9])
REC = [('1929-08', '1933-03'), ('1937-05', '1938-06'), ('1945-02', '1945-10'), ('1948-11', '1949-10'), ('1953-07', '1954-05'),
       ('1957-08', '1958-04'), ('1960-04', '1961-02'), ('1969-12', '1970-11'), ('1973-11', '1975-03'), ('1980-01', '1980-07'),
       ('1981-07', '1982-11'), ('1990-07', '1991-03'), ('2001-03', '2001-11'), ('2007-12', '2009-06'), ('2020-02', '2020-04')]
for i, (a, b) in enumerate(REC):
    n = 4 + i
    put(ws, n, 1, dt.date.fromisoformat(a + '-01'), BLUE, 'mmm yyyy'); put(ws, n, 2, dt.date.fromisoformat(b + '-01'), BLUE, 'mmm yyyy')
    put(ws, n, 3, f'=(YEAR(B{n})-YEAR(A{n}))*12+MONTH(B{n})-MONTH(A{n})', BODY, '0')
put(ws, 4 + len(REC) + 1, 1, 'Months run from the peak month to the trough month, as NBER counts recession length.', NOTE)

wb.save(sys.argv[2])
print('saved', sys.argv[2], len(px), 'daily rows')
