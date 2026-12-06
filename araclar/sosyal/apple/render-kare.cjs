// Animasyonlu HTML'i (window.render(t)) kare kare JPEG'e çevirir.
// Kullanım: node render-kare.cjs <html> <cikti_klasoru> <sure_sn> [fps] [tek_kare_sn,...]
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
(async () => {
  const [html, out, sure, fpsArg, tekArg] = process.argv.slice(2);
  const fps = parseInt(fpsArg || '30');
  fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  const [hp, q] = html.split('?');
  await p.goto('file://' + path.resolve(hp) + (q ? '?' + q : ''));
  await p.evaluate(() => document.fonts.ready);
  await p.waitForTimeout(300);
  const zamanlar = tekArg ? tekArg.split(',').map(Number)
    : Array.from({ length: Math.round(parseFloat(sure) * fps) }, (_, i) => i / fps);
  let i = 0;
  for (const t of zamanlar) {
    await p.evaluate(t => window.render(t), t);
    const ad = tekArg ? `t${t.toFixed(2)}.jpg` : `k${String(i).padStart(5, '0')}.jpg`;
    await p.screenshot({ path: path.join(out, ad), type: 'jpeg', quality: 94 });
    i++;
  }
  await b.close();
  console.log(i + ' kare');
})();
