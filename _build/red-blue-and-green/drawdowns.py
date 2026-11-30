"""NOTE: the chart now uses total return (dividends included). presidential_drawdowns_daily.json was rebuilt from a daily
total-return series: ^SP500TR from 1988, and before 1988 daily ^GSPC prices plus Shiller monthly dividends (D/252 per day).
The price-only method below is kept for reference.

Recompute presidential_drawdowns_daily.json (chart 2).
Largest peak-to-trough decline in the S&P 500 price index (daily closes) within each presidency,
starting from the last close before inauguration and ending the day before the next one (current term: through 2025-12-31).
Source: S&P 500 daily closes (^GSPC) from Yahoo Finance. Run:  python3 drawdowns.py <yahoo_chart_json>
where the JSON is https://query1.finance.yahoo.com/v8/finance/chart/%5EGSPC?period1=-1325635200&period2=1767225600&interval=1d"""
import json, sys, datetime as dt
r = json.load(open(sys.argv[1]))['chart']['result'][0]
d = [(dt.datetime.fromtimestamp(t, dt.UTC).date(), v) for t, v in zip(r['timestamp'], r['indicators']['quote'][0]['close']) if v]
P = [('Hoover','R','1929-03-04'),('Franklin Roosevelt','D','1933-03-04'),('Truman','D','1945-04-12'),('Eisenhower','R','1953-01-20'),
     ('Kennedy','D','1961-01-20'),('Johnson','D','1963-11-22'),('Nixon','R','1969-01-20'),('Ford','R','1974-08-09'),('Carter','D','1977-01-20'),
     ('Reagan','R','1981-01-20'),('George H.W. Bush','R','1989-01-20'),('Clinton','D','1993-01-20'),('George W. Bush','R','2001-01-20'),
     ('Obama','D','2009-01-20'),('Trump','R','2017-01-20'),('Biden','D','2021-01-20'),('Trump','R','2025-01-20')]
P = [(a, b, dt.date.fromisoformat(x)) for a, b, x in P]
out = []
for i, (nm, pt, s) in enumerate(P):
    e = P[i + 1][2] if i + 1 < len(P) else dt.date(2026, 1, 1)
    seg = [[x for x in d if x[0] < s][-1]] + [x for x in d if s <= x[0] < e]
    pk, best = seg[0], (0, None, None)
    for x in seg:
        if x[1] > pk[1]: pk = x
        if x[1] / pk[1] - 1 < best[0]: best = (x[1] / pk[1] - 1, pk[0], x[0])
    out.append([nm, pt, s.isoformat(), (e - dt.timedelta(days=1)).isoformat(), best[0], str(best[1]), str(best[2])])
json.dump(out, open('presidential_drawdowns_daily.json', 'w'), indent=0)
