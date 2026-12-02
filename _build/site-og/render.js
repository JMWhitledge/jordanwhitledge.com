// Renders og.html to /images/site-share.jpg (1200x630).
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1200, height: 630 } });
  await p.goto('file://' + path.join(__dirname, 'og.html'));
  await p.evaluate(() => document.fonts.ready);
  const t = await p.textContent('.creds');
  if (await p.textContent('.name') !== 'Jordan M. Whitledge' || t !== 'CFA®, CFP®, Adjunct Professor of Economics')
    throw new Error('Letterhead drifted: ' + t);
  await p.screenshot({ path: path.join(__dirname, '../../images/site-share.jpg'), type: 'jpeg', quality: 92 });
  await b.close();
})();
