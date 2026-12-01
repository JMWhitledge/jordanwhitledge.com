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
  if (report.some(r => r.room < 12 || r.overflow > 0)) { console.error('Content overflows a page.'); process.exit(1); }
  if (!report[0].fonts) { console.error('Newsreader did not load.'); process.exit(1); }

  await p.pdf({ path: PDF, width: '8.5in', height: '11in', printBackground: true, preferCSSPageSize: true });

  const pages = await p.$$('.page');
  await pages[0].screenshot({ path: path.join(ROOT, 'images/advice-checklist-preview.jpg'), type: 'jpeg', quality: 86 });
  await pages[1].screenshot({ path: path.join(ROOT, 'images/advice-checklist-page2.jpg'), type: 'jpeg', quality: 86 });
  console.log('wrote', path.relative(ROOT, PDF), fs.statSync(PDF).size, 'bytes');
  await b.close();
})();
