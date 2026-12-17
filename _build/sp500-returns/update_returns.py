#!/usr/bin/env python3
"""Refresh returns.json from Damodaran's historical returns workbook (published each January).

  pip install pandas xlrd
  python3 update_returns.py            # downloads histretSP.xls
  python3 update_returns.py file.xls   # or reads a saved copy

Reads the 'Returns by year' sheet, column 'S&P 500 (includes dividends)', from 1928 on.
Prints the newest years so they can be checked against S&P's published total return.
"""
import json, sys, tempfile, urllib.request
from datetime import date
from pathlib import Path
import pandas as pd

URL = "https://pages.stern.nyu.edu/~adamodar/pc/datasets/histretSP.xls"
HERE = Path(__file__).resolve().parent
src = sys.argv[1] if len(sys.argv) > 1 else None
if not src:
    src = Path(tempfile.gettempdir()) / "histretSP.xls"
    urllib.request.urlretrieve(URL, src)
df = pd.read_excel(src, sheet_name="Returns by year", header=None)
hdr = df.index[df.iloc[:, 0].astype(str).str.strip() == "Year"][0]
col = [i for i, c in enumerate(df.iloc[hdr]) if str(c).startswith("S&P 500 (includes dividends)")][0]
rows = []
for y, r in zip(df.iloc[hdr + 1:, 0], df.iloc[hdr + 1:, col]):
    try:
        y = int(y)
    except (TypeError, ValueError):
        break
    if 1928 <= y <= 2100 and pd.notna(r):
        rows.append([y, round(float(r) * 100, 2)])
assert rows[0] == [1928, 43.81], rows[0]
out = {"source": "Aswath Damodaran, NYU Stern School of Business, Historical Returns on Stocks, Bonds and Bills (histretSP.xls), S&P 500 including dividends",
       "updated": pd.Timestamp(df.iloc[0, 1]).date().isoformat() if str(df.iloc[0, 0]).startswith("Date updated") else date.today().isoformat(), "start": rows[0][0], "end": rows[-1][0], "returns": rows}
lines = ",\n".join(f"  [{y},{r}]" for y, r in rows)
head = json.dumps({k: v for k, v in out.items() if k != "returns"}, indent=1)[:-2]
text = head + ',\n "returns": [\n' + lines + "\n ]\n}"
(HERE / "returns.json").write_text(text + "\n")
print(f"Wrote returns.json: {rows[0][0]}–{rows[-1][0]}, {len(rows)} years. Newest: {rows[-3:]}")
