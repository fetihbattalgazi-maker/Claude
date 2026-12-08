// Sticker baskı dosyaları: vektör PDF (76x76 mm, taşma paylı), 600 dpi PNG, kılavuzlu önizleme.
// Kullanım: node mutfak/sticker/render.js
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');
const out = path.join(__dirname, 'cikti');
fs.mkdirSync(out, { recursive: true });
const url = 'file://' + path.join(__dirname, 'sticker.html');
const MM = 96 / 25.4; // CSS px / mm
(async () => {
  const b = await chromium.launch();
  let p = await b.newPage();
  await p.goto(url, { waitUntil: 'networkidle' });
  await p.waitForSelector('body[data-ok]');
  await p.pdf({ path: path.join(out, 'Bi_Tepsi_Sticker_7cm_baski.pdf'), width: '76mm', height: '76mm', printBackground: true, pageRanges: '1' });
  const side = Math.ceil(76 * MM);
  for (const [ad, dpi, q] of [['Bi_Tepsi_Sticker_7cm_600dpi.png', 600, ''], ['Bi_Tepsi_Sticker_7cm_kilavuzlu.png', 300, '?kilavuz=1']]) {
    const pg = await b.newPage({ viewport: { width: side, height: side }, deviceScaleFactor: dpi / 96 });
    await pg.goto(url + q, { waitUntil: 'networkidle' });
    await pg.waitForSelector('body[data-ok]');
    await (await pg.$('#sticker')).screenshot({ path: path.join(out, ad) });
  }
  await b.close();
  console.log('-> ' + out);
})();
