# Asset class returns chart (`/asset-class-returns`)

"A quarter century of winners and losers": eight asset classes and a simple 60/40 portfolio ranked by calendar-year return over a rolling 25-year window. This folder is not served (`_build` is in `.vercelignore`).

| File | What it is |
|---|---|
| `index.html` | The chart source, identical to the claude.ai version. Edit the chart here. |
| `returns.json` | The data, written by `update_returns.py`. |
| `update_returns.py` | Pulls fund returns (Yahoo Finance) and T-bills (Damodaran), applies published-return overrides, cross-checks sister share classes, writes `returns.json`. |
| `check_claims.py` | Confirms every fixed sentence in `index.html` still matches the data. |
| `build_page.py` | Wraps the chart in the site's head, nav and footer (taken from `long-view.html`) and writes `/asset-class-returns.html` and `/data/asset-class-returns.json`. |
| `render_site_check.js` | Renders the built page at 390, 1160 and 1440px and reports errors or overflow. |
| `build_poster.js` | Builds the downloadable poster, `/downloads/asset-class-returns.pdf` and `.png`, in the Long View poster format (2,000 px wide; PNG at 2x). |
| `make_images.js` | Rebuilds the Resources card thumbnail and the link-preview image. |

## Each January

```
cd _build/asset-class-returns
python3 update_returns.py
python3 check_claims.py
cd ../..
python3 _build/asset-class-returns/build_page.py
node _build/asset-class-returns/render_site_check.js
node _build/asset-class-returns/make_images.js   # then convert the PNGs to the two JPGs in /images
node _build/asset-class-returns/build_poster.js
```

Then update the `lastmod` date for `/asset-class-returns` in `sitemap.xml`, review on a preview branch, and merge to `main`. The `asset-class-chart-update` skill runs these steps.

## Notes

- The page reads its numbers from `/data/asset-class-returns.json` and computes rankings, statistics and the header description itself.
- Data method, proxies, the five published-return overrides and the December 2026 independent audit are described in the footnotes on the page and in `update_returns.py`.
- Public material: route changes through DCM compliance before merging. The cost-of-chasing panel is hypothetical performance.
