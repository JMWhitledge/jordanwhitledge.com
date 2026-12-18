// Build the print-ready PDF of "Tax-loss harvesting, done carefully".
// Usage (from the repo root): node _build/tax-loss-harvesting/build.js
// Reads guide_body.html (the wording, shared with the web page) and guide.html (the print layout). Writes:
//   downloads/tlh-4e9b72c15a/tax-loss-harvesting-done-carefully.pdf   (gated download, US Letter)
//   images/tax-loss-harvesting-preview.jpg   (page 1, shown beside the signup form)
// Fails if the letterhead drifts from the site standard, a page overflows, wording goes missing, or a dash slips in.
const path = require('path');
const fs = require('fs');
const os = require('os');
const { chromium } = require('playwright');

const ROOT = path.resolve(__dirname, '../..');
const BODY = fs.readFileSync(path.join(__dirname, 'guide_body.html'), 'utf8');
const TPL = fs.readFileSync(path.join(__dirname, 'guide.html'), 'utf8');
const DL_DIR = path.join(ROOT, 'downloads/tlh-4e9b72c15a');
const PDF = path.join(DL_DIR, 'tax-loss-harvesting-done-carefully.pdf');

if (/[\u2013\u2014]/.test(BODY)) { console.error('An en or em dash is in guide_body.html. Use commas, colons, or parentheses.'); process.exit(1); }

(async () => {
  fs.mkdirSync(DL_DIR, { recursive: true });
  const tmp = path.join(os.tmpdir(), 'tlh-guide-build.html');
  fs.writeFileSync(tmp, TPL.replace('<!--BODY-->', BODY));
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 816, height: 1056 }, deviceScaleFactor: 2 });
  const errors = [];
  p.on('pageerror', e => errors.push(e.message));
  await p.goto('file://' + tmp, { waitUntil: 'networkidle' });
  await p.waitForFunction(() => document.body.dataset.aligned === '1', null, { timeout: 20000 }).catch(() => {});
  if (errors.length) { console.error('Page errors:', errors); process.exit(1); }

  const report = await p.evaluate(() => [...document.querySelectorAll('.page')].map((pg, i) => {
    const body = pg.querySelector('.body, .closing');
    if (!body) { const o = pg.scrollHeight > pg.clientHeight + 1 ? 1 : 0; return { page: i + 1, overflowX: 0, overflowY: o * 99, room: 0, blocks: 0, endsOnHeading: false }; }
    const r = body.getBoundingClientRect(), boxes = [...body.children].flatMap(e => [...e.getClientRects()]);
    return { page: i + 1, overflowX: Math.round(Math.max(0, ...boxes.map(x => x.right - r.right))), overflowY: Math.round(Math.max(0, ...boxes.map(x => x.bottom - r.bottom))),
             room: Math.round(r.bottom - Math.max(...boxes.filter(x => x.right > r.left + r.width / 2).map(x => x.bottom), r.top)),
             blocks: body.children.length, endsOnHeading: /^H[23]$/.test(body.lastElementChild?.tagName || '') };
  }));
  console.table(report);

  // Every paragraph, heading, and list item in the source must appear in the PDF, once.
  const text = s => s.replace(/<[^>]+>/g, '').replace(/&rsquo;/g, '\u2019').replace(/&amp;/g, '&').replace(/\s+/g, ' ').trim();
  const pieces = [...BODY.matchAll(/<(p|h2|h3|li|td)>([\s\S]*?)<\/\1>/g)].map(m => text(m[2]).replace(/^In practice\.\s*/, '')).filter(Boolean);
  const printed = await p.evaluate(() => [...document.querySelectorAll('#out .intro, #out .worth, #out .body, #out .closing')].map(e => e.innerText).join(' ').replace(/\s+/g, ' '));
  const missing = pieces.filter(s => !printed.includes(s.replace(/\s+/g, ' ')));
  if (missing.length) { console.error('Missing from the PDF:', missing.slice(0, 5)); process.exit(1); }

  // Letterhead check (the site standard; same test as the advice checklist build).
  const lh = await p.evaluate(() => {
    const bl = el => { const m = document.createElement('span'); m.style.cssText = 'display:inline-block;width:0;height:0;vertical-align:baseline'; el.insertBefore(m, el.firstChild); const y = m.getBoundingClientRect().top; m.remove(); return y; };
    const mark = document.getElementById('mark'), top = mark.parentElement, cr = mark.querySelector('.cred');
    const cs = getComputedStyle(cr);
    return {
      // The cover title is set on two lines (Jordan's call, Dec 18, 2026): the name sits on its last line's baseline.
      name: Math.abs((() => { const h = top.querySelector('h1'), m = document.createElement('span'); m.style.cssText = 'display:inline-block;width:0;height:0;vertical-align:baseline'; h.appendChild(m); const y = m.getBoundingClientRect().top; m.remove(); return y; })() - bl(mark.querySelector('b'))),
      cred: Math.abs(bl(top.querySelector('.deck')) - bl(cr)),
      left: getComputedStyle(mark).textAlign === 'left',
      italicSerif: cs.fontStyle === 'italic' && cs.fontFamily.includes('Newsreader'),
      wording: [...document.querySelectorAll('.mark')].every(m => m.querySelector('b').textContent === 'Jordan M. Whitledge' && m.querySelector('.cred').textContent === 'CFA®, CFP®, Adjunct Professor of Economics'),
      noRule: !document.querySelector('.mark i, .mark hr'),
      everyPage: [...document.querySelectorAll('.page')].every(pg => pg.querySelector('.mark .cred')),
      headlineOneLine: (() => { const h = document.querySelector('.top h1'); return h.scrollWidth <= h.parentElement.clientWidth + 1 && h.getClientRects().length && Math.round(h.getBoundingClientRect().height / parseFloat(getComputedStyle(h).lineHeight)) <= 2; })(), // fits, at most the two set lines
      fonts: document.fonts.check('12px Newsreader'),
    };
  });
  console.log('letterhead', lh);
  if (lh.name > 1 || lh.cred > 1 || !lh.left || !lh.italicSerif || !lh.wording || !lh.noRule || !lh.everyPage || !lh.headlineOneLine) { console.error('Letterhead does not match the site standard.'); process.exit(1); }
  if (!lh.fonts) { console.error('Newsreader did not load.'); process.exit(1); }
  if (report.some(r => r.overflowX > 1 || r.overflowY > 1)) { console.error('Content overflows a page.'); process.exit(1); }
  if (report.some(r => r.endsOnHeading)) { console.error('A page ends on a heading.'); process.exit(1); }

  await p.pdf({ path: PDF, width: '8.5in', height: '11in', printBackground: true, preferCSSPageSize: true });
  const { PDFDocument } = require('pdf-lib');
  const doc = await PDFDocument.load(fs.readFileSync(PDF));
  doc.setTitle('Tax-Loss Harvesting, Done Carefully | Jordan M. Whitledge');
  doc.setAuthor('Jordan M. Whitledge');
  doc.setSubject('What a loss is worth, the rules that can take it away, and where harvesting fits in a larger plan.');
  fs.writeFileSync(PDF, await doc.save());

  const pages = await p.$$('.page');
  await pages[0].screenshot({ path: path.join(ROOT, 'images/tax-loss-harvesting-preview.jpg'), type: 'jpeg', quality: 86 });
  console.log('wrote', path.relative(ROOT, PDF), pages.length, 'pages,', fs.statSync(PDF).size, 'bytes');
  await b.close();
})();
