# Session Log — 2026-12-01

**Focus:** Header redesign, homepage and footer cleanup, Long View sign-up gate, reading list curation, and a full-site review.

## Decisions
- **Header = Option A "Letterhead"**, replacing Option B. One deep-navy bar; credentials in small gold italic under the name; title-case nav; outlined Subscribe. Chosen after mockups of seven options and a look at peer sites (Lazaroff, Zweig, Kitces, Carlson, Maggiulli, Pfau, Richards).
- **No gold rule under the wordmark.** Jordan said it "screams AI."
- **Homepage:** credentials stated once; section labels and hero eyebrow removed; gold italic only on "Uncommon Wealth."; credentials strip removed.
- **Footer:** compact three-line layout sitewide, about 240px tall instead of about 460px.
- **The Long View is gated behind a Brief sign-up.** Soft gate: Kit form redirects to an unlisted download page; poster files moved; old file URLs redirect to the form.
- **Displayed domain is "JordanWhitledge.com"**; URLs and emails stay lowercase.
- **Reading list:** curated with Jordan to 25 books in four groups, with Chancellor and Guidara at his direction. Planning & Retirement folded into Investing.
- **Resources:** placeholder worksheets and the "calculators coming soon" line removed.
- **Compliance:** About and Teaching critiques rebalanced to credit good advisors and educators. Jordan approved the wording.
- **CLAUDE.md and v2-brief.md removed from the live site** via `.vercelignore`. Both had been publicly readable.

## Completed (all live on `main`)
- Letterhead header across all pages; utility strip markup and CSS removed.
- Homepage cleanup; compact footer on 14 pages.
- Long View gate: `long-view-download.html`, `downloads/lv-5a6c17b63a/`, redirects in `vercel.json`.
- Reading list rebuilt in `resources.html`; worksheets and calculators removed; section retitled "Charts and reading."
- Domain capitalized in Privacy, Disclaimers, newsletter footer, contact-form subject, Long View and Brief image sources.
- One `<h1>` per main page; balanced critique copy on About and Teaching.
- Full-site check: all internal links 200, no broken images or console errors, no horizontal overflow.

## Open tasks
- [ ] Jordan: test the Long View sign-up with his own email; if Kit shows a message instead of redirecting, set the redirect in Kit's form settings.
- [ ] About page: remove the credentials strip (also fixes the "Certified Financial Planner™" mark style).
- [ ] Inner pages: remove small gold section labels and extra gold italics.
- [ ] Decide the Advisor's Alpha Checklist "Coming soon" card.
- [ ] Homepage: replace "Three ways in" with an essay excerpt (Jordan to choose).
- [ ] Rebuild Long View poster/social images and the Red, Blue, and Green share image with the capitalized domain.
- [ ] Jordan: update off-site places to "JordanWhitledge.com" (email signature, LinkedIn, Kit footer, cards).
- [ ] Optional: delete stale branches `header-refresh`, `homepage-quiet`, `reading-and-long-view`, `footer-compact`, `compliance-and-headings`.

## Notes
- Other sessions push to `main` during work (Brief No. 2 commits landed twice). Always rebase onto `origin/main` before pushing.
- Auto-mode blocked a direct push of compliance copy without approval, and a force-push. Both were handled through review branches.
- Kit connector requires a paid Kit plan; no Kit-side changes were possible from this session.
