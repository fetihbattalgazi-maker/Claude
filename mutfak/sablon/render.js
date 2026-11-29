// Instagram şablonlarını PNG olarak çıkarır.
// Kullanım: node mutfak/sablon/render.js "Gün Kurusu"
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');

const ad = process.argv[2] || 'Gün Kurusu';
const out = path.join(__dirname, 'out');
fs.mkdirSync(out, { recursive: true });

const names = ['01_urun', '02_menu_tatli', '03_menu_yemek', '04_story_gunun_menusu', '05_acilis_duyurusu',
  '07_tanisma_paketi', '08_kutu_etiketi',
  '06_kapak_menu', '06_kapak_siparis', '06_kapak_yorumlar', '06_kapak_teslimat', '06_kapak_pastalar',
  '06_kapak_mutfagimiz', '06_kapak_kampanya'];

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1400, height: 1000 } });
  const url = 'file://' + path.join(__dirname, 'sablonlar.html') + '?ad=' + encodeURIComponent(ad);
  await page.goto(url, { waitUntil: 'networkidle' });
  await page.evaluate(() => document.fonts.ready);
  const pages = await page.$$('.page');
  for (let i = 0; i < pages.length; i++) {
    await pages[i].screenshot({ omitBackground: true, path: path.join(out, (names[i] || 'sablon_' + i) + '.png') });
  }
  await browser.close();
  console.log(pages.length + ' şablon -> ' + out);
})();
