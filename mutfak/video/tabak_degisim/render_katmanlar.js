// Yazı ve kapanış katmanlarını şeffaf PNG olarak çıkarır: node mutfak/video/goz_kirpma/render_katmanlar.js
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');
const out = path.join(__dirname, 'out', 'katman');
fs.mkdirSync(out, { recursive: true });
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto('file://' + path.join(__dirname, 'katmanlar.html'), { waitUntil: 'networkidle' });
  await p.waitForSelector('body[data-ok]');
  for (const el of await p.$$('[data-ad]')) {
    // yalnız bu katman görünsün: komşu katmanların gölgesi kenarda çizgi bırakmasın
    await p.evaluate((e) => document.querySelectorAll('[data-ad]').forEach((x) => { x.style.visibility = x === e ? 'visible' : 'hidden'; }), el);
    await el.screenshot({ path: path.join(out, (await el.getAttribute('data-ad')) + '.png'), omitBackground: true });
  }
  await b.close();
  console.log('katmanlar -> ' + out);
})();
