// Renders og.html to the link-preview image and the Resources card thumbnail.
// Usage: node _build/sp500-returns/make_images.js
const {chromium} = require('playwright');
const fs = require('fs'), path = require('path');
const data = JSON.parse(fs.readFileSync(path.join(__dirname, 'returns.json'), 'utf8'));
const img = f => path.join(__dirname, '..', '..', 'images', f);
(async () => {
  const b = await chromium.launch();
  for (const [hash, w, h, file] of [['', 1200, 630, 'sp500-returns-social.jpg'], ['#thumb', 900, 518, 'sp500-returns-thumb.jpg']]) {
    const p = await b.newPage({viewport: {width: w, height: h}});
    await p.addInitScript(d => { window.DATA = d; }, data);
    await p.goto('file://' + path.join(__dirname, 'og.html') + hash);
    await p.evaluate(() => document.fonts.ready);
    await p.reload(); await p.evaluate(() => document.fonts.ready); // second pass lays out with the web fonts in cache
    if (!hash) {
      const t = await p.textContent('.creds');
      if (await p.textContent('.name') !== 'Jordan M. Whitledge' || t !== 'CFA®, CFP®, Adjunct Professor of Economics')
        throw new Error('Letterhead drifted: ' + t);
      // letterhead: name on the headline's baseline, credentials on the subtitle's
      await p.evaluate(() => {
        const base = el => { const s = document.createElement('span'); s.style.cssText = 'display:inline-block;width:0;height:0;vertical-align:baseline';
          el.insertBefore(s, el.firstChild); const y = s.getBoundingClientRect().top; s.remove(); return y; };
        const nm = document.querySelector('.name'), cr = document.querySelector('.creds');
        nm.style.marginTop = (base(document.querySelector('h1')) - base(nm)) + 'px';
        cr.style.marginTop = (base(document.getElementById('dek')) - base(cr)) + 'px';
      });
      const over = await p.evaluate(() => { const h = document.querySelector('h1'), m = document.querySelector('.mark').getBoundingClientRect(); return h.scrollWidth > h.clientWidth + 1 || m.right > innerWidth - 40; });
      if (over) throw new Error('Headline runs into the letterhead');
    }
    const top = await p.evaluate(() => document.getElementById('cols').getBoundingClientRect().top);
    const floor = hash ? 8 : 178 + 12;
    if (top < floor) throw new Error(`Chart too tall for the ${w}x${h} frame (top at ${top}px)`);
    await p.screenshot({path: img(file), type: 'jpeg', quality: 90});
    console.log('Wrote images/' + file);
  }
  await b.close();
})();
