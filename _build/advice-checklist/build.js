// Build the "Where good advice earns its keep" checklist.
// Usage (from the repo root): node _build/advice-checklist/build.js
// Writes:
//   downloads/ac-7d41e2b9c3/where-good-advice-earns-its-keep.pdf   (gated download, 2 pages, US Letter)
//   images/advice-checklist-preview.jpg   (page 1, for the landing page)
//   images/advice-checklist-page2.jpg     (page 2, for the landing page)
// Fails loudly if any page's content overflows the sheet.
const path = require('path');
const fs = require('fs');
const { chromium } = require('playwright');

const ROOT = path.resolve(__dirname, '../..');
const SRC = path.join(__dirname, 'checklist.html');
const DL_DIR = path.join(ROOT, 'downloads/ac-7d41e2b9c3');
const PDF = path.join(DL_DIR, 'where-good-advice-earns-its-keep.pdf');

(async () => {
  fs.mkdirSync(DL_DIR, { recursive: true });
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 816, height: 1056 }, deviceScaleFactor: 2 });
  await p.goto('file://' + SRC, { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready);

  // Overflow check: the last element in each page body must end above the footer.
  const report = await p.evaluate(() => [...document.querySelectorAll('.page')].map((pg, i) => {
    const body = pg.querySelector('.body');
    const room = body.getBoundingClientRect().bottom - body.lastElementChild.getBoundingClientRect().bottom;
    return { page: i + 1, room: Math.round(room), overflow: body.scrollHeight - body.clientHeight, fonts: document.fonts.check('12px Newsreader') };
  }));
  console.log(report);

  // Letterhead check (the site standard): flush left, name on the headline's baseline,
  // credentials on the subtitle's, credentials in italic serif, no rule. Fails the build otherwise.
  await p.waitForFunction(() => document.body.dataset.aligned === '1');
  const lh = await p.evaluate(() => {
    const bl = el => { const m = document.createElement('span'); m.style.cssText = 'display:inline-block;width:0;height:0;vertical-align:baseline'; el.insertBefore(m, el.firstChild); const y = m.getBoundingClientRect().top; m.remove(); return y; };
    const mark = document.getElementById('mark'), top = mark.parentElement, cr = mark.querySelector('.cred');
    const cs = getComputedStyle(cr);
    return {
      name: Math.abs(bl(top.querySelector('h1')) - bl(mark.querySelector('b'))),
      cred: Math.abs(bl(top.querySelector('.deck')) - bl(cr)),
      left: getComputedStyle(mark).textAlign === 'left',
      italicSerif: cs.fontStyle === 'italic' && cs.fontFamily.includes('Newsreader'),
      noRule: !document.querySelector('.mark i'),
      everyPage: [...document.querySelectorAll('.page')].every(pg => pg.querySelector('.mark .cred')),
    };
  });
  console.log('letterhead', lh);
  if (lh.name > 1 || lh.cred > 1 || !lh.left || !lh.italicSerif || !lh.noRule || !lh.everyPage) { console.error('Letterhead does not match the site standard.'); process.exit(1); }
  if (report.some(r => r.room < 12 || r.overflow > 0)) { console.error('Content overflows a page.'); process.exit(1); }
  if (!report[0].fonts) { console.error('Newsreader did not load.'); process.exit(1); }

  await p.pdf({ path: PDF, width: '8.5in', height: '11in', printBackground: true, preferCSSPageSize: true });

  // Clickable boxes: Chromium prints no form fields, so lay a checkbox field over each printed box.
  // Positions come from the rendered page (CSS px at 96/in -> PDF points at 72/in, y measured from the bottom).
  const boxes = await p.evaluate(() => [...document.querySelectorAll('.page')].flatMap((pg, pi) => {
    const top = pg.getBoundingClientRect().top;
    return [...pg.querySelectorAll('.ledger tr')].filter(tr => tr.querySelector('td.n')).flatMap(tr => {
      const q = tr.querySelector('td.n').textContent.trim();
      return [...tr.querySelectorAll('td.yn span')].map((sp, k) => {
        const r = sp.getBoundingClientRect();
        return { page: pi, q, which: k === 0 ? 'yes' : 'not_yet', x: r.left, y: r.top - top, w: r.width, h: r.height };
      });
    });
  }));
  const { PDFDocument, rgb } = require('pdf-lib');
  const doc = await PDFDocument.load(fs.readFileSync(PDF));
  const form = doc.getForm();
  const navy = rgb(0x1B / 255, 0x2A / 255, 0x4A / 255);
  for (const bx of boxes) {
    const pg = doc.getPage(bx.page), H = pg.getHeight(), k = 72 / 96;
    const cb = form.createCheckBox(`q${bx.q.padStart(2, '0')}_${bx.which}`);
    // The field draws its own square (paper fill, navy border) exactly over the printed one, so it looks the same ticked or not.
    cb.addToPage(pg, { x: bx.x * k, y: H - (bx.y + bx.h) * k, width: bx.w * k, height: bx.h * k, textColor: navy,
      backgroundColor: rgb(1, 1, 1), borderColor: navy, borderWidth: 0.75 });
  }
  doc.setTitle('Where Good Advice Earns Its Keep | Jordan M. Whitledge');
  doc.setAuthor('Jordan M. Whitledge');
  fs.writeFileSync(PDF, await doc.save());
  const qs = new Set(boxes.map(b => b.q));
  console.log('form fields', boxes.length, 'for', qs.size, 'questions');
  if (boxes.length !== qs.size * 2) { console.error('Every question needs a Yes and a Not yet field.'); process.exit(1); }

  const pages = await p.$$('.page');
  await pages[0].screenshot({ path: path.join(ROOT, 'images/advice-checklist-preview.jpg'), type: 'jpeg', quality: 86 });
  await pages[1].screenshot({ path: path.join(ROOT, 'images/advice-checklist-page2.jpg'), type: 'jpeg', quality: 86 });
  // Resources card thumbnail: the top of page 1 at 900 x 518, the same size as the chart thumbnails.
  const t = await b.newPage({ viewport: { width: 816, height: 1056 }, deviceScaleFactor: 900 / 816 });
  await t.goto('file://' + SRC, { waitUntil: 'networkidle' });
  await t.waitForFunction(() => document.body.dataset.aligned === '1');
  await t.screenshot({ path: path.join(ROOT, 'images/advice-checklist-thumb.jpg'), type: 'jpeg', quality: 86, clip: { x: 0, y: 0, width: 816, height: 816 * 518 / 900 } });
  console.log('wrote', path.relative(ROOT, PDF), fs.statSync(PDF).size, 'bytes');
  await b.close();
})();
