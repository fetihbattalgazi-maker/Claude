// Logo SVG'lerini PNG'ye çevirir (şeffaf zemin). Kullanım: node mutfak/logo/render.js
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');

const svgDir = path.join(__dirname, 'svg');
const pngDir = path.join(__dirname, 'png');
fs.mkdirSync(pngDir, { recursive: true });

// Hedef genişlikler (px). Profil fotoğrafı Instagram için 1080.
const widths = { yatay: 2400, dikey: 1800, profil: 1080, amblem: 1024, muhur: 1200 };

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage();
  for (const f of fs.readdirSync(svgDir).filter(f => f.endsWith('.svg'))) {
    const kind = Object.keys(widths).find(k => f.includes('_' + k));
    const svg = fs.readFileSync(path.join(svgDir, f), 'utf8');
    const m = svg.match(/viewBox="0 0 ([\d.]+) ([\d.]+)"/);
    const w = widths[kind], h = Math.round(w * m[2] / m[1]);
    await page.setViewportSize({ width: w, height: h });
    await page.setContent(`<style>html,body{margin:0;background:transparent}svg{display:block;width:${w}px;height:${h}px}</style>${svg}`);
    await page.screenshot({ path: path.join(pngDir, f.replace('.svg', '.png')), omitBackground: true });
  }
  await browser.close();
  console.log('PNG ->', pngDir);
})();
