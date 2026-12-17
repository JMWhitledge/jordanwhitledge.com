#!/usr/bin/env python3
"""Confirm the fixed sentences in index.html still match returns.json. Run after adding a year.
Every number on the page is computed from the data; these checks cover the words that are not."""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
R = json.loads((HERE / "returns.json").read_text())["returns"]
html = (HERE / "index.html").read_text()
v = {y: r for y, r in R}
ranked = sorted(R, key=lambda x: x[1])
ok = True
def check(cond, msg):
    global ok
    print(("ok    " if cond else "FAIL  ") + msg)
    ok &= bool(cond)
up = [r for r in v.values() if r > 0]; dn = [r for r in v.values() if r < 0]
check(0.70 <= len(up) / len(v) <= 0.76, f"Headline 'nearly three of every four years': {len(up)}/{len(v)} = {len(up)/len(v):.1%}")
check(ranked[0][0] == 1931, "1931 is the worst year on record")
check(ranked[1][0] == 2008, "2008 is the second-worst year on record")
check(ranked[-1][0] == 1954, "1954 is the best year on record")
check(v[1987] > 0, "1987 ended with a gain")
check(v[2022] < 0, "2022 was a down year")
big = [y for y, r in v.items() if r < -20]
check(len(big) == 6 and sum(1 for y in big if 1929 <= y <= 1939) == 3, f"Three of the six losses worse than 20% came in the Depression: {big}")
since = {y: r for y, r in v.items() if y >= 2000}
check(sorted(y for y, r in since.items() if r < 0) == [2000, 2001, 2002, 2008, 2018, 2022] or "three of its six losses" not in html,
      "Since 2000: six down years, three of them large (2002, 2008, 2022)")
avg = lambda a: sum(a) / len(a)
check(18 <= avg(up) <= 22 and -15 <= avg(dn) <= -10, "'typical good year near +20%, bad year −10% to −15%'")
nxt = [v[y + 1] for y in v if v[y] < 0 and y + 1 in v]
check(abs(avg(nxt) - avg(list(v.values()))) < 3 and abs(sum(r > 0 for r in nxt) / len(nxt) - len(up) / len(v)) < 0.08,
      "Year after a down year is 'about the same as any year'")
wide = sum(1 for r in v.values() if r > 20 or r < 0)
check(0.6 <= wide / len(v) <= 0.7, f"'Nearly two-thirds' ended above +20% or below zero: {wide}/{len(v)}")
raise SystemExit(0 if ok else 1)
