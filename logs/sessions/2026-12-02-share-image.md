# Session Log — 2026-12-02

**Focus:** Replace the headshot in link previews with a branded share card.

## Decisions
- Link previews use a branded card (`/images/site-share.jpg`) instead of the headshot, on all general pages including About (Jordan's call). Photo stays on the home and About pages themselves.

## Completed
- Built `_build/site-og/og.html` and `render.js` (1200x630, letterhead check) and rendered `images/site-share.jpg`.
- Switched `og:image` (with width, height, alt) on the home page, About, Resources, The Brief, Speaking, Teaching, Contact, Subscribe and the Brief template.
- Live on main (f3b8ed7); verified on the live site as a crawler sees it.

## Open tasks
- [ ] Give each new Brief issue its own card in `the-brief/og/` (template now defaults to the site card).

## Notes
- Previews cached by LinkedIn/Teams/Outlook can show the old photo for days; LinkedIn Post Inspector or `?v=2` on the link forces a fresh one.
