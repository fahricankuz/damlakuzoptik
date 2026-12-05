// Telefon önizlemelerini PNG'ye çevirir ve tek bir panoda birleştirir: node mockup-render.cjs <klasor>
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
(async () => {
  const dir = path.resolve(process.argv[2]);
  const files = fs.readdirSync(dir).filter(f => f.endsWith('.html') && !f.startsWith('pano')).sort();
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 430, height: 932 }, deviceScaleFactor: 2 });
  for (const f of files) {
    await p.goto('file://' + path.join(dir, f)); await p.evaluate(() => document.fonts.ready);
    await p.screenshot({ path: path.join(dir, f.replace('.html', '.png')) });
  }
  // pano: telefon çerçeveleri yan yana
  const cards = files.map(f => {
    const t = f.replace('.html', '').replace(/^\d-/, '').replace(/-/g, ' ');
    return `<figure><div class="ph"><img src="${f.replace('.html', '.png')}"></div><figcaption>${t}</figcaption></figure>`;
  }).join('');
  const pano = `<!doctype html><html><head><meta charset="utf-8"><style>
    body{margin:0;background:#e9e6e1;font-family:sans-serif;display:flex;gap:56px;padding:64px;width:max-content}
    figure{margin:0;text-align:center}
    .ph{width:430px;height:932px;border-radius:56px;padding:14px;background:#111;box-shadow:0 30px 60px rgba(0,0,0,.25)}
    .ph img{width:430px;height:932px;border-radius:44px;display:block;width:100%;height:100%}
    figcaption{margin-top:22px;font-size:22px;color:#444;text-transform:capitalize;letter-spacing:.04em}
  </style></head><body>${cards}</body></html>`;
  fs.writeFileSync(path.join(dir, 'pano.html'), pano);
  const q = await b.newPage({ viewport: { width: 400, height: 400 }, deviceScaleFactor: 1 });
  await q.goto('file://' + path.join(dir, 'pano.html'));
  const [w, h] = await q.evaluate(() => [document.body.scrollWidth, document.body.scrollHeight]);
  await q.setViewportSize({ width: w, height: h });
  await q.screenshot({ path: path.join(dir, 'pano.png') });
  await b.close(); console.log(files.length + ' ekran + pano');
})();
