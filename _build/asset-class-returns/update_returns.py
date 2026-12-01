#!/usr/bin/env python3
"""Rebuild returns.json for the asset class returns chart.

Run each January, once the prior year has closed and Damodaran has posted it:

    python3 update_returns.py              # through last calendar year
    python3 update_returns.py --end 2026   # through a specific year
    python3 update_returns.py --cash 4.05  # supply the T-bill return yourself
    python3 update_returns.py --start 2001 # override the rolling 25-year window

What it does
  1. Pulls month-end adjusted prices (dividends reinvested) from Yahoo Finance
     for each fund proxy and computes calendar-year total returns.
  2. Pulls 3-month Treasury bill returns from Aswath Damodaran (NYU Stern).
  3. Checks the result: every class has every year, nothing implausible, and
     past years still agree with the file you already have.
  4. Writes returns.json, keeping your notes and class names as they are.

Uses only the Python standard library.
"""
import argparse, datetime as dt, html, json, re, sys, urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "returns.json"
START = 2001          # earliest year the proxies support
WINDOW = 25           # the chart is titled "A quarter century", so keep 25 years
UA = {"User-Agent": "Mozilla/5.0 (asset-class-returns updater)"}
DAMODARAN = "https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/histretSP.html"

# Each class: list of (ticker, first year used, last year used). None = open-ended.
# Splices keep each class on the index J.P. Morgan and most guides use (MSCI for
# DM and EM) while reaching back to 2001.
PROXIES = {
    "LC": [("VFINX", None, None)],
    "SC": [("IWM", None, None)],
    "DM": [("VTMGX", None, 2001), ("EFA", 2002, None)],
    "EM": [("VEIEX", None, 2003), ("EEM", 2004, None)],
    "RE": [("VGSIX", None, 2004), ("VNQ", 2005, None)],  # VNQ is the same portfolio; Yahoo's VGSIX feed has a
                                                       # doubled Dec-2014 dividend and a stale 12/29/2023 price
    "HY": [("VWEHX", None, None)],
    "FI": [("VBMFX", None, None)],
}

# Fund-years where Yahoo's price feed is missing distributions or otherwise wrong, replaced with the
# fund's published calendar-year total return. Found by the December 2026 audit; each was confirmed
# against the published figure. Add to this list, with a source, if the cross-checks flag a new one.
OVERRIDES = {
    ("HY", 2002): (1.73, "VWEHX published 2002 return (Morningstar data via Yahoo Finance); Yahoo prices miss the Nov-2002 distribution"),
    ("HY", 2003): (17.20, "VWEHX published 2003 return (Morningstar via Yahoo); Yahoo prices miss the Jan- and Feb-2003 distributions"),
    ("HY", 2010): (12.40, "VWEHX published 2010 return (Morningstar via Yahoo); Yahoo prices miss the Apr-2010 distribution"),
    ("EM", 2003): (57.65, "VEIEX published 2003 return (Morningstar via Yahoo); Yahoo lists monthly dividends this annual payer never paid"),
    ("FI", 2025): (7.03, "VBMFX published 2025 return (Yahoo Finance, ETFreplay); Yahoo prices miss the Aug-2025 distribution"),
}

# Same-portfolio sister share classes, used to cross-check each new year.
SIBLINGS = {"LC": "VFIAX", "SC": "VTWO", "RE": "VGSLX", "HY": "VWEAX", "FI": "VBTLX"}


def get(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode("utf-8", "replace")


def yahoo_annual(ticker, first, last):
    p1 = int(dt.datetime(first - 1, 11, 1, tzinfo=dt.timezone.utc).timestamp())
    p2 = int(dt.datetime(last + 1, 1, 15, tzinfo=dt.timezone.utc).timestamp())
    url = (f"https://query1.finance.yahoo.com/v8/finance/chart/{ticker}"
           f"?period1={p1}&period2={p2}&interval=1mo&events=div,split")
    res = json.loads(get(url))["chart"]["result"][0]
    px = {}
    for ts, p in zip(res["timestamp"], res["indicators"]["adjclose"][0]["adjclose"]):
        if p is not None:
            d = dt.datetime.fromtimestamp(ts, dt.timezone.utc)
            px[(d.year, d.month)] = p
    annual = {y: (px[(y, 12)] / px[(y - 1, 12)] - 1) * 100 for y in range(first, last + 1)
              if (y, 12) in px and (y - 1, 12) in px}
    monthly = {}
    for y in range(first, last + 1):
        for m in range(1, 13):
            prev = (y - 1, 12) if m == 1 else (y, m - 1)
            if (y, m) in px and prev in px:
                monthly[(y, m)] = px[(y, m)] / px[prev] - 1
    return annual, monthly


def max_drawdown(monthly):
    """Largest fall from a month-end peak to a later month-end trough, in percent."""
    level, peak, peak_at, worst = 1.0, 1.0, None, (0.0, None, None)
    for ym in sorted(monthly):
        level *= 1 + monthly[ym]
        if level > peak:
            peak, peak_at = level, ym
        dd = (level / peak - 1) * 100
        if dd < worst[0]:
            worst = (dd, peak_at, ym)
    fmt = lambda ym: f"{ym[0]}-{ym[1]:02d}" if ym else None
    return {"dd": round(worst[0], 1), "peak": fmt(worst[1]), "trough": fmt(worst[2])}


def damodaran_tbills():
    page = get(DAMODARAN)
    out = {}
    for row in re.findall(r"<tr[^>]*>(.*?)</tr>", page, re.S):
        cells = [re.sub(r"<[^>]+>", "", html.unescape(c)).strip()
                 for c in re.findall(r"<td[^>]*>(.*?)</td>", row, re.S)]
        if cells and re.fullmatch(r"(19|20)\d\d", cells[0]) and int(cells[0]) not in out:
            try:
                out[int(cells[0])] = float(cells[3].rstrip("%"))  # column: 3-month T-bill
            except (IndexError, ValueError):
                pass
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--end", type=int, default=dt.date.today().year - 1, help="last calendar year to include")
    ap.add_argument("--cash", type=float, help="T-bill return for the end year, if Damodaran has not posted it")
    ap.add_argument("--start", type=int, help=f"first calendar year (default: the last {WINDOW} years; 2001 or later)")
    a = ap.parse_args()
    first = a.start if a.start else a.end - WINDOW + 1
    if first < START:
        sys.exit(f"Start year {first} is before {START}, the earliest year the proxy funds cover.")
    if a.end - first + 1 != WINDOW:
        print(f"Note: {a.end - first + 1} years, not {WINDOW}. The headline says a quarter century; change it if this is deliberate.")
    globals()["START"] = first
    years = list(range(START, a.end + 1))

    old = json.loads(OUT.read_text()) if OUT.exists() else {}
    returns, months, problems = {}, {}, []

    for key, legs in PROXIES.items():
        series, mser = {}, {}
        for tic, y0, y1 in legs:
            y0, y1 = y0 or START, min(y1 or a.end, a.end)
            if y0 > y1:
                continue
            print(f"  fetching {tic:6} {y0}-{y1}")
            got, mon = yahoo_annual(tic, y0, y1)
            series.update({y: v for y, v in got.items() if y0 <= y <= y1})
            mser.update({ym: r for ym, r in mon.items() if y0 <= ym[0] <= y1})
        returns[key], months[key] = series, mser

    print("  fetching T-bills from Damodaran")
    tb = damodaran_tbills()
    if a.cash is not None:
        tb[a.end] = a.cash
    returns["CA"] = {y: tb[y] for y in years if y in tb}

    # ---- published-return overrides (monthly path scaled evenly so drawdowns stay consistent)
    applied = []
    for (key, y), (v, src) in OVERRIDES.items():
        if y in years and y in returns.get(key, {}):
            f = ((1 + v / 100) / (1 + returns[key][y] / 100)) ** (1 / 12)
            for m in range(1, 13):
                if (y, m) in months[key]:
                    months[key][(y, m)] = (1 + months[key][(y, m)]) * f - 1
            applied.append(f"{key} {y}: {returns[key][y]:.2f} -> {v:.2f}  ({src})")
            returns[key][y] = v
    if applied:
        print("\nPublished returns used in place of Yahoo's price data:")
        for line in applied:
            print("  -", line)

    # ---- cross-check the newest year against sister share classes (warn only)
    warn = []
    for key, sib in SIBLINGS.items():
        try:
            got, _ = yahoo_annual(sib, a.end, a.end)
            if a.end in got and abs(got[a.end] - returns[key].get(a.end, got[a.end])) > 0.35:
                warn.append(f"{key} {a.end}: proxy {returns[key][a.end]:.2f} vs {sib} {got[a.end]:.2f}")
        except Exception as e:
            warn.append(f"{key}: could not fetch {sib} ({e})")
    if warn:
        print("\nCross-check: these differ from a sister share class by more than 0.35 points.")
        print("A gap that large usually means a missing or doubled distribution in the feed. Confirm")
        print("against the fund's published return and, if needed, add it to OVERRIDES:")
        for w in warn:
            print("  -", w)

    # ---- checks
    for key, s in returns.items():
        missing = [y for y in years if y not in s]
        if missing:
            hint = " (Damodaran usually posts in mid-January; or pass --cash)" if key == "CA" else ""
            problems.append(f"{key}: no return for {missing}{hint}")
        wild = [(y, round(v, 1)) for y, v in s.items() if abs(v) > 100]
        if wild:
            problems.append(f"{key}: implausible returns {wild}")
    if problems:
        print("\nNot written. Fix these first:")
        for p in problems:
            print("  -", p)
        sys.exit(1)

    drift = []
    for key, s in returns.items():
        prev = old.get("returns", {}).get(key, {})
        for y in years:
            if str(y) in prev and abs(prev[str(y)] - s[y]) > 0.25:
                drift.append(f"{key} {y}: was {prev[str(y)]:.2f}, now {s[y]:.2f}")
    if drift:
        print("\nPast years changed by more than 0.25 points (Yahoo sometimes restates history).")
        print("Review before publishing:")
        for d in drift:
            print("  -", d)

    # ---- max drawdown from month-end values. The blend is rebalanced each January
    # and drifts with its holdings through the year, the same way its annual returns are built.
    blend = old.get("blend", {"key": "SF", "weights": {"LC": 0.6, "FI": 0.4}})
    gaps = [f"{k} {y}-{m:02d}" for k in months for y in years for m in range(1, 13) if (y, m) not in months[k]]
    if gaps:
        print("\nNot written. Monthly prices missing for:", ", ".join(gaps[:12]), "..." if len(gaps) > 12 else "")
        sys.exit(1)
    drawdowns = {k: max_drawdown(m) for k, m in months.items()}
    bm, prev_total = {}, 1.0
    for y in years:
        hold = dict(blend["weights"])
        for m in range(1, 13):
            hold = {k: v * (1 + months[k][(y, m)]) for k, v in hold.items()}
            total = sum(hold.values())
            bm[(y, m)] = total / prev_total - 1
            prev_total = total
        prev_total = 1.0
    drawdowns[blend["key"]] = max_drawdown(bm)
    drawdowns["CA"] = {"dd": 0.0, "peak": None, "trough": None}  # T-bills did not lose value in any year

    data = {
        "asOf": f"{a.end}-12-31",
        "overrides": [f"{k} {y}: {v} ({src})" for (k, y), (v, src) in OVERRIDES.items() if y in years],
        "drawdowns": drawdowns,
        "start": START,
        "end": a.end,
        "classes": old.get("classes", {}),
        "blend": old.get("blend", {"key": "SF", "weights": {"LC": 0.6, "FI": 0.4}}),
        "returns": {k: {str(y): round(s[y], 6) for y in years} for k, s in returns.items()},
        "notes": old.get("notes", []),
        "proxies": {k: [list(l) for l in v] for k, v in PROXIES.items()} | {"CA": [["Damodaran 3-month T-bill", None, None]]},
    }
    OUT.write_text(json.dumps(data, indent=1))

    # ---- summary of the newest year
    w = data["blend"]["weights"]
    last = {k: s[a.end] for k, s in returns.items()}
    last[data["blend"]["key"]] = sum(last[k] * wt for k, wt in w.items())
    print(f"\nWrote {OUT.name}: {START}-{a.end}. {a.end} ranking:")
    for i, (k, v) in enumerate(sorted(last.items(), key=lambda kv: -kv[1]), 1):
        print(f"  {i}. {k:3} {v:6.1f}%")
    print("\nNext: run check_claims.py to confirm the page's written sentences still hold.")


if __name__ == "__main__":
    main()
