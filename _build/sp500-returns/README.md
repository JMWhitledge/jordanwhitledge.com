# S&P 500 returns by year (`/sp500-returns`)

"Stocks rose in nearly three of every four years": every calendar year of the S&P 500 since 1928, stacked as a tile in 10-point bands from below −40% to +50% and above, with notes on five famous years, the year after a down year, the pattern across eras, and how rare the average year is. Free, not gated. This folder is not served (`_build` is in `.vercelignore`).

| File | What it is |
|---|---|
| `index.html` | The chart source, identical to the claude.ai version. Edit the chart here. |
| `returns.json` | The data: S&P 500 total returns (dividends included) by calendar year, from Damodaran (NYU Stern). |
| `update_returns.py` | Downloads Damodaran's `histretSP.xls` and rewrites `returns.json`. |
| `check_claims.py` | Confirms the fixed wording (headline, year notes, "nearly two-thirds", etc.) still matches the data. Every number on the page is computed from the data. |
| `build_page.py` | Wraps the chart in the site's head, nav and footer (taken from `long-view.html`, minus the Long View's own chart script) and writes `/sp500-returns.html` and `/data/sp500-returns.json`. |
| `render_site_check.js` | Renders the built page at 390, 1160 and 1440px and reports errors or overflow. |
| `og.html`, `make_images.js` | Build the link-preview image (`/images/sp500-returns-social.jpg`, 1200x630, letterhead checked) and the Resources thumbnail (`/images/sp500-returns-thumb.jpg`, 900x518). |

## Each January (after Damodaran posts the new year)

```
cd _build/sp500-returns
python3 update_returns.py
python3 check_claims.py
cd ../..
python3 _build/sp500-returns/build_page.py
node _build/sp500-returns/render_site_check.js
node _build/sp500-returns/make_images.js
```

Check the newest year against S&P's published total return, update `lastmod` for `/sp500-returns` in `sitemap.xml`, republish the claude.ai version from `index.html` and `returns.json`, review on a preview branch, and merge to `main` on Jordan's say.

## Notes

- Bands include their lower edge (a year at exactly +10% sits in +10% to +20%). Years below −40% and at +50% or above sit in the two end bands.
- Before 1957 the index is its 90-stock predecessor; the footer says so.
- The year notes are fixed text in `NOTES` in `index.html`; `check_claims.py` covers them.
- The "year after a down year" panel is descriptive history, not a timing signal; keep the wording that way.
