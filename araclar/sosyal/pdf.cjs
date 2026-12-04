// Her HTML kareyi 1080x1350 PDF sayfasına çevirir: node pdf.cjs <klasor>
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
(async () => {
  const dir = path.resolve(process.argv[2]);
  const files = fs.readdirSync(dir).filter(f => f.endsWith('.html')).sort();
  const b = await chromium.launch(); const p = await b.newPage();
  for (const f of files) {
    await p.goto('file://' + path.join(dir, f)); await p.evaluate(() => document.fonts.ready);
    await p.pdf({ path: path.join(dir, f.replace('.html', '.pdf')), width: '1080px', height: '1350px', printBackground: true, pageRanges: '1' });
  }
  await b.close(); console.log(files.length + ' pdf');
})();
