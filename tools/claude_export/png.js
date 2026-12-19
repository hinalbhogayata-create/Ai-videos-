// फ़्लायर HTML → PNG (Chromium/Playwright). Usage: node png.js <dir> name:w:h ...
const { chromium } = require('playwright');
(async () => {
  const [dir, ...items] = process.argv.slice(2);
  const b = await chromium.launch();
  for (const it of items) {
    const [n, w, h] = it.split(':');
    const p = await b.newPage({ viewport: { width: +w, height: +h }, deviceScaleFactor: 1 });
    await p.goto('file://' + dir + '/' + n + '.html'); await p.waitForTimeout(2000);
    await p.screenshot({ path: dir + '/' + n + '.png' }); await p.close();
  }
  await b.close();
})();
