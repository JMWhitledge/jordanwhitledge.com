// Build the downloadable poster (PNG + print-ready PDF) from the chart source, in the Long View poster's format:
// 2,000 CSS px wide, PNG at 2x (4,000 px), vector PDF at the same size (20 in wide).
// Usage: node _build/asset-class-returns/build_poster.js
// Writes downloads/asset-class-returns.png and downloads/asset-class-returns.pdf
const {chromium} = require('playwright');
const fs = require('fs'), path = require('path');
const here = __dirname, root = path.resolve(here, '..', '..');
const W = 2000;

// Long View poster styling, applied over the chart page.
const CSS = `
:root{--navy-deep:#111D33;--gold-light:#D6AF72}
body{width:${W}px;font-size:15px;-webkit-font-smoothing:antialiased}
.band{background:var(--navy-deep)}
.band-in,.page{max-width:none;padding-left:44px;padding-right:44px}
.band-in{padding-block:36px 34px;align-items:flex-end}
.band .eyebrow{font-size:15px;letter-spacing:.14em;color:var(--gold)}
.band h1{font-size:50px;line-height:1.12;margin:8px 0 0;letter-spacing:-0.005em}
.band .dek{font-size:19px;color:#E9E3D8;margin-top:10px;max-width:none}
/* letterhead stack, flush left like the site header and the Long View poster */
.sig{text-align:left;justify-items:start}
.sig .nm{font-size:34px}
.sig{padding-bottom:1.2px}
.sig .cred{font-size:19.5px;margin-top:16.6px}
/* name on the headline's baseline, credentials on the subtitle's, as on the Long View poster */
section{padding:26px 0 26px}
h2{font-size:26px}
h2::after{width:36px;margin:9px 0 12px}
.note{font-size:15px;max-width:none}
.small{font-size:13px;max-width:none}
.lg{font-size:14px;cursor:default}
.lg i{width:13px;height:13px}
.quilt.wide{min-width:0}
.cell{height:64px;padding:7px 8px}
.cell .n{font-size:12.5px}
.cell .v{font-size:15px}
.ch{font-size:15px}
.span{font-size:12.5px}
th{font-size:14px}
td{font-size:15px;padding:11px 0 11px 6px}
.key{font-size:14px}
.tip{display:none!important}
.row2{gap:0 72px}
.chase{gap:24px 72px}
footer.fine p{font-size:12.5px;line-height:1.5}
.chart svg{max-width:960px}
.range svg{max-width:none}
.sign .nm{font-size:17px;color:var(--navy)}
.sign .url{font-size:14px;color:#916835}
`;

(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({viewport: {width: W, height: 1200}, deviceScaleFactor: 2});
  await p.route('http://poster.test/**', r => {
    const n = new URL(r.request().url()).pathname.split('/').pop();
    if (n === 'index.html') return r.fulfill({contentType: 'text/html', body: '<!doctype html><meta charset="utf-8">' + fs.readFileSync(path.join(here, 'index.html'), 'utf8')});
    if (n === 'returns.json') return r.fulfill({contentType: 'application/json', body: fs.readFileSync(path.join(here, 'returns.json'), 'utf8')});
    return r.fulfill({status: 404, body: ''});
  });
  await p.goto('http://poster.test/index.html', {waitUntil: 'networkidle'});
  await p.addStyleTag({content: CSS});
  await p.evaluate(async () => {
    await document.fonts.ready;
    // Static wording: nothing to click on paper.
    const note = [...document.querySelectorAll('p.note')].find(x => x.textContent.includes('select a class'));
    if (note) note.textContent = 'Each year runs from the best-performing asset class to the worst. The dotted line traces the simple 60/40 portfolio.';
    document.querySelectorAll('.tall-only').forEach(x => x.remove());
    document.body.classList.add('poster');   // the poster uses fixed letterhead spacing (CSS above), not the page's alignMark()
    window.dispatchEvent(new Event('resize'));
  });
  await p.waitForTimeout(800);
  const h = await p.evaluate(() => document.documentElement.scrollHeight);
  await p.setViewportSize({width: W, height: h});
  await p.waitForTimeout(500);
  fs.mkdirSync(path.join(root, 'downloads'), {recursive: true});
  const png = path.join(root, 'downloads', 'asset-class-returns.png');
  await p.screenshot({path: png});
  await p.emulateMedia({media: 'screen'});
  await p.pdf({path: path.join(root, 'downloads', 'asset-class-returns.pdf'), width: W + 'px', height: (h + 2) + 'px', printBackground: true, pageRanges: '1'});
  console.log('poster', W, 'x', h, 'CSS px ->', png, '(2x) and PDF');
  await b.close();
})();
