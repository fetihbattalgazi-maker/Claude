const { chromium } = require('playwright'); const path = require('path');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 2160, height: 1200 } });
  await p.goto('file://' + path.join(__dirname, 'fontlar.html'), { waitUntil: 'networkidle' }); await p.evaluate(() => document.fonts.ready);
  await (await p.$('#s')).screenshot({ path: path.join(__dirname, 'out', '00_font_secenekleri.png') }); await b.close(); })();
