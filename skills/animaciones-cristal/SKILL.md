---
name: animaciones-cristal
description: Animaciones y diapositivas con estilo de "tarjetas de cristal" oscuras con borde de color que brilla (rótulo inferior, tarjeta en 3D, lista de pasos con checks, llamada final con brillo, palabras que se enfocan, subtítulos, destello). Sirve para vídeos verticales de TikTok, Reels o Shorts, para piezas encima de otro vídeo y para presentaciones o diapositivas con esos efectos. Usar cuando Juankar pida animaciones, tarjetas animadas, rótulos, motion graphics, "el estilo de las tarjetas", "el estilo NEOX" o diapositivas con esos efectos, en cualquier proyecto (NEOX, Efincas10 u otro).
---

# Animaciones de tarjetas de cristal

Estilo aprobado por Juankar en diciembre de 2026 para los vídeos de NEOX. Se puede usar en cualquier proyecto cambiando los colores. Todo se dibuja con código (HTML + Playwright + ffmpeg): no gasta créditos de ningún servicio.

Antes de montar el vídeo final, enseña los textos a Juankar y espera su "ok". Responde siempre en español de España, cercano, sin que suene a IA, y termina con una autocrítica breve.

## El estilo

- Tarjetas de cristal oscuro (`rgba(24,20,17,.82)`) con esquinas muy redondeadas y un borde de color que brilla.
- Iconos dentro de cuadraditos con degradado.
- Tipografía Inter: titulares blancos en negrita, textos pequeños en gris claro y una palabra clave de color.
- Las palabras entran desenfocadas y se enfocan una a una. Las tarjetas giran en 3D con un pequeño rebote. Los checks se dibujan solos. La llamada final respira con un brillo.

### Colores por proyecto

Se cambian en las tres variables del principio de `kit/plantilla.html` (`--or1`, `--or2` y `--orT`) y en el color del borde (`--edge`):

- NEOX (por defecto): cobre y naranja. `--or1:#ffb36b; --or2:#e8772e; --orT:#ff9a4a; --edge:rgba(255,170,110,.38)`.
- Efincas10: azul y naranja corporativos. Pregunta a Juankar los códigos exactos si no los tienes en el proyecto. No los inventes.
- Otro proyecto: pregunta los colores de la marca.

En presentaciones serias (juntas de vecinos, clientes) baja el brillo y la velocidad: que los efectos acompañen y no distraigan.

## El kit (carpeta `kit/` de esta skill)

- `plantilla.html`: el motor. Lee `anim_data.js` y dibuja cualquier instante con `render(t)`. Lienzo de 1080x1920 (vertical).
- `ejemplo_anim_data.js`: un ejemplo completo para copiar.
- `render.js`: saca fotos de prueba (`stills`), fotogramas con fondo (`video`) o transparentes (`alpha`).
- `montar.sh`: hace el vídeo, solo o encima de otro vídeo.

Necesita Node con Playwright (Chromium), ffmpeg y la fuente Inter. Si falta algo, dilo antes de empezar.

## Vídeo paso a paso

1. Copia la carpeta `kit/` a una carpeta de trabajo y renombra `ejemplo_anim_data.js` a `anim_data.js`.
2. Escribe en `anim_data.js` los textos aprobados (ver las piezas abajo). Elige el fondo:
   - `fondo: "foto.png"`: vídeo con esa imagen desenfocada de fondo. Pon la imagen en la carpeta.
   - `fondo: "transparente"`: para poner las piezas encima de otro vídeo.
3. Fotos de prueba: `node render.js "$PWD" stills 2 5 8`, con los segundos que quieras ver. Mira que ningún texto se corte ni se salga de su tarjeta, y que no tape caras ni subtítulos.
4. Vídeo:
   - Solo: `./montar.sh` deja `animacion.mp4`, sin sonido.
   - Encima de otro vídeo: `./montar.sh video_base.mp4` deja `animacion_encima.mp4`, con el audio del vídeo base.
   - Tarda unos 30 segundos de proceso por cada 6 segundos de vídeo.
5. Si quieres música, mézclala después con ffmpeg (volumen de la música en torno a 0,12 y loudnorm a -14 LUFS).

## Las piezas (en `piezas` de `anim_data.js`)

Todas llevan `tipo` e `inicio`, y opcionalmente `fin`, en segundos. `y` mueve la pieza arriba o abajo, en píxeles sobre 1920. En los textos, `*palabra*` sale en color. En tarjeta y pasos, `|` es un salto de línea.

- `rotulo`: píldora inferior con icono, titular y subtítulo (`icono`, `titulo`, `sub`). Titular corto, de 2 a 5 palabras, para que no se salga.
- `tarjeta`: tarjeta grande en 3D con foto redonda y otra tarjeta detrás. Campos:
  - `foto` (pon siempre una imagen en la carpeta)
  - `arriba`
  - `titulo` (con `|`)
  - `etiqueta`
  - `grande`
  - `trasera` (número de la tarjeta de atrás, o `false` para quitarla)
- `pasos`: filas numeradas con icono y check. Campos:
  - `items: [{icono, texto, etiqueta?}]`
  - `ritmo` (separación de entrada)
  - `marca` (cuándo empiezan los checks) o `marcas: [s1, s2, s3]` (el segundo exacto de cada check)
  - `checks: false` para quitarlos
  - Caben bien hasta 4 filas.
- `llamada`: caja final con brillo (`arriba`, `texto`, `tam` para bajar el tamaño si la palabra es larga).
- `palabra`: texto grande suelto que se enfoca palabra a palabra (`texto`, `tam`, `y`). Vale también para etiquetas pequeñas arriba.
- `subs`: subtítulos grandes en mayúsculas con borde negro. `items: [[inicio, fin, "texto"], ...]`, por frases completas de 2 a 6 palabras, nunca cortando a mitad de frase.
- `estado`: línea pequeña con un punto que parpadea (`texto`).
- `destello`: estrella de cuatro puntas que gira (`x`, `y`). Es un diseño propio: no lo sustituyas por el logo de ninguna marca.

Iconos: rayo, lupa, mensaje, corazon, libro, usuario, reloj, casa, escudo, estrella, check, llave, sol. Para uno nuevo, añádelo al objeto `ICON` de `plantilla.html` (trazo de 24x24, sin relleno).

## Diapositivas

Para presentaciones con estos efectos, haz una página HTML de diapositivas en lugar de un vídeo:

- Copia de `kit/plantilla.html` el bloque de estilos (`.glass`, `.tile`, `.rotulo`, `.tarjeta`, `.row`, `.num`, `.ck`, `.llamada`, `.o`) y las funciones de animación (`blurIn`, `eo`, `back`).
- Cada diapositiva es una pantalla con 1 a 3 piezas. Al entrar en ella se lanza su animación: el reloj `t` empieza en 0 en cada diapositiva y avanza con `requestAnimationFrame`.
- Navegación con flechas del teclado, toque en pantalla y un indicador de página discreto.
- Formato:
  - Horizontal 16:9 para proyectar o compartir pantalla. Recoloca las piezas a lo ancho: tarjeta a la izquierda y lista a la derecha, por ejemplo.
  - Vertical 9:16 para verla en el móvil.
- Una idea por diapositiva. Textos cortos. La palabra clave en color.
- Si hace falta un PDF o imágenes, saca cada diapositiva con una captura de Playwright en su estado final.
- Si en ese entorno se pueden publicar páginas (artefactos), publícala y pasa el enlace.

## Reglas

- Textos cortos. Si una línea no cabe, se acorta el texto. No se reduce la letra hasta que no se lea en un móvil.
- No inventes datos, precios ni cifras: usa solo los que dé Juankar.
- En contenido de NEOX se aplican además sus reglas de marca: "la Divinidad" (nunca Dios), "los Ángeles" (nunca Espíritu Santo), nada de política ni de oraciones, sin prometer resultados, vídeos marcados como hechos con IA y los hashtags fijos de la cuenta.
