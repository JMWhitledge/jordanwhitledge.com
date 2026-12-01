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
- **The Long View is subscriber-gated (Dec 2026):** `/long-view` shows the preview and a Kit form (9657065) whose `after_subscribe` redirects to `/long-view-download` (noindex, unlisted). Poster files live in `downloads/lv-5a6c17b63a/`; old `/downloads/the-long-view.{pdf,png}` redirect to the form via `vercel.json`. Soft gate by design. If Kit shows a message instead of redirecting, set the form's "After subscribing" redirect in Kit.
- **Reading list (Resources `#reading`):** 25 books in four groups (Investing & Markets 9, Behavioral Finance & Decision-Making 6, History & Economics 7, Work & Character 3), curated title by title with Jordan in Dec 2026. Add or remove only with his say; no single-book groups.
- **Resources:** worksheets and the "calculators coming soon" line removed (Dec 2026) — no placeholder promises on the live site. The Advisor's Alpha Checklist "Coming soon" card remains pending his decision.
- **Each main page has exactly one `<h1>`** (About, The Brief, Speaking, Teaching, Resources, plus pages that already had one). Styling comes from classes, so tag changes don't alter looks.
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

- **Headshot** — preview markup expects `headshot.jpg` at project root for local rendering. For Squarespace prod, upload via Image Block on About page.
- **Custom domain email** — when iCloud+ Custom Email Domain is configured, swap `mailto:` line in `11-contact.html` and preview footer.
- **Lead magnet PDF** — "The Advisor's Alpha Checklist" (Vanguard-research-based framework for evaluating good financial advice). Wire to Squarespace Form Block on Resources page once ready.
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
