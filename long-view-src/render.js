// Render a Long View HTML file to PNG with headless Chromium (Playwright).
// Usage: node render.js <page.html> <out.png> <css width> [css height]
//   No height: waits for the page's data-h marker and captures the full page (poster).
//   Height given: captures exactly that viewport (social image is 864 x 1080).
//   DSF env var sets the pixel scale (default 2; social uses 2.5 for 2160 x 2700).
const path = require('path');
const { chromium } = require('playwright');
(async () => {
  const [src, out, w, h0] = process.argv.slice(2);
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: +w, height: +h0 || 1000 }, deviceScaleFactor: +(process.env.DSF || 2) });
  await p.goto('file://' + path.resolve(src), { waitUntil: 'networkidle' });
  if (!+h0) await p.waitForFunction(() => document.body.getAttribute('data-h'));
  else await p.evaluate(() => document.fonts.ready);
  const h = +h0 || await p.evaluate(() => document.documentElement.scrollHeight);
  await p.setViewportSize({ width: +w, height: h });
  await p.waitForTimeout(400);
  await p.screenshot({ path: out });
  console.log(out, w, h);
  await b.close();
})();
