# Advice checklist (`/advice-checklist`)

"Where good advice earns its keep": a two-page, letter-size checklist of twenty questions, built on Vanguard's Advisor's Alpha research. Free for subscribers, gated the same way as The Long View.

| File | What it is |
|---|---|
| `checklist.html` | The checklist itself. Edit the wording here. |
| `build.js` | Renders the PDF to `/downloads/ac-7d41e2b9c3/`, adds a clickable Yes / Not yet field over every printed box, and writes the two page previews to `/images/`. Fails if a page overflows, the letterhead drifts, or a question lacks its fields. |
| `build_pages.py` | Writes `/advice-checklist.html` and `/advice-checklist-download.html`, taking head, nav and footer from the Long View pages. |

## Rebuild

Needs Playwright (preinstalled) and pdf-lib for the clickable boxes: `npm install -g pdf-lib@1.17.1`.

```
node _build/advice-checklist/build.js
python3 _build/advice-checklist/build_pages.py
```

## How the gate works

The landing page uses Kit form 9657065 with a redirect to `/advice-checklist-download` (noindex). The PDF lives under an unlisted folder name, the same light gate as The Long View. Subscribers from this form are not tagged separately in Kit; add a tag rule on the form or an automation keyed to the redirect if you want to tell them apart.

Vanguard figures used: about 3% a year overall, behavioral coaching up to 2% or more (2025 edition). Check them against Vanguard's current paper before any revision.
