# Jordan M. Whitledge — Site Build Package

Personal-brand site for Jordan M. Whitledge, deploying to **Squarespace 7.1 (Fluid Engine)** at jordanwhitledge.com. Package contains hand-built HTML to paste into Squarespace Code Blocks plus a full-site visual preview.

## Compliance posture (do not violate)

The site positions Jordan as an **educator and thought leader**, not as someone soliciting clients. This is a hard rule for every piece of content:

- Use "professional inquiries" — never "become a client" or anything resembling client solicitation
- Every calculator gets an "educational purposes only, not personalized advice" disclaimer
- Tone: calm, confident, clear. Evidence over hype. Warm but professional.
- When introducing a critique of the industry (e.g., fee impact), include a counter-balancing acknowledgment that real advisors deliver real value — keeps the educator-first framing intact

## Brand specs

**Source of truth:** the live site is a static site on Vercel (main branch deploys), and `styles.css` `:root` holds the current tokens. Check it before styling anything new; the values below mirror it as of Nov 2026.

**Colors** (CSS vars used throughout):
- `--navy: #1B2A4A` · `--navy-deep: #111D33` · `--navy-light: #243658`
- `--gold: #B5823F` · `--gold-light: #D6AF72` · `--gold-hover: #916835`
- `--paper: #F8F3EA` (page background) · `--warm-gray: #ECE2CE` · `--charcoal: #46403A` · `--slate: #6F675C`

**Fonts** (Google Fonts, loaded in each page head):
- `'Newsreader', Georgia, serif` — headings, wordmark, essays (`--heading`, `--essay`).
- `'Source Sans 3', sans-serif` — body, UI, buttons (`--body`).
- The earlier Playfair Display / DM Sans / #C5A55A system is retired; don't use it.

**Brand element:** thin gold rule (1–2px tall, 36–48px wide) under section titles. Not under the nav wordmark (removed Nov 2026 at Jordan's request). Ties the design system together — use it.

**Name:** always include middle initial — "Jordan M. Whitledge"
**Domain (displayed text):** write it as "JordanWhitledge.com" (capitalized for readability); keep actual URLs and emails lowercase.
**Tagline:** "Common Sense Finance, Uncommon Wealth"
**Credentials:** CFA® charterholder, CFP® professional, MBA, Adjunct Professor of Economics

## Letterhead: name and credentials (applies to everything, every time)

Jordan set this standard and should never have to ask for it again. It applies to the site header, every chart, poster, download, PDF, checklist, social image, and claude.ai version, and to every page of a multi-page piece, including continuation bands.

- **Wording, exactly:** `Jordan M. Whitledge` on one line; `CFA®, CFP®, Adjunct Professor of Economics` beneath it (® as `<sup>`, set upright at .55em).
- **Name:** Newsreader, regular weight, white on the navy band.
- **Credentials:** Newsreader *italic*, `--gold-light`, opacity .9. Not sans-serif, not a gray or cream color.
- **No gold rule** between the name and the credentials (removed Nov 2026).
- **Flush left** within its block, sitting on the right side of a header band. Never right-aligned text.
- **Baselines:** the name sits on the headline's baseline and the credentials on the subtitle's first-line baseline. Align them in code (see `alignMark()` in `_build/asset-class-returns/index.html` and `_build/advice-checklist/checklist.html`), not by eye. Keep the headline on one line so the stack stays compact.
- **Reference implementations:** the site nav (`.nav-name` / `.nav-creds` in `styles.css`), the Long View poster (`.pt-mark` in `long-view-src/poster.html`), the advice checklist. Copy from these; do not restyle.
- **Builds enforce it:** `_build/advice-checklist/build.js` fails if the letterhead drifts. Add the same check to any new build script.

## Charts on the site

- **The Long View** (`/long-view`): subscriber-gated poster (see Decisions locked in on the session-close branch).
- **A quarter century of winners and losers** (`/asset-class-returns`, live Dec 1, 2026): eight asset classes and a simple 60/40 portfolio ranked by calendar-year return over a **rolling 25-year window** (2001–2025 now), with the cost of chasing last year's winner, the spread of single years, and "By the numbers" (Sharpe, max drawdown, $1,000 became). Free, not gated; poster PDF/PNG download from the hero. Card on Resources under The Long View.
  - **Edit the source, not the built page.** Sources and scripts live in `_build/asset-class-returns/` (README there). `build_page.py` wraps the chart in the site chrome taken from `long-view.html`; `build_poster.js` builds the poster in the Long View poster format. Data: `/data/asset-class-returns.json`.
  - **Data method:** real-fund proxies from Yahoo Finance (VFINX, IWM, EFA, EEM, VNQ from 2005, VWEHX, VBMFX; early-year splices), T-bills from Damodaran. Yahoo's mutual fund feed had errors (missing distributions, a doubled dividend, a stale price), found by an independent audit; five fund-years use published returns (`OVERRIDES` in `update_returns.py`) and each January's new year is cross-checked against sister share classes. Numbers were confirmed by an independent clean-room rebuild (833 of 833 match).
  - **Wording Jordan rejected:** "the 60/40 never finished first or last" (true by construction) and "repeated only 3 times" (what chance predicts). Say "simple 60/40 portfolio," not "plain." Sharpe is labeled simplified; drawdown is month-end; the cost-of-chasing panel opens as "a hypothetical test."
  - **Average year vs. annualized return:** an explainer section answers the question readers ask when comparing the range chart (average year) with the table (annualized return). Its numbers are computed from the data; `check_claims.py` confirms the widest gap still belongs to the most volatile class.
  - **Letterhead on the poster and claude.ai header:** set like the Long View poster, flush left, name on the headline's baseline, credentials on the subtitle's (poster: fixed spacing in `build_poster.js`; page: `alignMark()`).
  - **Annual update:** each January via the `asset-class-chart-update` skill: update data, `check_claims.py`, rebuild page and poster, preview on a branch, go live on his say.
- **Layout check for charts:** test at ~1160px (Jordan's laptop width) as well as phone and 1440. His name and credentials stay on the right of a chart's header band; all years must show without sideways scrolling.

## Platform constraints (Squarespace Code Blocks)

Every block file is **self-contained** and pasted into a Squarespace Code Block:
- Structure: `<style>…</style><div>…</div><script>…</script>`
- **No** `<html>`, `<head>`, or `<body>` tags
- **No external JS libraries** — vanilla JS only (calculators use IIFEs + native DOM/SVG)
- Fonts come from Squarespace's Google Fonts integration; don't reload them in block files

**What gets added separately as native Squarespace blocks (not code):**
- Newsletter Block — under home newsletter section + resources lead magnet
- Form Block — contact page (Name, Email, Subject dropdown [Speaking / Media / Educational Partnership / Professional Inquiry / Other], Message), lead magnet email capture
- Image Block — headshot on About page
- Native Blog page — "The Brief" at `/the-brief`

## File conventions

```
blocks/NN-<name>.html               Section blocks (01–12, ship to Squarespace)
blocks/_v2-deferred/calc-*.html     v2 work, parked. Don't paste into Squarespace yet.
JMW_Site_Design_Reference.html  Visual reference (not for prod)
JMW_Site_Build_Handoff.html                Builder documentation
nav-options-preview.html                   Working scratch (deletable; led to Option B nav)
hero-options-preview.html                  Working scratch (deletable; led to keeping current hero)
v2-brief.md                                Architectural north star for v2 rebuild
CLAUDE.md                                  This file
```

## Decisions locked in

- **Email:** `jordan.whitledge@icloud.com` — placeholder until iCloud+ Custom Email Domain routes `jordan@jordanwhitledge.com` to his iCloud inbox. When set up, swap one `mailto:` line in `11-contact.html` and the preview footer.
- **LinkedIn:** `https://www.linkedin.com/in/jordanwhitledge/`
- **Calculators:** **deferred to v2.** Resources page in v1 is just the lead magnet. The Fee Impact prototype is preserved in `blocks/_v2-deferred/`. URL pattern reserved as `/calculators/<slug>` for when v2 happens.
- **Nav:** Option A "Letterhead" (Nov 2026, replaced Option B) — single deep-navy bar; wordmark "Jordan M. Whitledge" with `CFA®, CFP®, Adjunct Professor of Economics` set beneath in small gold italic serif (no accent rule, no separate credential strip). Title-case nav links; Subscribe is an outlined gold button. Credentials stay visible on mobile.
## Outstanding work

v1 site is content-complete. Remaining items are user-side (assets, page creation in Squarespace) — see "Pending user input" below.

## Pending user input

- **Headshot** — preview markup expects `headshot.jpg` at project root for local rendering. For Squarespace prod, upload via Image Block on About page.
- **Custom domain email** — when iCloud+ Custom Email Domain is configured, swap `mailto:` line in `11-contact.html` and preview footer.
- **Lead magnet** — built Dec 2026 as "Where Good Advice Earns Its Keep" (renamed from "The Advisor's Alpha Checklist"; the speaking talk keeps the Advisor's Alpha title). Gated at `/advice-checklist` with the same Kit form (9657065) as The Long View, redirecting to the noindex `/advice-checklist-download`. Source and build steps: `_build/advice-checklist/README.md`. Route content changes through DCM compliance.
- **Privacy Policy + Disclaimers content** — Squarespace pages at `/privacy`, `/disclaimers`
- **Squarespace pages to create** so internal links don't 404: `/the-brief`, `/privacy`, `/disclaimers`, `/about`, `/speaking`, `/teaching`, `/reading`, `/resources`, `/contact`

## Deferred / parking lot (v2 candidates)

Explicitly cut from v1 scope. Revisit after launch when analytics show what visitors actually engage with:

- **Interactive calculators** — 6 planned (Fee Impact, Retirement Readiness, Portfolio Visualizer, Tax-Loss Harvesting, Roth Conversion, Social Security). Fee Impact prototype preserved in `blocks/_v2-deferred/calc-fee-impact.html` — pattern is locked, just rehydrate when ready. URL pattern: `/calculators/<slug>`.
- **Worksheet downloads** — Goal Planning, Net Worth, Cash Flow, Interview an Advisor, Tax Drag Audit, Financial Wellness Assessment. Pattern: gated PDFs at `/resources/<slug>`.
- **IA simplification** — 8 nav items → 5 max; consolidate Speaking + Teaching; demote Reading.
- **Homepage cut** — current home has 12 sections; v2 target is 3–4 (hero / one editorial proof / trust strip / newsletter signup). Everything else lives on dedicated pages.
- **Conversion focus** — pick newsletter as the single primary CTA across the entire site.
- **Newsletter archive** displayed on-site (read 3 past issues before subscribing).
- **Replace "What You'll Find" feature grid** with actual editorial content (essay excerpt, reader quote).
- **Reading list promotion** — instead of putting on homepage scroll (would bloat it), heavily link from (a) one editorial line in About: "*See the full list of books I recommend most*", and (b) "From the reading list" sidebar/footnote on Brief articles when relevant.
- **Split Resources** into "Free Tools" (no gate, trust-building) vs "Get the Guide" (email-gated).

## v2 platform direction (in motion)

Jordan is actively planning to move off Squarespace.

- **Recommended:** **Framer**. Reasoning: visual editor he can manage himself; calculators in v2 can be built as embedded components (no separate hosting); typography control is best-in-class among visual builders; de facto choice for indie thought leaders / writers in 2024–25; easy migration from Squarespace.
- **Runner-up:** Webflow (more CMS power, slightly steeper curve).
- **Skip:** Ghost (too writing-only, weak for marketing pages); custom Astro/Vercel route (devs only).

## v2 design decisions made (for the rebuild brief)

- **Hero H1:** **stays "Common Sense Finance. Uncommon Wealth."** — brand equity beats category-generic critique. Don't change.
- **"Most financial advice is sold, not taught. I take the opposite approach."** — relocate from About bio to the **About page H1** (or as a pull-quote/subhead on the About section of homepage). Too good a line to keep buried.
- **Reading list strategy:** dedicated /reading page (not on homepage scroll), heavily linked from About + Brief contexts.
- **Nav treatment:** Option A letterhead (see Decisions locked in).
- **Brand tagline "Good things come to those who start.":** wired into the newsletter section as an italic serif lead-in above the eyebrow. Lives in `blocks/04-home-newsletter.html` and the design reference newsletter section. In v2 consider expanding placement (footer signature, About page, etc.) once the line proves itself in context.
