// Sticker baskı dosyaları: vektör PDF (76x76 mm, taşma paylı), 600 dpi PNG, kılavuzlu önizleme.
// İki sürüm: çemberli (varsayılan) ve çembersiz (_Sade, ?sade=1). Kullanım: node mutfak/sticker/render.js
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');
const out = path.join(__dirname, 'cikti');
fs.mkdirSync(out, { recursive: true });
const base = 'file://' + path.join(__dirname, 'sticker.html');
const MM = 96 / 25.4; // CSS px / mm
(async () => {
  const b = await chromium.launch();
  const side = Math.ceil(76 * MM);
  for (const [ek, q] of [['', ''], ['_Sade', 'sade=1']]) {
    const p = await b.newPage();
    await p.goto(base + (q ? '?' + q : ''), { waitUntil: 'networkidle' });
    await p.waitForSelector('body[data-ok]');
    await p.pdf({ path: path.join(out, `Bi_Tepsi_Sticker_7cm${ek}_baski.pdf`), width: '76mm', height: '76mm', printBackground: true, pageRanges: '1' });
    for (const [ad, dpi, kq] of [[`Bi_Tepsi_Sticker_7cm${ek}_600dpi.png`, 600, ''], [`Bi_Tepsi_Sticker_7cm${ek}_kilavuzlu.png`, 300, 'kilavuz=1']]) {
      const pg = await b.newPage({ viewport: { width: side, height: side }, deviceScaleFactor: dpi / 96 });
      await pg.goto(base + '?' + [q, kq].filter(Boolean).join('&'), { waitUntil: 'networkidle' });
      await pg.waitForSelector('body[data-ok]');
      await (await pg.$('#sticker')).screenshot({ path: path.join(out, ad) });
    }
  }
  await b.close();
  console.log('-> ' + out);
})();
