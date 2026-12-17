// Render the site page as Vercel would serve it (clean URLs) and check layout at several widths.
// Usage: node _build/asset-class-returns/render_site_check.js [output folder]
const {chromium} = require('playwright');
const fs = require('fs'), path = require('path');
const root = path.resolve(__dirname, '..', '..');
const out = process.argv[2] || __dirname;
const types = {'.html': 'text/html', '.css': 'text/css', '.json': 'application/json', '.jpg': 'image/jpeg', '.png': 'image/png', '.js': 'text/javascript'};
(async () => {
  const b = await chromium.launch();
  for (const w of [390, 1160, 1440]) {
    const p = await b.newPage({viewport: {width: w, height: 900}});
    const errs = [];
    p.on('pageerror', e => errs.push(e.message));
    await p.route('http://site.test/**', r => {
      let u = new URL(r.request().url()).pathname;
      if (u.startsWith('/_vercel')) return r.fulfill({status: 200, contentType: 'text/javascript', body: ''});
      let f = path.join(root, u);
      if (!path.extname(f)) f += '.html';
      if (!fs.existsSync(f)) return r.fulfill({status: 404, body: ''});
      return r.fulfill({contentType: types[path.extname(f)] || 'application/octet-stream', body: fs.readFileSync(f)});
    });
    await p.goto('http://site.test/sp500-returns');
    await p.waitForTimeout(2500);
    await p.evaluate(() => document.querySelectorAll('.reveal').forEach(e => e.classList.add('visible')));
    const info = await p.evaluate(() => {
      const c = document.querySelector('.spx .cols'), n = document.getElementById('notes');
      return {tiles: document.querySelectorAll('.spx .yr').length, notesInset: n.classList.contains('inset'), colsOverflow: c.scrollWidth > c.clientWidth + 1,
              pageWidth: document.documentElement.scrollWidth, pairs: document.querySelectorAll('#pairs div').length,
              description: document.querySelector('.spx-hero p').textContent.trim()};
    });
    console.log(w + 'px', JSON.stringify(info), errs.length ? 'ERRORS ' + errs.join('; ') : 'no errors');
    await p.screenshot({path: path.join(out, `site-${w}.png`), fullPage: true});
  }
  await b.close();
})();
