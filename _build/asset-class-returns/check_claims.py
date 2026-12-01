#!/usr/bin/env python3
"""Check that the sentences written into index.html still match returns.json.

The page recalculates its numbers by itself, but a few sentences are fixed text.
Run this after update_returns.py:

    python3 check_claims.py            # looks for returns.json and index.html here
    python3 check_claims.py path/to/folder

Each line prints OK, or CHANGED with the sentence to rewrite and the new facts.
"""
import json, sys
from pathlib import Path

folder = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).resolve().parent)
D = json.loads((folder / "returns.json").read_text())
page = (folder / "index.html").read_text()

years = [str(y) for y in range(D["start"], D["end"] + 1)]
R = {k: {y: v for y, v in s.items()} for k, s in D["returns"].items()}
B = D["blend"]["key"]
R[B] = {y: sum(w * R[k][y] for k, w in D["blend"]["weights"].items()) for y in years}
rank = {y: sorted(R, key=lambda k: -R[k][y]) for y in years}
names = {k: c["name"] for k, c in D["classes"].items()}
results = []


def check(label, ok, sentence, detail):
    results.append(ok)
    print(("OK       " if ok else "CHANGED  ") + label)
    if not ok:
        print(f"         Sentence: {sentence}")
        print(f"         Now true: {detail}")


# 1. Header: its numbers (leader changes, 60/40 return, volatility share) are computed by the page itself.

# 2. Cost of chasing: "that left you with less than half of what the simple 60/40 portfolio earned."
def grow(pick):
    v = 1000.0
    for i in range(1, len(years)):
        v *= 1 + R[pick(i)][years[i]] / 100
    return v
assets = [k for k in D["returns"]]
chase = grow(lambda i: max(assets, key=lambda k: R[k][years[i - 1]]))
hold = grow(lambda i: B)
check("Winner-chaser ended with less than half of the 60/40", chase < hold / 2,
      "cost of chasing: “left less than half of what the simple 60/40 portfolio earned”",
      f"chaser ${chase:,.0f} vs 60/40 ${hold:,.0f} ({chase / hold:.0%} of it)")

# 3. By the numbers: "for all but bonds, that was the 2007–2009 financial crisis."
dd = D.get("drawdowns", {})
odd = [names[k] for k, d in dd.items()
       if k not in ("FI", "CA") and not (d["trough"] and "2007" <= d["trough"][:4] <= "2009")]
bonds_crisis = dd.get("FI", {}).get("trough") and "2007" <= dd["FI"]["trough"][:4] <= "2009"
check("Every max drawdown but bonds fell in 2007–2009", not odd and not bonds_crisis,
      "by the numbers note: “for all but bonds and cash, that was the 2007–2009 financial crisis.”",
      "; ".join(f"{names[k]}: {d['peak']} to {d['trough']} ({d['dd']}%)" for k, d in dd.items() if d["peak"]))

# 4. Sources footnote names every fund the data now uses.
tickers = sorted({leg[0] for legs in D.get("proxies", {}).values() for leg in legs if leg[0].isupper() and " " not in leg[0]})
missing = [t for t in tickers if t not in page]
check("Sources footnote names every fund used", not missing,
      "footer: the “Sources.” paragraph", f"add {missing}")

# 4b. Explainer: "The bigger the swings, the wider the gap." The asset class with the widest
# average-vs-annualized gap should be the most volatile one.
import statistics as _S
def _gap_vol(k):
    v = [R[k][y] for y in years]; g = 1.0
    for x in v: g *= 1 + x / 100
    return _S.mean(v) - ((g ** (1 / len(v)) - 1) * 100), _S.stdev(v)
gv = {k: _gap_vol(k) for k in D["returns"]}
widest = max(gv, key=lambda k: gv[k][0]); most_vol = max(gv, key=lambda k: gv[k][1])
check("Widest average-vs-annualized gap belongs to the most volatile class", widest == most_vol,
      "explainer: “The bigger the swings, the wider the gap.”",
      f"widest gap {names[widest]} ({gv[widest][0]:.1f} pts); most volatile {names[most_vol]} ({gv[most_vol][1]:.1f}%)")

# 5. Headline: "A quarter century of winners and losers" needs exactly 25 years.
check("Window is exactly 25 years (headline says a quarter century)", len(years) == 25,
      "headline: “A quarter century of winners and losers”",
      f"{len(years)} years ({D['start']}–{D['end']}); rerun update_returns.py without --start, or retitle")

# 6. Sources footnote should not name a fund the window no longer uses (e.g. a splice year that rolled off).
def used(leg):
    y0, y1 = leg[1] or D["start"], leg[2] or D["end"]
    return not (y1 < D["start"] or y0 > D["end"])
idle = sorted({leg[0] for legs in D.get("proxies", {}).values() for leg in legs
               if leg[0].isupper() and " " not in leg[0] and not used(leg) and leg[0] in page})
check("Sources footnote names only funds still in the window", not idle,
      "footer: the “Sources.” paragraph",
      f"remove {idle} and the years they covered")

# 7. Header and footnotes describe the right number of years.
check("Grid width still fits the years shown", len(years) <= 27,
      "index.html CSS: .quilt.wide{min-width:1320px}",
      f"{len(years)} years now; raise min-width by about 50px per year past 25, or roll --start forward")

# 8. By-the-numbers heading: "Every stock asset class lost more than half at its worst. The 60/40 lost 31%."
_dd = D["drawdowns"]
_stocks = ["LC", "SC", "DM", "EM", "RE"]
check("Every stock class's max drawdown exceeds 50%, and the 60/40's rounds to 31%",
      all(_dd[k]["dd"] < -50 for k in _stocks) and round(-_dd["SF"]["dd"]) == 31,
      "by-the-numbers heading: “Every stock asset class lost more than half at its worst. The 60/40 lost 31%.”",
      ", ".join(f"{names[k]} {_dd[k]['dd']:.1f}%" for k in _stocks + ["SF"]))

print()
print("All written sentences still hold." if all(results) else "Rewrite the CHANGED sentences in index.html before publishing.")
sys.exit(0 if all(results) else 1)
