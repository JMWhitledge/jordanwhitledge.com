# Tax-loss harvesting guide (`/tax-loss-harvesting`)

"Tax-loss harvesting, done carefully": a long-form guide, free to read on the page, with a five-page print edition
behind the Kit form (9657065, redirecting to the noindex `/tax-loss-harvesting-download`), the same soft gate as the
advice checklist. Written to last; the figures that change each year sit in one table at the end ("The numbers for
the 2026 tax year"). This folder is not served (`_build` is in `.vercelignore`).

| File | What it is |
|---|---|
| `guide_body.html` | The wording, shared by the page and the PDF. Edit the guide here. Approved by Jordan, Dec 17, 2026; contents, eight "In practice" takeaways and four exhibits added the same day at his request (Exhibit 3 uses lot prices of our own: $48, $112, $91 at $86). |
| `guide.html` | The print layout: letterhead band, two serif columns, paginated in the browser. Fills in the contents page numbers and builds the closing page ("The guide in brief", gathered from the eight "In practice" lines, then the numbers). |
| `build.js` | Renders the PDF to `/downloads/tlh-4e9b72c15a/` and `/images/tax-loss-harvesting-preview.jpg`. Fails if the letterhead drifts, a page overflows or ends on a heading, any source line is missing from the PDF, or a dash appears. |
| `build_pages.py` | Writes `/tax-loss-harvesting.html` and `/tax-loss-harvesting-download.html`, taking head, nav and footer from the advice checklist pages. |
| `og.html`, `make_images.js` | The link-preview card (`/images/tax-loss-harvesting-social.jpg`, 1200x630) and the Resources thumbnail (900x518). Its four figures restate section 2 of the guide. |

## Rebuild

Needs Playwright (preinstalled) and pdf-lib: `npm install -g pdf-lib@1.17.1`.

```
NODE_PATH=$(npm root -g) node _build/tax-loss-harvesting/build.js
python3 _build/tax-loss-harvesting/build_pages.py
node _build/tax-loss-harvesting/make_images.js
```

## Each January

Update the table and list under "The numbers for ... tax year" in `guide_body.html` (capital gains brackets, standard
deduction, last trading day and wash sale date, filing deadline, any charitable changes; the $3,000 and NIIT
thresholds are not indexed), change "2026" in the page meta line and in the PDF disclaimer and download page,
rebuild, preview on a branch, and route through DCM compliance before it goes live.

Content changes go through DCM compliance. A shorter, DCM-branded advisor checklist is cut from this guide; keep the
two in step when either changes, but never mix their branding.

## PDF layout, second pass (Dec 17, 2026)

Jordan asked for a layout closer to a designed guide, in his colors. `guide.html` now sets 10.4pt serif in two columns;
each section opens with a large gold numeral, its title, the short gold rule, and its "In practice" line moved up as a
pull quote. A section that would open low on a column starts the next column instead. Exhibits 1, 3 and 4 are drawn
as bar charts from the tables in `guide_body.html` (the web page keeps the tables); the script stops the build if their
numbers stop adding up. Section 9 shares a page with the write-in worksheet; the takeaways get a page of their own;
the yearly numbers are a reference page. No tracked all-caps labels.

Fix pass the same day (Jordan: "wonky, big gaps", and the 61-day window showed pink in his viewer): every tint is now a
solid palette color (no see-through rgba, which some PDF viewers blend badly); paragraphs may break across pages; a
section moves to the next column only if it would open in the bottom seventh; a chart that would leave a gap waits
one paragraph; the takeaways sit under the last section when they fit.

Value band (Dec 17, 2026, Jordan approved the wording): "What harvesting can be worth", four figures from the guide
($2,780; $3,000 a year; $3,336, kept for good; $0). It sits at the top of guide_body.html, so the web page shows it under
the subtitle (2 by 2) and the PDF sets it at the foot of page 1, which is now an opening page; section 1 starts page 2.
No annual tax-alpha percentage on purpose (it would be hypothetical performance). Ten pages.

## Layout copied from the guide Jordan picked (Dec 18, 2026)

At Jordan's request the PDF now follows the layout of the third-party guide he liked, page for page, in his navy and gold, with his own wording throughout (nothing of theirs is copied but the design): a navy cover band with tracked caps lines, a two-line title, an italic deck, a rule and a site line; a running head on later pages; two justified columns; numbered small-caps section heads; each "In practice" line in a box between double rules; exhibits as tables; a closing sheet with the takeaways, the checklist and a "Your numbers" box; the 2026 numbers last. Nine pages.

Exceptions to the site letterhead standard, on this piece only (his call): no name-and-credentials stack. His name appears once, in the cover's top line, as "Jordan M. Whitledge, CFA®, CFP®", without the teaching title. Later pages carry a running head with JordanWhitledge.com. `build.js` checks this byline instead of the letterhead.

## Eighteen sections (Dec 18, 2026)

At Jordan's request ("go section by section and make it similar") the guide now follows the reference guide's section structure: 18 short numbered sections, each ending in an "In practice" box, with boxed worked examples (`p.formula`), shaded notes (`.aside-note`), more exhibits as tables, "Quick answers" and "Putting it together" at the end, and a closing sheet of the 18 takeaways (short forms come from each aside's `data-short`). The contents groups sections in pairs (`data-n`). Wording is Jordan's earlier approved copy where it applied; the new passages, examples and figures are new and need his approval and DCM compliance review. Cover title and deck are set in white. Twelve pages.

Ten pages (Dec 18, 2026, Jordan: "his is 10, let's shorten it up"): every section tightened, repeated passages cut, body 10.3pt, and the 2026 numbers set under the last section (full width, text above balanced) instead of on a page of their own; they fall back to their own page if they ever don't fit.

## Drawn exhibits and closed gaps (Dec 18, 2026)

- Exhibits 2, 4, 8 and 10 are drawn as diagrams in the PDF (`drawExhibits` in guide.html). The tables in guide_body.html stay as the source and the web page still shows them. Each drawing checks its own arithmetic and the build stops if a number disagrees.
- No CSS gradients or transparent colors anywhere in the PDF. Some PDF viewers paint them pink. Hatching is drawn as plain SVG lines.
- Page 1 ends with section 1 and the contents; the "worth" box opens page 2.
- The back page adds "How the numbers were made" and "Sources" (wording awaiting Jordan's approval).

## Eight pages (Dec 18, 2026)

- The PDF now ends with section 18, Quick answers and Ellen's year. The closing sheet (takeaways, checklist, worksheet, notes) and the yearly numbers table are left out of the PDF; the web page still has the checklist and the numbers. build.js checks only the text before `<h2 id="checklist">` against the PDF.
- Headings, captions and table rows were shortened so each fits on one line. Three-column tables don't wrap.
