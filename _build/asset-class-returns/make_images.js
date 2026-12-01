// Render the Resources card thumbnail (900x518) and the link-preview image (1200x630) from the built page.
// Usage: node _build/asset-class-returns/make_images.js   (run after build_page.py)
const {chromium} = require('playwright');
const fs = require('fs'), path = require('path');
const root = path.resolve(__dirname, '..', '..');
const types = {'.html': 'text/html', '.css': 'text/css', '.json': 'application/json', '.jpg': 'image/jpeg', '.png': 'image/png'};
async function open(b, w, h, scale) {
  const p = await b.newPage({viewport: {width: w, height: h}, deviceScaleFactor: scale});
  await p.route('http://site.test/**', r => {
    let u = new URL(r.request().url()).pathname;
    if (u.startsWith('/_vercel')) return r.fulfill({status: 200, contentType: 'text/javascript', body: ''});
    let f = path.join(root, u); if (!path.extname(f)) f += '.html';
    if (!fs.existsSync(f)) return r.fulfill({status: 404, body: ''});
    return r.fulfill({contentType: types[path.extname(f)] || 'application/octet-stream', body: fs.readFileSync(f)});
  });
  await p.goto('http://site.test/asset-class-returns'); await p.waitForTimeout(2500);
  await p.evaluate(() => { document.querySelectorAll('.reveal').forEach(e => e.classList.add('visible')); document.getElementById('navbar').style.display = 'none'; });
  return p;
}
(async () => {
  const b = await chromium.launch();
  // Thumbnail: the ranked grid itself, cropped to the card's 900x518 frame.
  let p = await open(b, 1440, 1000, 1);
  const q = await (await p.$('.acr .quilt')).boundingBox();
  await p.screenshot({path: path.join(root, 'images/asset-class-returns-thumb.png'), clip: {x: q.x, y: q.y, width: q.height * 900 / 518, height: q.height}});
  // Link preview: headline band and the top of the grid, 1200x630.
  p = await open(b, 1200, 800, 1);
  await p.screenshot({path: path.join(root, 'images/asset-class-returns-social.png'), clip: {x: 0, y: 85, width: 1200, height: 630}});
  await b.close();
})();
