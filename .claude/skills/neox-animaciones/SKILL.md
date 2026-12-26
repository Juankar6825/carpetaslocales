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
