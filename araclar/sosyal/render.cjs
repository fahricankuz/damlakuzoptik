// HTML kareleri PNG'ye çevirir: node render.cjs <klasor>
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
(async () => {
  const dir = path.resolve(process.argv[2]);
  const files = fs.readdirSync(dir).filter(f => f.endsWith('.html')).sort();
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 1 });
  for (const f of files) {
    await p.goto('file://' + path.join(dir, f));
    await p.evaluate(() => document.fonts.ready);
    const [w, h] = await p.evaluate(() => [document.body.offsetWidth, document.body.offsetHeight]);
    await p.setViewportSize({ width: w, height: h });
    await p.screenshot({ path: path.join(dir, f.replace('.html', '.png')) });
  }
  await b.close();
  console.log(files.length + ' kare');
})();
