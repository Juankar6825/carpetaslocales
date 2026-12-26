---
name: juankar-produccion
description: Cómo se hace un vídeo en el que sale Juankar en persona, con su cara y su voz de verdad, con la misma receta que los de NEOX. Usar siempre que Juankar mande una grabación suya, pida un vídeo "mío", "de Juankar" o "en el que salgo yo", quiera cambiar el fondo de un vídeo suyo o pida un guion para grabarse. Se usa junto con viral-neox, neox-produccion y neox-animaciones.
---

# Vídeos en los que sale Juankar

Regla de Juankar (26 de diciembre de 2026): todo lo que se usa para hacer los vídeos de NEOX se usa también para los suyos, con las mismas skills y las mismas instrucciones, para que salgan igual.

Antes de empezar, carga y sigue estas skills. Donde digan "NEOX", vale también para Juankar:

1. `viral-neox`: la idea, el gancho y el guion.
2. `neox-produccion`: los pasos, las comprobaciones, el coste y la publicación.
3. `neox-animaciones`: las tarjetas.
4. `neox-instagram`, si va a Instagram.

Esta skill solo cuenta lo que cambia porque la persona es de verdad. Si algo choca, manda lo que pone aquí.

## Lo que tiene que salir igual que en NEOX

Repásalo antes de darle el vídeo:

- Dura entre 28 y 32 segundos, con 80-85 palabras.
- Gancho con giro en los 3 primeros segundos. Después, lo que le pasaba, la identidad, los 3 pasos, cómo se siente y el cierre.
- La historia es real y la ha contado él.
- Arriba, el rótulo "JUANKAR · TEMA", igual que el de NEOX: pieza `palabra` con `tam: 34` e `y: 110`. Si el fondo es muy claro y no se lee, usa la pieza `firma`, que lleva una sombra detrás.
- Todo lo que dice sale en pantalla, palabra a palabra y en el momento en que lo dice (`subs` en `y: 1400` y tarjetas con `tiempos`). El modelo a copiar es `fuente/obra_todos/planos/anim_data.js`.
- Los 3 pasos salen en tarjetas con checks (pieza `pasos`).
- Mientras cuenta lo que le pasaba, 2 o 3 planos de apoyo.
- El encuadre cambia con cada frase.
- Cierra con una pregunta cerrada y la palabra clave (pieza `llamada`).
- La música, los golpes y el volumen final son los de siempre (`mezcla.py`).
- El texto de la publicación, los hashtags y la marca de contenido hecho con IA son los mismos. La marca va siempre, porque el fondo es de IA.
- Primero el guion y su ok. Después, el coste y su ok. Al entregar, autocrítica.

## Lo único que cambia

| En NEOX | En Juankar |
| --- | --- |
| La voz se crea en ElevenLabs | Es la suya. Se quitan silencios y repeticiones y se iguala el volumen, nada más. No se acelera |
| La cara y los gestos son un avatar | Es él, recortado de su grabación. Solo se iguala la luz con la del fondo |
| Los labios se sincronizan con IA | Son los suyos. Se comprueba que van a tiempo (desfase 0) |
| La transcripción se hace en ElevenLabs | Se hace aquí, en local. Su voz no se manda a ningún sitio |
| Puede haber otros personajes a su lado | Nadie a su lado |
| En los planos de apoyo sale NEOX | No sale su cara: manos, objetos, sitios o gente de espaldas. Si habla de NEOX, planos de NEOX que ya existen, que son gratis |
| El vídeo y las fuentes van a GitHub | A GitHub solo van el plan y los datos. Su cara y su voz, nunca: el repositorio es público |
| Se publica en @neoxmanifestador | Pregúntale en qué canal va |

## Su imagen

- No se cambian su cara, su cuerpo, sus gestos, sus labios ni sus palabras. Si falta una frase, se le pide que la grabe.
- No se clona su voz ni se hace un avatar con su cara. Si algún día lo pide él, explícale antes que habría que mandar su cara y su voz a ElevenLabs, y espera su ok.
- Nada de sitios que se reconozcan ni de personas con las que no estuvo.
- Nada de pasos simulados: probó el vaivén de andar y pidió quitarlo. Si tiene que ir andando, que se grabe andando.

## El guion para que se grabe

La misma estructura y las mismas reglas que en `viral-neox`, en primera persona y hablando como Juankar. NEOX, si sale, es el personaje con el que cuenta lo que vive.

Dáselo así:

- Solo el texto que tiene que decir, en frases cortas, una por línea y sin negritas.
- La pregunta final con la palabra clave, incluida.
- Debajo, cómo grabarse.

## Cómo tiene que grabarse (mándaselo con el guion)

- Móvil en vertical, a la altura de los ojos y apoyado en algo, más o menos a un metro.
- Que se le vea de la cabeza a la cintura, con un poco de aire por encima.
- Luz de frente, por ejemplo una ventana delante. Nunca detrás.
- El fondo da igual, porque se quita. Mejor si es liso y de otro color que la ropa.
- Ropa acorde con el sitio: para un despacho, camisa o americana.
- Un segundo callado al empezar y otro al terminar. Si se equivoca, que pare y repita la frase: luego se corta.
- Sin subtítulos, filtros, música ni carteles.
- Que mande el archivo original del móvil, no el que llega por WhatsApp, que pierde calidad.

## Paso a paso

Todo se hace en una carpeta del scratchpad. La herramienta no deja trabajar dentro del repositorio.

### 1. Preparar la grabación
- `bash contenido-reels/neox-cuenta/herramientas/juankar/nuevo_video.sh <grabación> <carpeta>`. Copia también el kit de NEOX y las tarjetas. La primera vez descarga unos 630 MB de modelos gratuitos.
- Guarda el guion en `guion.txt` y saca los tiempos: `python3 juankar.py palabras guion.txt`. Deja `palabras.json`, con el mismo formato que la transcripción de NEOX, y dice dónde están las pausas.
- Si sale "REVISA", lo que ha dicho no es lo que pone el guion. Manda lo que ha dicho: se cambia el texto de la tarjeta.
- Con las pausas a la vista, repite el primer paso con los tramos que se quedan: `nuevo_video.sh <grabación> <carpeta> "0.4-5.2,5.6-12.1"`. Deja unas 2 décimas entre frases. Haz coincidir cada corte con un cambio de plano, para que no se note el salto. Después, vuelve a sacar los tiempos.

### 2. Recortarlo
- `python3 juankar.py recorte`, en segundo plano: unos 5 minutos para 30 segundos.

### 3. El sitio
- Una sola foto muy ancha da para todo el vídeo: `gemini-3-pro-image`, 21:9 y 2K, 609 créditos. En el prompt: cámara a la altura de los ojos, sin personas, sin texto, sin logotipos y sin edificios conocidos. Guárdala como `fondo.png` y ejecuta `python3 juankar.py hondura`.
- Si el fondo tiene que moverse (hojas, agua, gente a lo lejos), un clip de Veo por plano. Cuesta mucho más: el parque gastó 25.452 en siete clips.

### 4. Los planos
- Copia `ejemplo_plan.json` como `plan.json` y rellénalo:
  - `cara`: [x, y, ancho] de su cara en la grabación, en píxeles. El punto es el centro, entre los ojos y la punta de la nariz. Míralo en un fotograma.
  - `a` y `b`: fotograma en el que empieza y en el que acaba (los segundos por los `fps` de `video.json`). El `b` no se incluye: es el `a` del plano siguiente.
  - `s0` y `s1`: tamaño al empezar y al acabar. 1 es como se grabó; lo normal es de 1,1 a 1,6.
  - `x0`, `x1`: cuánto se separa del centro. `y0`, `y1`: a qué altura cae la cara, entre 640 y 720.
  - Fondo con la foto: `cx` es el rincón (0 izquierda, 2000 derecha), `z` y `z1` el acercamiento, `mx` el desplazamiento y `hy` la altura del horizonte en la foto (0 arriba, 1 abajo). Con ventanas o columnas, `recto: true`, para que no se ondulen.
  - Fondo en movimiento: `clip` y `desde`. Plano de apoyo: `apoyo` y `desde`.
  - Luz: `gana` sube o baja rojo, verde y azul; `sol` (-1 izquierda, 1 derecha) da luz cálida del lado de la ventana; `bajo` oscurece la parte de abajo.
- `python3 juankar.py fotos 01 1.2 2.4` y míralas. Los segundos son los del vídeo entero, no los del plano. Si avisa de que falta cuerpo o se ve un corte, acércalo o céntralo.
- `python3 juankar.py planos`, después `une` y después `verifica`. Tiene que decir "LABIOS BIEN". Si no, no sigas.

### 5. Montaje, igual que NEOX
- `une` deja `avatar.mp4`, y ya está `voz.wav`: desde aquí es el paso 4 de `neox-produccion`.
- Tarjetas: `animaciones/anim_data.js` con `fondo: "transparente"` y `fps` igual al de `video.json`. Después, `./montar.sh ../avatar.mp4`.
- Las tarjetas y los subtítulos, siempre por debajo de la barbilla.
- `python3 mezcla.py <duración> "<segundos de los golpes>" animaciones/animacion_encima.mp4 final.mp4`.
- `python3 juankar.py verifica final.mp4`, y una hoja con un fotograma de cada plano para mirarlos todos.

### 6. Entregar y guardar
- Mándaselo por el chat y dile que lo guarde en el móvil.
- En `contenido-reels/neox-cuenta/fuente/juankar_<nombre>/`: PLAN.md, guion.txt, plan.json, anim_data.js y la foto del sitio. Nada más. Mira `git status` antes del commit: ni la grabación, ni `voz.wav`, ni ningún vídeo con su cara.
- Publicar, solo con su ok. Metricool necesita que el archivo esté en una dirección pública, así que eso también se le pregunta.

## Costes reales

- Despacho, con una sola foto: 609 créditos.
- Parque, con siete clips de Veo: 31.553.
- Plano de apoyo nuevo de 4 segundos: unos 2.000 (imagen y clip a 720p). Con planos de NEOX que ya existen, cero.

## Si la grabación llega con subtítulos pegados o fundida a negro

Pídele primero la original. Si no la tiene, en `fuente/juankar_parque/alinea.py` y `fuente/juankar_oficina/compone.py` está cómo se reconstruyó la ropa y se taparon los carteles. Es bastante más trabajo y se nota en la parte de abajo.

## Cómo está esto

- Hechos con la grabación del 26 de diciembre: el parque (`fuente/juankar_parque`) y el despacho (`fuente/juankar_oficina`). Son anteriores a esta receta: duran 42 segundos y no cierran con pregunta, porque en la grabación no la dice.
- La herramienta está probada con 10 segundos de esa grabación, de principio a fin y con los labios a tiempo. Falta estrenarla con una grabación limpia.
