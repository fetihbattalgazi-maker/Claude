// "Çok yakında" görselini (gönderi + story) JPG olarak çıkarır. Kullanım: node mutfak/gorsel/render_yakinda.js
// Tamamen grafik, fotoğraf kullanılmaz.
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');

const out = path.join(__dirname, 'cikti');
fs.mkdirSync(out, { recursive: true });

(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1200, height: 2000 } });
  await p.goto('file://' + path.join(__dirname, 'yakinda2.html'), { waitUntil: 'networkidle' });
  await p.waitForSelector('body[data-ok]');
  for (const el of await p.$$('[data-ad]')) {
    await el.screenshot({ path: path.join(out, (await el.getAttribute('data-ad')) + '.jpg'), type: 'jpeg', quality: 95 });
  }
  await b.close();
  console.log('katmanlar -> ' + out);
})();
