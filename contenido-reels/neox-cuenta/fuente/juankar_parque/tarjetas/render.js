// Uso: node render.js <carpeta> stills [t1 t2 ...]   -> fotos de prueba s0000.png...
//      node render.js <carpeta> video                 -> frames/f0000.jpg (con fondo)
//      node render.js <carpeta> alpha                 -> frames/a0000.png (transparente, para poner encima de un vídeo)
// La carpeta tiene que tener plantilla.html y anim_data.js (y las imágenes que usen).
const { chromium } = require('playwright');
const path = require('path'); const fs = require('fs');
(async () => {
  const dir = path.resolve(process.argv[2] || '.'), mode = process.argv[3] || 'stills';
  const fps = 25;
  const b = await chromium.launch();
  const pg = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await pg.goto('file://' + path.join(dir, 'plantilla.html'));
  await pg.evaluate(() => document.fonts.ready);
  await pg.waitForTimeout(400);
  const dur = await pg.evaluate(() => window.ANIM.dur);
  const out = path.join(dir, mode === 'stills' ? '.' : 'frames'); fs.mkdirSync(out, { recursive: true });
  let times = mode === 'stills' ? process.argv.slice(4).map(Number) : [...Array(Math.round(dur * fps)).keys()].map(i => i / fps);
  const rango = process.argv[4] ? process.argv[4].split('-').map(Number) : null; let idx0 = 0; if (mode === 'alpha' && rango) { idx0 = rango[0]; times = times.slice(rango[0], rango[1]); }
  if (mode === 'stills' && !times.length) times = [0.25, 0.5, 0.75, 0.95].map(f => +(f * dur).toFixed(2));
  for (let i = 0; i < times.length; i++) {
    await pg.evaluate(t => window.render(t), times[i]);
    const n = String(i + idx0).padStart(4, '0');
    if (mode === 'video') await pg.screenshot({ path: path.join(out, `f${n}.jpg`), type: 'jpeg', quality: 92 });
    else if (mode === 'alpha') await pg.screenshot({ path: path.join(out, `a${n}.png`), omitBackground: true });
    else await pg.screenshot({ path: path.join(out, `s${n}.png`), omitBackground: true });
  }
  await b.close();
  console.log(`${mode}: ${times.length} imágenes`);
})();
