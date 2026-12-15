---
name: neox-animaciones
description: Animaciones de estilo "tarjetas de cristal" para los vídeos de NEOX (rótulo inferior, tarjeta de producto en 3D, pasos con checks, llamada final con brillo, palabra que se enfoca, destello y estado parpadeante), en negro, cobre y naranja. Usar cuando Juankar pida animaciones, tarjetas, rótulos, efectos, motion graphics o "el estilo de las tarjetas" en un vídeo de NEOX, o cuando quiera piezas animadas encima del avatar. No gasta créditos.
---

# Animaciones de NEOX (estilo tarjetas de cristal)

Estilo aprobado por Juankar el 13 de diciembre de 2026, a partir de unas capturas que le gustaron. La muestra está en `contenido-reels/neox-cuenta/muestra_animaciones_neox.mp4`.

Todo se dibuja con código (HTML + Playwright + ffmpeg). No gasta créditos de ElevenLabs. Aun así, enseña primero los textos a Juankar y espera su "ok" antes de montar el vídeo final.

## El estilo

- Tarjetas de cristal oscuro (fondo `rgba(24,20,17,.82)`), con esquinas muy redondeadas y un borde cobre que brilla.
- Iconos dentro de cuadraditos con degradado melocotón a naranja (#ffb36b a #e8772e).
- Tipografía Inter: blanca y en negrita para los titulares, gris claro para los textos pequeños.
- Una palabra clave en naranja (#ff9a4a).
- Las palabras entran desenfocadas y se enfocan una a una.
- Las tarjetas entran girando en 3D con un pequeño rebote.
- Los checks se dibujan solos.
- La llamada final respira con un brillo naranja.
- El naranja es más cobrizo que el dorado de los titulares de siempre (#f5d48a). Se pueden combinar, pero que en una misma pantalla mande uno de los dos.
- No usar el destello con forma de logo de ninguna marca. El nuestro es una estrella de cuatro puntas propia.

## Dónde está el kit

`contenido-reels/neox-cuenta/herramientas/animaciones/`:

- `plantilla.html`: el motor. Lee `anim_data.js` y dibuja cualquier instante con `render(t)`.
- `ejemplo_anim_data.js`: la muestra aprobada, para copiar.
- `render.js`: saca fotos de prueba, fotogramas con fondo o fotogramas transparentes.
- `montar.sh`: hace el vídeo, solo o encima de otro vídeo.
- `neox_vertical.png`: foto de NEOX para el fondo y para la tarjeta.

## Paso a paso

1. Copia el kit a una carpeta de trabajo en el scratchpad: `cp -r contenido-reels/neox-cuenta/herramientas/animaciones <trabajo>` y luego `cp ejemplo_anim_data.js anim_data.js`.
2. Escribe `anim_data.js` con los textos aprobados (ver las piezas abajo).
   - `fondo: "neox_vertical.png"` (o cualquier imagen): vídeo con su propio fondo desenfocado.
   - `fondo: "transparente"`: para poner las piezas encima de un vídeo (el avatar hablando, un plano).
3. Fotos de prueba: `node render.js "$PWD" stills 1.8 4.8 7.4` (los segundos que quieras ver). Míralas:
   - Que ningún texto se corte ni salte de línea donde no debe.
   - Que no tapen la cara de NEOX ni los subtítulos.
4. Vídeo:
   - Solo: `./montar.sh`, que deja `animacion.mp4` (sin sonido).
   - Encima de otro vídeo: `./montar.sh video_base.mp4`, que deja `animacion_encima.mp4` con el audio del vídeo base.
   - Unos 30 segundos de proceso por cada 6 segundos de vídeo.
5. Si va encima del avatar dentro de un capítulo, ten en cuenta dos cosas:
   - Hazlo antes de la mezcla final de música (`mezcla.py` de neox-produccion).
   - Quita del `data_seg.js` los titulares que choquen con las tarjetas. Las dos cosas a la vez en la misma zona no se leen.
6. Guarda el resultado y las fuentes como en neox-produccion (paso 5) y mándaselo a Juankar.

## Las piezas (en `piezas` de `anim_data.js`)

Todas llevan `tipo`, `inicio` y, si quieres que salga antes del final, `fin` (en segundos). `y` mueve la pieza arriba o abajo, en píxeles sobre 1920. En los textos, `*palabra*` sale en naranja. En tarjeta y pasos, `|` es un salto de línea.

- `rotulo`: píldora inferior con icono, titular y subtítulo. Campos: `icono`, `titulo`, `sub`. Por defecto `y: 1380`. El titular, mejor de 4-5 palabras, en una sola línea.
- `tarjeta`: tarjeta grande en 3D con foto redonda y otra tarjeta detrás. Campos:
  - `foto`
  - `arriba` (texto pequeño)
  - `titulo` (grande, con `|`)
  - `etiqueta`
  - `grande` (la cifra o palabra final)
  - `trasera` (número de la tarjeta de atrás, o `false` para quitarla)
  - Por defecto `y: 470`.
- `pasos`: filas numeradas con icono y check que se marca. Campos:
  - `items: [{icono, texto, etiqueta?}]`. Si una fila lleva `etiqueta`, sale ese texto a la derecha en vez del check.
  - `ritmo` (separación de entrada, por defecto 0,35 s)
  - `marca` (segundo en que empiezan los checks) o `marcas: [s1, s2, s3]` (el segundo exacto de cada check, para que coincida con cuando NEOX dice "uno", "dos", "tres")
  - `checks: false` para quitar los checks.
  - Hasta 4 filas caben bien.
- `llamada`: caja final con brillo. Campos: `arriba`, `texto` (por ejemplo "Comenta *LIBRO*") y `tam` (tamaño del texto; baja a 100 si la palabra es larga, como MEREZCO). Por defecto `y: 1260`.
- `subs`: subtítulos grandes en mayúsculas con borde negro. Campo `items: [[inicio, fin, "texto"], ...]`, sacados de los tiempos de la transcripción, en grupos de 2 a 5 palabras cortados en los puntos y las comas. Por defecto `y: 1180`. Quítalos cuando entre la `llamada`, para que no se repita el texto.
- `palabra`: texto grande suelto que se enfoca palabra a palabra. Campos: `texto`, `tam` (tamaño, 120 por defecto), `y`.
- `estado`: línea pequeña con un punto naranja que parpadea ("preparando tu capítulo…"). Campo: `texto`.
- `destello`: estrella naranja que gira. Campos: `x`, `y`.

Iconos disponibles: rayo, lupa, mensaje, corazon, libro, usuario, reloj, casa, escudo, estrella, check, llave, sol. Para uno nuevo, añádelo al objeto `ICON` de `plantilla.html` (trazo de 24x24, sin relleno).

## Ideas de uso

- Los 3 pasos de cada capítulo como `pasos` con checks: es lo que la gente guarda.
- El cierre con palabra clave como `llamada` ("Comenta *LIBRO*", "Escribe *HOY*").
- La frase firma de la serie como `rotulo`.
- La oferta del capítulo 1 gratis como `tarjeta` en los vídeos que lleven a la página del regalo.
- Para Instagram, las mismas piezas en fotos fijas sirven como diapositivas de carrusel (ajusta el tamaño a 1080x1350 si hace falta).

## Reglas

- Las reglas de marca de siempre: "la Divinidad" y "los Ángeles", nada de política ni de oraciones, sin prometer resultados, vídeos marcados como hechos con IA y hashtags fijos.
- Textos cortos. Si una línea no cabe, se acorta el texto. No se reduce la letra hasta que no se lea en un móvil.
- El precio del libro es 19 €. Si sale en una tarjeta, que sea ese.
- Termina siempre con autocrítica.

---

# Anexo: el kit completo (para un chat que no tenga el repositorio)

Si en tu chat no existe la carpeta `contenido-reels/neox-cuenta/herramientas/animaciones/`, créala con estos 4 archivos tal cual. Añade también una foto de NEOX llamada `neox_vertical.png`. Hace falta Node con Playwright (Chromium), ffmpeg y la fuente Inter instalada.

## plantilla.html

````html
<!doctype html><html><head><meta charset="utf-8">
<!-- Kit de animaciones NEOX: tarjetas de cristal oscuro con borde cobre.
     Lee window.ANIM de anim_data.js. render(t) dibuja el instante t (segundos). -->
<style>
:root{--or1:#ffb36b;--or2:#e8772e;--orT:#ff9a4a;--glass:rgba(24,20,17,.82);--edge:rgba(255,170,110,.38)}
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1080px;height:1920px;overflow:hidden;font-family:Inter,sans-serif;color:#fff;background:transparent}
body.fondo{background:#0b0907}
#bg{position:absolute;inset:-60px;background-position:center;background-size:cover;filter:blur(18px) brightness(.38) saturate(.9)}
#warm{position:absolute;inset:0;background:radial-gradient(900px 700px at 70% 30%,rgba(232,119,46,.22),transparent 70%),radial-gradient(800px 900px at 20% 85%,rgba(232,119,46,.14),transparent 70%)}
#stage{position:absolute;inset:0;perspective:1800px}
.p{position:absolute;opacity:0}
.glass{background:var(--glass);border:2px solid var(--edge);border-radius:44px;box-shadow:0 0 0 1px rgba(0,0,0,.4),0 0 60px rgba(232,119,46,.18),inset 0 1px 0 rgba(255,255,255,.08)}
.tile{width:110px;height:110px;border-radius:28px;background:linear-gradient(160deg,var(--or1),var(--or2));display:grid;place-items:center;flex:none;box-shadow:0 8px 30px rgba(232,119,46,.45),inset 0 2px 0 rgba(255,255,255,.35)}
.tile svg{width:56px;height:56px;stroke:#2a1406;fill:none;stroke-width:2.4;stroke-linecap:round;stroke-linejoin:round}
.o{color:var(--orT)}
.w{display:inline-block;white-space:pre}
/* rotulo */
.rotulo{left:60px;right:60px;height:200px;border-radius:100px;display:flex;align-items:center;gap:34px;padding:0 44px}
.rotulo .t1{white-space:nowrap;font-size:58px;font-weight:700;letter-spacing:-.02em}
.rotulo .t2{font-size:36px;color:rgba(255,255,255,.7);margin-top:6px}
.rotulo .ring{margin-left:auto;width:96px;height:96px;border-radius:50%;border:2px solid rgba(255,255,255,.25);flex:none}
/* tarjeta */
.tarjeta{left:120px;width:560px;height:820px;padding:56px}
.tarjeta .av{width:200px;height:200px;border-radius:50%;background-position:50% 24%;background-size:170%;border:3px solid rgba(255,190,130,.6)}
.tarjeta .k{font-size:40px;color:rgba(255,255,255,.75);margin-top:70px}
.tarjeta .h{font-size:68px;font-weight:700;line-height:1.05;letter-spacing:-.02em;margin-top:10px}
.tarjeta hr{border:0;border-top:2px solid rgba(255,255,255,.12);margin:60px 0 30px}
.tarjeta .k2{font-size:36px;color:rgba(255,255,255,.7)}
.tarjeta .big{font-size:84px;font-weight:600;letter-spacing:-.02em}
.trasera{left:470px;width:460px;height:640px}
.trasera .n{position:absolute;right:40px;top:40px;font-size:96px;font-weight:300;color:rgba(255,255,255,.18)}
.trasera .dots{position:absolute;left:40px;bottom:50px;display:flex;gap:14px}.trasera .dots i{width:20px;height:20px;border-radius:50%;background:rgba(255,255,255,.35)}
/* pasos */
.pasos{left:70px;right:70px}
.row{height:190px;border-radius:40px;display:flex;align-items:center;gap:34px;padding:0 40px;margin-bottom:34px}
.num{width:74px;height:74px;border-radius:50%;background:linear-gradient(160deg,var(--or1),var(--or2));color:#2a1406;font-weight:800;font-size:40px;display:grid;place-items:center;flex:none}
.row .tx{font-size:50px;font-weight:600;letter-spacing:-.01em;line-height:1.1}
.ck{width:64px;height:64px;border-radius:50%;border:3px solid rgba(255,255,255,.35);display:grid;place-items:center;flex:none;margin-left:auto}
.ck svg{width:36px;height:36px;stroke:var(--orT);stroke-width:4;fill:none;stroke-linecap:round;stroke-linejoin:round}
.row .lab{margin-left:auto;font-size:28px;letter-spacing:.14em;color:rgba(255,255,255,.55);font-weight:600}
/* llamada */
.llamada{left:70px;right:70px;height:300px;border-radius:52px;display:flex;flex-direction:column;justify-content:center;align-items:center}
.llamada .a{font-size:40px;color:rgba(255,255,255,.7)}
.llamada .b{font-size:120px;font-weight:800;letter-spacing:-.02em;white-space:nowrap}
/* palabra suelta */
.palabra{left:60px;right:60px;text-align:center;font-weight:800;letter-spacing:-.02em;line-height:1.05;text-shadow:0 4px 30px rgba(0,0,0,.6)}
/* estado */
.estado{left:110px;font-size:34px;color:rgba(255,255,255,.75);text-shadow:0 2px 10px rgba(0,0,0,.7)}
.estado b{display:inline-block;width:16px;height:16px;border-radius:50%;background:var(--orT);margin-right:16px;vertical-align:middle}
.subs{left:40px;right:40px;height:160px}
.subs .sub{position:absolute;left:0;right:0;top:0;text-align:center;font-weight:800;font-size:66px;line-height:1.1;text-transform:uppercase;letter-spacing:-.01em;-webkit-text-stroke:10px #000;paint-order:stroke fill;text-shadow:0 6px 20px rgba(0,0,0,.6);opacity:0}
.destello{width:170px;height:170px;filter:drop-shadow(0 0 30px rgba(255,120,60,.9))}
</style></head><body>
<div id="bg"></div><div id="warm"></div><div id="stage"></div>
<script src="anim_data.js"></script>
<script>
const ICON={
 rayo:'<path d="M13 2L4 14h7l-1 8 9-12h-7z"/>',
 lupa:'<circle cx="11" cy="11" r="7"/><path d="M16 16l5 5"/>',
 mensaje:'<path d="M4 5h16v11H9l-5 4z"/>',
 corazon:'<path d="M12 20s-7-4.5-7-10a4 4 0 0 1 7-2.5A4 4 0 0 1 19 10c0 5.5-7 10-7 10z"/>',
 libro:'<path d="M4 5a2 2 0 0 1 2-2h13v16H6a2 2 0 0 0-2 2z"/><path d="M4 19V5"/>',
 usuario:'<circle cx="12" cy="8" r="4"/><path d="M4 21c1-4 4.5-6 8-6s7 2 8 6"/>',
 reloj:'<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 casa:'<path d="M3 11l9-7 9 7"/><path d="M5 10v10h14V10"/>',
 escudo:'<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M9 12l2 2 4-4"/>',
 estrella:'<path d="M12 3l2.6 5.6 6 .7-4.5 4.1 1.2 6L12 16.5 6.7 19.4l1.2-6L3.4 9.3l6-.7z"/>',
 check:'<path d="M5 12l5 5 9-10"/>',
 llave:'<circle cx="8" cy="15" r="4"/><path d="M11 12l9-9M17 6l3 3"/>',
 sol:'<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M2 12h2M20 12h2M5 5l1.5 1.5M17.5 17.5L19 19M5 19l1.5-1.5M17.5 6.5L19 5"/>'
};
const ico=n=>`<svg viewBox="0 0 24 24">${ICON[n]||ICON.rayo}</svg>`;
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
const p=(t,a,b)=>cl((t-a)/(b-a));
const eo=x=>1-Math.pow(1-x,3);
const back=x=>{const c=1.5;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
const esc=s=>String(s??'').replace(/[&<>]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;'}[c]));
// "texto con *palabra* naranja" -> palabras sueltas para el efecto de enfoque
function words(s){return String(s).split(/(\s+)/).filter(x=>x!=='').reduce((a,x)=>{if(/^\s+$/.test(x)&&a.length){a[a.length-1].t+=x}else a.push({t:x});return a},[])
 .map(w=>{const o=/\*/.test(w.t);return `<span class="w${o?' o':''}">${esc(w.t.replace(/\*/g,''))}</span>`}).join('')}
function blurIn(el,k){if(!el)return;el.style.opacity=k;el.style.filter=k>=1?'none':`blur(${(1-k)*18}px)`;el.style.transform=`translateY(${(1-k)*20}px)`}
const A=window.ANIM||{dur:10,piezas:[]};
if(A.fondo&&A.fondo!=='transparente'){document.body.classList.add('fondo');document.getElementById('bg').style.backgroundImage=`url(${A.fondo})`}
else{document.getElementById('bg').remove();document.getElementById('warm').style.opacity=A.calidez??0.6}
const stage=document.getElementById('stage');
const P=A.piezas.map((d,i)=>{
 const e=document.createElement('div');e.className='p '+d.tipo;const y=d.y;let h='';
 if(d.tipo==='rotulo'){e.classList.add('glass');h=`<div class="tile">${ico(d.icono||'rayo')}</div><div><div class="t1">${words(d.titulo)}</div>${d.sub?`<div class="t2">${esc(d.sub)}</div>`:''}</div><div class="ring"></div>`;e.style.top=(y??1380)+'px'}
 if(d.tipo==='tarjeta'){e.classList.add('glass');h=`<div class="av" style="background-image:url(${d.foto||'neox_vertical.png'})"></div><div class="k">${esc(d.arriba)}</div><div class="h">${esc(d.titulo).replace(/\|/g,'<br>')}</div><hr><div class="k2">${esc(d.etiqueta)}</div><div class="big">${esc(d.grande)}</div>`;e.style.top=(y??470)+'px';
  if(d.trasera!==false){const b=document.createElement('div');b.className='p trasera glass';b.innerHTML=`<div class="n">${esc(d.trasera||'02')}</div><div class="dots"><i></i><i></i><i></i><i></i><i></i></div>`;b.style.top=((y??470)+90)+'px';stage.appendChild(b);d._b=b}}
 if(d.tipo==='pasos'){e.innerHTML='';h=d.items.map((it,j)=>`<div class="row glass"><div class="num">${j+1}</div><div class="tile">${ico(it.icono)}</div><div class="tx">${esc(it.texto).replace(/\|/g,'<br>')}</div>${it.etiqueta?`<div class="lab">${esc(it.etiqueta)}</div>`:(d.checks===false?'':`<div class="ck">${ico('check')}</div>`)}</div>`).join('');e.style.top=(y??430)+'px'}
 if(d.tipo==='llamada'){e.classList.add('glass');h=`${d.arriba?`<div class="a">${esc(d.arriba)}</div>`:''}<div class="b"${d.tam?` style="font-size:${d.tam}px"`:''}>${words(d.texto)}</div>`;e.style.top=(y??1260)+'px'}
 if(d.tipo==='palabra'){h=words(d.texto);e.style.top=(y??800)+'px';e.style.fontSize=(d.tam||120)+'px'}
 if(d.tipo==='estado'){h=`<b></b>${esc(d.texto)}`;e.style.top=(y??1600)+'px'}
 if(d.tipo==='subs'){e.style.top=(y??1180)+'px';h=d.items.map((s,j)=>`<div class="sub" data-i="${j}">${words(s[2])}</div>`).join('')}
 if(d.tipo==='destello'){h=`<svg viewBox="-50 -50 100 100" width="100%" height="100%"><g fill="#ff7a45"><path d="M0-48 L7-7 48 0 7 7 0 48 -7 7 -48 0 -7-7Z"/><circle r="9" fill="#ffd2a8"/></g></svg>`;e.style.left=(d.x??820)+'px';e.style.top=(y??420)+'px'}
 e.innerHTML=h;stage.appendChild(e);d._e=e;return d});
const OUT=.45; // segundos que dura la salida
window.render=function(t){
 const bg=document.getElementById('bg');if(bg)bg.style.transform=`scale(${1+t*0.012})`;
 for(const d of P){const e=d._e,a=d.inicio,z=d.fin??A.dur+1;const out=eo(p(t,z-OUT,z));const vis=t>=a-.01&&t<=z+.01;
  if(!vis){e.style.opacity=0;if(d._b)d._b.style.opacity=0;continue}
  if(d.tipo==='rotulo'){const k=eo(p(t,a,a+.7));e.style.opacity=k*(1-out);e.style.transform=`translateY(${(1-k)*120+out*40}px) scale(${.96+.04*k})`;
   const nw=e.querySelectorAll('.t1 .w').length,st=Math.min(.2,1.2/Math.max(nw,1));e.querySelectorAll('.t1 .w').forEach((w,i)=>blurIn(w,eo(p(t,a+.3+i*st,a+.7+i*st))));blurIn(e.querySelector('.t2'),eo(p(t,a+.5+nw*st,a+1+nw*st)))}
  if(d.tipo==='tarjeta'){const k=back(p(t,a,a+.9)),k2=eo(p(t,a+.3,a+1.2));e.style.opacity=cl(p(t,a,a+.4))*(1-out);
   e.style.transform=`translateX(${(1-k)*700-out*300}px) rotateY(${(1-k)*-35+12}deg) rotateZ(-2deg)`;
   if(d._b){d._b.style.opacity=cl(p(t,a+.3,a+.7))*(1-out);d._b.style.transform=`translateX(${(1-k2)*600-out*200}px) rotateY(${(1-k2)*-30+18}deg) translateZ(-120px)`}
   ['.k','.h','hr','.k2','.big'].forEach((s,i)=>blurIn(e.querySelector(s),eo(p(t,a+.7+i*.18,a+1.2+i*.18))))}
  if(d.tipo==='pasos'){e.style.opacity=1-out;const gap=d.ritmo??.35,ck=d.marca??(a+1.3);
   e.querySelectorAll('.row').forEach((r,i)=>{const k=back(p(t,a+i*gap,a+.6+i*gap));r.style.opacity=cl(p(t,a+i*gap,a+.3+i*gap));r.style.transform=`translateY(${(1-k)*80}px) scale(${.92+.08*k})`;
    const m0=d.marcas?d.marcas[i]:ck+i*.3,c=eo(p(t,m0,m0+.3)),cc=r.querySelector('.ck');if(cc){cc.style.borderColor=`rgba(255,154,74,${c>0?.35+.65*c:0})`;if(c<=0)cc.style.borderColor='';const pt=cc.querySelector('path');pt.style.strokeDasharray=30;pt.style.strokeDashoffset=30*(1-c)}
    r.style.borderColor=c>.5?'rgba(255,170,110,.7)':''})}
  if(d.tipo==='llamada'){const k=back(p(t,a,a+.6));e.style.opacity=cl(p(t,a,a+.3))*(1-out);e.style.transform=`scale(${.85+.15*k})`;
   e.style.boxShadow=`0 0 ${40+50*Math.sin(t*5)**2}px rgba(232,119,46,.45)`;e.querySelectorAll('.b .w').forEach((w,i)=>blurIn(w,eo(p(t,a+.3+i*.25,a+.8+i*.25))))}
  if(d.tipo==='palabra'){e.style.opacity=1-out;e.querySelectorAll('.w').forEach((w,i)=>blurIn(w,eo(p(t,a+i*.2,a+.5+i*.2))))}
  if(d.tipo==='estado'){e.style.opacity=cl(p(t,a,a+.4))*(1-out);e.querySelector('b').style.opacity=.4+.6*Math.abs(Math.sin(t*4))}
  if(d.tipo==='subs'){e.style.opacity=1;e.querySelectorAll('.sub').forEach((s,j)=>{const it=d.items[j],on=t>=it[0]&&t<it[1];s.style.opacity=on?1:0;
    if(on){const k=eo(p(t,it[0],it[0]+.15));s.style.transform=`scale(${.9+.1*k})`}})}
  if(d.tipo==='destello'){const k=eo(p(t,a,a+.6))*(1-out);e.style.opacity=k;e.style.transform=`scale(${.3+.7*k}) rotate(${t*40}deg)`}
 }};
render(0);
</script></body></html>
````

## render.js

````js
// Uso: node render.js <carpeta> stills [t1 t2 ...]   -> fotos de prueba s0000.png...
//      node render.js <carpeta> video                 -> frames/f0000.jpg (con fondo)
//      node render.js <carpeta> alpha                 -> frames/a0000.png (transparente, para poner encima de un vídeo)
// La carpeta tiene que tener plantilla.html y anim_data.js (y las imágenes que usen).
const { chromium } = require('playwright');
const path = require('path'); const fs = require('fs');
(async () => {
  const dir = path.resolve(process.argv[2] || '.'), mode = process.argv[3] || 'stills';
  const fps = 30;
  const b = await chromium.launch();
  const pg = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await pg.goto('file://' + path.join(dir, 'plantilla.html'));
  await pg.evaluate(() => document.fonts.ready);
  await pg.waitForTimeout(400);
  const dur = await pg.evaluate(() => window.ANIM.dur);
  const out = path.join(dir, mode === 'stills' ? '.' : 'frames'); fs.mkdirSync(out, { recursive: true });
  let times = mode === 'stills' ? process.argv.slice(4).map(Number) : [...Array(Math.round(dur * fps)).keys()].map(i => i / fps);
  if (mode === 'stills' && !times.length) times = [0.25, 0.5, 0.75, 0.95].map(f => +(f * dur).toFixed(2));
  for (let i = 0; i < times.length; i++) {
    await pg.evaluate(t => window.render(t), times[i]);
    const n = String(i).padStart(4, '0');
    if (mode === 'video') await pg.screenshot({ path: path.join(out, `f${n}.jpg`), type: 'jpeg', quality: 92 });
    else if (mode === 'alpha') await pg.screenshot({ path: path.join(out, `a${n}.png`), omitBackground: true });
    else await pg.screenshot({ path: path.join(out, `s${n}.png`) });
  }
  await b.close();
  console.log(`${mode}: ${times.length} imágenes`);
})();
````

## montar.sh

````bash
#!/usr/bin/env bash
# Monta el vídeo final de las animaciones.
#   ./montar.sh                      -> animacion.mp4 con su propio fondo (fondo: imagen en anim_data.js), sin sonido
#   ./montar.sh video_base.mp4       -> animacion_encima.mp4: las piezas encima de un vídeo (fondo: "transparente"),
#                                       con el audio del vídeo base
set -euo pipefail
cd "$(dirname "$0")"
rm -rf frames
if [ $# -ge 1 ]; then
  node render.js "$PWD" alpha
  ffmpeg -y -loglevel error -i "$1" -framerate 30 -i frames/a%04d.png \
    -filter_complex "[0:v]scale=1080:1920,setsar=1,fps=30[b];[b][1:v]overlay=0:0:eof_action=pass[v]" \
    -map "[v]" -map 0:a? -c:v libx264 -pix_fmt yuv420p -crf 19 -c:a copy animacion_encima.mp4
  echo "Listo: animacion_encima.mp4"
else
  node render.js "$PWD" video
  ffmpeg -y -loglevel error -framerate 30 -i frames/f%04d.jpg -c:v libx264 -pix_fmt yuv420p -crf 20 animacion.mp4
  echo "Listo: animacion.mp4"
fi
````

## ejemplo_anim_data.js

````js
// Ejemplo: la muestra de 10 s aprobada por Juankar el 13 de diciembre de 2026.
// Copia este archivo como anim_data.js en la carpeta de trabajo y cambia los textos.
// Tiempos en segundos. "fin" es cuando la pieza termina de salir.
// En los textos, *palabra* sale en naranja. En tarjeta y pasos, "|" es un salto de línea.
window.ANIM = {
  dur: 10,                      // duración total en segundos
  fondo: "neox_vertical.png",   // imagen desenfocada de fondo, o "transparente" para ponerlo encima de un vídeo
  piezas: [
    { tipo: "rotulo", inicio: 0.2, fin: 3.5, icono: "rayo", titulo: "Manifiestas lo que *toleras*", sub: "no lo que pides" },
    { tipo: "tarjeta", inicio: 3.3, fin: 6.7, foto: "neox_vertical.png", arriba: "el capítulo 1 de", titulo: "El Gran|Manifestador", etiqueta: "para ti", grande: "Gratis", trasera: "02" },
    { tipo: "destello", inicio: 4.3, fin: 6.7, x: 820, y: 420 },
    { tipo: "pasos", inicio: 6.6, marca: 7.9, items: [
        { icono: "lupa", texto: "Mira lo que|toleras" },
        { icono: "mensaje", texto: "Dilo en|voz alta" },
        { icono: "rayo", texto: "Hazlo|hoy" } ] },
    { tipo: "estado", inicio: 6.6, fin: 8.7, texto: "preparando tu capítulo…" },
    { tipo: "llamada", inicio: 8.6, arriba: "Si quieres el capítulo 1", texto: "Comenta *LIBRO*" }
  ]
};
````
