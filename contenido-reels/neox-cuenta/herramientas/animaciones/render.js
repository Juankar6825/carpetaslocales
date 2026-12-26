// Uso: node render.js <carpeta> stills [t1 t2 ...]   -> fotos de prueba s0000.png...
//      node render.js <carpeta> video [desde-hasta]   -> frames/f0000.jpg (con fondo)
//      node render.js <carpeta> alpha [desde-hasta]   -> frames/a0000.png (transparente, para poner encima de un vídeo)
//      node render.js <carpeta> calco [t1 t2 ...]     -> s0000.png transparentes, para probarlas encima de un fotograma
// Con "desde-hasta" (el último no se incluye) se reparte el trabajo en varios procesos.
// Fotogramas por segundo: los que diga ANIM.fps en anim_data.js; si no dice nada, 30.
// La carpeta tiene que tener plantilla.html y anim_data.js (y las imágenes que usen).
const { chromium } = require('playwright');
const path = require('path'); const fs = require('fs');
(async () => {
  const dir = path.resolve(process.argv[2] || '.'), mode = process.argv[3] || 'stills';
  const b = await chromium.launch();
  const pg = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await pg.goto('file://' + path.join(dir, 'plantilla.html'));
  await pg.evaluate(() => document.fonts.ready);
  await pg.waitForTimeout(400);
  const { dur, fps } = await pg.evaluate(() => ({ dur: window.ANIM.dur, fps: window.ANIM.fps || 30 }));
  const fotos = mode === 'stills' || mode === 'calco';
  const out = path.join(dir, fotos ? '.' : 'frames'); fs.mkdirSync(out, { recursive: true });
  let times = fotos ? process.argv.slice(4).map(Number) : [...Array(Math.round(dur * fps)).keys()].map(i => i / fps);
  if (fotos && !times.length) times = [0.25, 0.5, 0.75, 0.95].map(f => +(f * dur).toFixed(2));
  let i0 = 0;
  if (!fotos && process.argv[4]) { const [a, z] = process.argv[4].split('-').map(Number); i0 = a; times = times.slice(a, z); }
  for (let i = 0; i < times.length; i++) {
    await pg.evaluate(t => window.render(t), times[i]);
    const n = String(i + i0).padStart(4, '0');
    if (mode === 'video') await pg.screenshot({ path: path.join(out, `f${n}.jpg`), type: 'jpeg', quality: 92 });
    else if (mode === 'alpha') await pg.screenshot({ path: path.join(out, `a${n}.png`), omitBackground: true });
    else await pg.screenshot({ path: path.join(out, `s${n}.png`), omitBackground: mode === 'calco' });
  }
  await b.close();
  console.log(`${mode}: ${times.length} imágenes`);
})();
