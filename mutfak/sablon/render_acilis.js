// Açılış gönderisini (5 sayfa) JPG olarak çıkarır. Kullanım: node mutfak/sablon/render_acilis.js
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');

const out = path.join(__dirname, 'out', 'acilis');
fs.mkdirSync(out, { recursive: true });

(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1200, height: 1500 } });
  await p.goto('file://' + path.join(__dirname, 'acilis.html'), { waitUntil: 'networkidle' });
  await p.waitForSelector('body[data-ok]');
  const s = await p.$$('.s');
  for (let i = 0; i < s.length; i++) {
    await s[i].screenshot({ path: path.join(out, `acilis_${i + 1}.jpg`), type: 'jpeg', quality: 94 });
  }
  await b.close();
  console.log(s.length + ' sayfa -> ' + out);
})();
