// Video katmanlarını (yazılar, filigran, kapanış) şeffaf PNG olarak çıkarır.
// Kullanım: node mutfak/video/render_katmanlar.js
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');

const out = path.join(__dirname, 'katmanlar');
fs.mkdirSync(out, { recursive: true });

(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto('file://' + path.join(__dirname, 'katmanlar.html'), { waitUntil: 'networkidle' });
  await p.waitForSelector('body[data-ok]');
  for (const el of await p.$$('[data-ad]')) {
    const ad = await el.getAttribute('data-ad');
    await el.screenshot({ path: path.join(out, ad + '.png'), omitBackground: !['kapanis', 'sinema_son', 'sinema_beyaz'].includes(ad) });
  }
  await b.close();
  console.log(fs.readdirSync(out).length + ' katman -> ' + out);
})();
