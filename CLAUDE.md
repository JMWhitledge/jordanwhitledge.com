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
**Domain (displayed text):** write it as "JordanWhitledge.com" (capitalized for readability); keep actual URLs and emails lowercase. The about-me and whitledge-carousel skills were updated to match (Dec 2026); carousel cards now show it in mixed case, not all caps.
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
- **One exception (Dec 18, 2026, Jordan's call):** the tax-loss harvesting guide PDF copies the layout of a guide he liked, with no letterhead stack: "Jordan M. Whitledge, CFA®, CFP®" (no teaching title) in the cover's top line, JordanWhitledge.com in a running head. Leave it that way; see `_build/tax-loss-harvesting/README.md`.

## Charts on the site

- **Resources page layout (Dec 2026):** editorial catalogue on one paper ground: page header, then two ruled blocks with a left rail for the section label ("Guides and charts", "The reading list") and content on the right. Guides are ruled rows (900x518 image, label "Type · Free" or "Type · Free for subscribers", serif title, one line, action). Books are set like a bibliography: small gold category label, title / author / note in three columns. Add a new guide as another row; don't add cards, colored bands or promo blocks. Book picks and notes are Jordan's; don't rewrite them. No more than six books (two rows) per category; cut in Dec 2026: Where Are the Customers' Yachts?, Expected Returns, How to Retire, Against the Gods (Jordan kept Liar's Poker).

- **The Long View** (`/long-view`): interactive charts free on the page (Dec 3, 2026, Jordan's call), one section per lesson: growth of $1,000 (as reported / after inflation toggle), rolling-period risk, bull and bear markets, CAPE, inflation and T-bills, then the tables. Hover or tap shows each year. Only the print-ready poster PDF stays subscriber-gated. **Edit the source, not the built page:** `long-view-src/page/` (`lv_body.html`, `lv.css`, `lv.js`), then `python3 long-view-src/page/build_page.py`, which splices them into `long-view.html` between `LV:` markers, thins the daily bull/bear paths to weekly, and fails if an approved headline fact goes missing. Section headlines are the five approved lessons; recheck their numbers against `long-view-src/data/out.json` when the data is updated.
- **A quarter century of winners and losers** (`/asset-class-returns`, live Dec 1, 2026): eight asset classes and a simple 60/40 portfolio ranked by calendar-year return over a **rolling 25-year window** (2001–2025 now), with the cost of chasing last year's winner, the spread of single years, and "By the numbers" (Sharpe, max drawdown, $1,000 became). Free, not gated; poster PDF/PNG download from the hero. Card on Resources under The Long View.
  - **Edit the source, not the built page.** Sources and scripts live in `_build/asset-class-returns/` (README there). `build_page.py` wraps the chart in the site chrome taken from `long-view.html`; `build_poster.js` builds the poster in the Long View poster format. Data: `/data/asset-class-returns.json`.
  - **Data method:** real-fund proxies from Yahoo Finance (VFINX, IWM, EFA, EEM, VNQ from 2005, VWEHX, VBMFX; early-year splices), T-bills from Damodaran. Yahoo's mutual fund feed had errors (missing distributions, a doubled dividend, a stale price), found by an independent audit; five fund-years use published returns (`OVERRIDES` in `update_returns.py`) and each January's new year is cross-checked against sister share classes. Numbers were confirmed by an independent clean-room rebuild (833 of 833 match).
  - **Wording Jordan rejected:** "the 60/40 never finished first or last" (true by construction) and "repeated only 3 times" (what chance predicts). Say "simple 60/40 portfolio," not "plain." Sharpe is labeled simplified; drawdown is month-end; the cost-of-chasing panel opens as "a hypothetical test."
  - **Average year vs. annualized return:** an explainer section answers the question readers ask when comparing the range chart (average year) with the table (annualized return). Its numbers are computed from the data; `check_claims.py` confirms the widest gap still belongs to the most volatile class. Wording settled with Jordan: the gap comes from year-to-year variation (not losses alone; the 50%/100% example is an illustration), and the annualized return is "the rate at which $1,000 left alone actually compounded," not "what an investor earned" (an investor's own return depends on the timing of money in and out).
  - **Letterhead on the poster and claude.ai header:** set like the Long View poster, flush left, name on the headline's baseline, credentials on the subtitle's (poster: fixed spacing in `build_poster.js`; page: `alignMark()`).
  - **Annual update:** each January via the `asset-class-chart-update` skill: update data, `check_claims.py`, rebuild page and poster, preview on a branch, go live on his say.
- **The S&P 500, year by year** (`/sp500-returns`, built Dec 17, 2026): every calendar year since 1928 stacked by total return in 10-point bands (below −40% to +50% and above), up vs. down year averages, notes on 1931, 1954, 1987, 2008 and 2022, the year after a down year, eras table, and "the average year is rare." Total return (dividends included), Jordan's call; data from Damodaran. Free, no poster. Row on Resources after the asset-class chart. **Edit the source** in `_build/sp500-returns/` (README there); `check_claims.py` guards the fixed wording. Annual update each January with the other charts.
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
- **Homepage (Dec 2026):** credentials stated once below the header (About paragraph only; hero sentence opens "I advise families…"); no credentials strip; no small gold all-caps section labels or hero dash-and-dots eyebrow; gold italic reserved for the hero's "Uncommon Wealth." (About heading's second line is plain white).
- **Footer (Dec 2026):** compact three lines on every main page — name + tagline left, six page links in one row right; disclaimer; © · Privacy · Disclaimers with LinkedIn once. No "Pages/Connect" labels, no duplicate LinkedIn or Subscribe links. (Privacy/Disclaimers keep their own one-line footer.)
- **The Long View poster is subscriber-gated (Dec 2026; the charts themselves went free on the page Dec 3):** `/long-view` shows the interactive charts and a Kit form (9657065) whose `after_subscribe` redirects to `/long-view-download` (noindex, unlisted). Poster files live in `downloads/lv-5a6c17b63a/`; old `/downloads/the-long-view.{pdf,png}` redirect to the form via `vercel.json`. Soft gate by design. If Kit shows a message instead of redirecting, set the form's "After subscribing" redirect in Kit.
- **Reading list (Resources `#reading`):** 25 books in four groups (Investing & Markets 9, Behavioral Finance & Decision-Making 6, History & Economics 7, Work & Character 3), curated title by title with Jordan in Dec 2026. Add or remove only with his say; no single-book groups.
- **Resources:** worksheets and the "calculators coming soon" line removed (Dec 2026) — no placeholder promises on the live site. The Advisor's Alpha Checklist "Coming soon" card remains pending his decision.
- **Each main page has exactly one `<h1>`** (About, The Brief, Speaking, Teaching, Resources, plus pages that already had one). Styling comes from classes, so tag changes don't alter looks.
- **Link previews (Dec 2026):** the headshot is no longer used as a share image. The home page, About, Resources, The Brief, Speaking, Teaching, Contact and Subscribe (and `the-brief/_TEMPLATE.html`) use `/images/site-share.jpg` (1200x630: navy field, thin gold frame, "Common Sense Finance. *Uncommon Wealth.*", letterhead bottom left, JordanWhitledge.com bottom right). Jordan chose the card for About too. Source: `_build/site-og/og.html`; rebuild with `node _build/site-og/render.js` (checks the letterhead). Pages with their own card (Long View, checklist, asset-class returns, Brief issues) keep theirs. New Brief issues should get their own card in `the-brief/og/`. Apps cache previews: use LinkedIn Post Inspector, or add `?v=2` to a link, to see a change at once.
- **Industry critiques are balanced** on About and Teaching (Dec 2026 rewrites credit good advisors/educators), per the compliance posture.

## Outstanding work

Open site items from the Dec 2026 review (see `logs/sessions/2026-12-01-header-homepage-footer-resources.md`):
- About page: remove the credentials strip (its "Certified Financial Planner™" wording also doesn't match CFP Board's current mark style).
- Inner pages: remove small gold all-caps section labels and extra gold italics to match the homepage.
- Decide the Advisor's Alpha Checklist "Coming soon" card: finish it or remove it.
- Homepage: replace "New here? Three ways in." cards with a real essay excerpt (Jordan to pick the excerpt).
- Rebuild the Long View poster/social images and the Red, Blue, and Green share image so they show "JordanWhitledge.com".

v1 site is content-complete. Remaining items are user-side (assets, page creation in Squarespace) — see "Pending user input" below.

## Pending user input

- **Headshot** — preview markup expects `headshot.jpg` at project root for local rendering. For Squarespace prod, upload via Image Block on About page. Not used for link previews (see Link previews).
- **Custom domain email** — when iCloud+ Custom Email Domain is configured, swap `mailto:` line in `11-contact.html` and preview footer.
- **Lead magnet** — live Dec 1, 2026 as "Where Good Advice Earns Its Keep" (renamed from "The Advisor's Alpha Checklist"; the speaking talk keeps the Advisor's Alpha title). Gated at `/advice-checklist` with the same Kit form (9657065) as The Long View, redirecting to the noindex `/advice-checklist-download`. Source and build steps: `_build/advice-checklist/README.md`. Twenty Yes / Not yet lines with clickable PDF boxes; Jordan rejected risk questionnaires (do not add one), absolute wording ("never," "every fee," a fixed % decline), knocks on investment choices or income investing, and a QR code. Route content changes through DCM compliance.
- **Privacy Policy + Disclaimers content** — Squarespace pages at `/privacy`, `/disclaimers`
- **Squarespace pages to create** so internal links don't 404: `/the-brief`, `/privacy`, `/disclaimers`, `/about`, `/speaking`, `/teaching`, `/reading`, `/resources`, `/contact`

## Deferred / parking lot (v2 candidates)

Explicitly cut from v1 scope. Revisit after launch when analytics show what visitors actually engage with:

- **Interactive calculators** — 6 planned (Fee Impact, Retirement Readiness, Portfolio Visualizer, Tax-Loss Harvesting, Roth Conversion, Social Security). Fee Impact prototype preserved in `blocks/_v2-deferred/calc-fee-impact.html` — pattern is locked, just rehydrate when ready. URL pattern: `/calculators/<slug>`.
- **Worksheet downloads** (cards removed from the live Resources page Dec 2026; rebuild only when the files exist) — Goal Planning, Net Worth, Cash Flow, Interview an Advisor, Tax Drag Audit, Financial Wellness Assessment. Pattern: gated PDFs at `/resources/<slug>`.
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

## Working preferences (from Jordan)

- **No AI-template tells.** He dislikes decorative devices that read as generated: gold accent rules under the wordmark, tracked all-caps eyebrow labels with dot separators, repeated gold-italic second lines, icon-in-square card grids. Default to quiet, traditional, letterpress-style restraint.
- **Preview before live for anything under his name.** Show a before/after or screenshot for design changes; show exact wording for copy (especially compliance-sensitive copy and lists he curates) and wait for "make it live."
- **Live means `main`.** Vercel deploys `main` immediately. Do review work on a branch; other sessions also push to `main`, so always fetch and rebase onto `origin/main` before pushing, and verify on the live site afterward.
- **Positioning watch-out:** Peter Lazaroff's hero uses the same gold-italic second-line device ("Smart money decisions, *made simple*"). Keep the navy identity distinct; avoid moves that make the two sites rhyme further.
- **Kit:** the Kit connector requires a paid Kit plan, so Kit settings can't be changed from a session; make Kit-side changes in Kit's own UI.
