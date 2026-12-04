// "Çok yakında" yazı katmanlarını şeffaf PNG olarak çıkarır. Kullanım: node mutfak/gorsel/render_yakinda.js
// Fotoğrafla birleştirme Mac'te ffmpeg ile yapılır (bkz. mutfak/gonderiler/03_cok_yakinda.md).
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');

const out = path.join(__dirname, 'katman');
fs.mkdirSync(out, { recursive: true });

(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1200, height: 2000 } });
  await p.goto('file://' + path.join(__dirname, 'yakinda.html'), { waitUntil: 'networkidle' });
  await p.waitForSelector('body[data-ok]');
  for (const el of await p.$$('[data-ad]')) {
    await el.screenshot({ path: path.join(out, (await el.getAttribute('data-ad')) + '.png'), omitBackground: true });
  }
  await b.close();
  console.log('katmanlar -> ' + out);
})();
