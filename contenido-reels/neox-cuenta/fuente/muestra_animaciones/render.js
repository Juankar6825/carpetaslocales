const { chromium } = require('playwright');
const path = require('path'); const fs = require('fs');
(async () => {
  const dir = process.argv[2], mode = process.argv[3] || 'stills';
  const b = await chromium.launch();
  const pg = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await pg.goto('file://' + path.join(dir, 'demo.html'));
  await pg.waitForTimeout(500);
  const out = path.join(dir, 'frames'); fs.mkdirSync(out, { recursive: true });
  const times = mode === 'stills' ? [1.8, 4.8, 7.4, 9.6] : [...Array(300).keys()].map(i => i / 30);
  for (let i = 0; i < times.length; i++) {
    await pg.evaluate(t => window.render(t), times[i]);
    await pg.screenshot({ path: path.join(out, (mode === 'stills' ? 's' : 'f') + String(i).padStart(4, '0') + (mode === 'stills' ? '.png' : '.jpg')), type: mode === 'stills' ? 'png' : 'jpeg', ...(mode === 'stills' ? {} : { quality: 92 }) });
  }
  await b.close();
})();
