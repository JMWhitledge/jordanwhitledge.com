// Renders og.html to the link-preview image and the Resources row thumbnail.
// Usage: node _build/tax-loss-harvesting/make_images.js
const {chromium} = require('playwright');
const path = require('path');
const img = f => path.join(__dirname, '..', '..', 'images', f);
(async () => {
  const b = await chromium.launch();
  for (const [hash, w, h, file] of [['', 1200, 630, 'tax-loss-harvesting-social.jpg'], ['#thumb', 900, 518, 'tax-loss-harvesting-thumb.jpg']]) {
    const p = await b.newPage({viewport: {width: w, height: h}});
    await p.goto('file://' + path.join(__dirname, 'og.html') + hash, {waitUntil: 'networkidle'});
    await p.evaluate(() => document.fonts.ready);
    if (!hash) {
      const t = await p.textContent('.creds');
      if (await p.textContent('.name') !== 'Jordan M. Whitledge' || t !== 'CFA®, CFP®, Adjunct Professor of Economics')
        throw new Error('Letterhead drifted: ' + t);
      // letterhead: name on the headline's baseline, credentials on the subtitle's
      const off = await p.evaluate(() => {
        const base = el => { const s = document.createElement('span'); s.style.cssText = 'display:inline-block;width:0;height:0;vertical-align:baseline';
          el.insertBefore(s, el.firstChild); const y = s.getBoundingClientRect().top; s.remove(); return y; };
        const nm = document.querySelector('.name'), cr = document.querySelector('.creds');
        nm.style.marginTop = (base(document.querySelector('h1')) - base(nm)) + 'px';
        cr.style.marginTop = (base(document.getElementById('dek')) - base(cr)) + 'px';
        return [base(document.querySelector('h1')) - base(nm), base(document.getElementById('dek')) - base(cr)].map(Math.abs);
      });
      if (off.some(x => x > 1)) throw new Error('Letterhead baselines off: ' + off);
      const over = await p.evaluate(() => { const h = document.querySelector('h1'), m = document.querySelector('.mark').getBoundingClientRect(); return h.scrollWidth > h.clientWidth + 1 || m.right > innerWidth - 40 || h.getBoundingClientRect().right > m.left - 24; });
      if (over) throw new Error('Headline runs into the letterhead');
    }
    const fit = await p.evaluate(() => { const t = document.querySelector('.t').getBoundingClientRect(), s = document.querySelector('.src').getBoundingClientRect(); return t.bottom < s.top - 8; });
    if (!fit) throw new Error(`Table too tall for the ${w}x${h} frame`);
    await p.screenshot({path: img(file), type: 'jpeg', quality: 90});
    console.log('Wrote images/' + file);
  }
  await b.close();
})();
