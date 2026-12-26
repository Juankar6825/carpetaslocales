---
name: neox-produccion
description: Cómo se fabrica un vídeo de NEOX de principio a fin (voz, imágenes, avatar que habla, planos en movimiento, subtítulos, música, comprobaciones y programación). Usar siempre que Juankar pida generar, montar, rehacer o programar un vídeo de NEOX, para TikTok, Instagram, Facebook o YouTube. Los vídeos en los que sale Juankar siguen estos mismos pasos, con lo que cambia en juankar-produccion.
---

# Producción de vídeos de NEOX

Todo lo aprendido en las sesiones de noviembre y diciembre de 2026. Sigue estos pasos en orden. No improvises otro método salvo que este falle.

Los vídeos en los que sale Juankar en persona siguen esta misma receta (regla suya del 26 de diciembre). Carga además `juankar-produccion`, que cuenta lo único que cambia.

## Antes de generar nada

1. Enseña siempre el guion a Juankar y espera su "ok". Generar gasta créditos.
2. Si te falta un dato importante (edad de alguien, si una escena es real, palabra clave), pregunta primero. No inventes.
3. Comprueba los créditos de ElevenLabs si vas justo (account_get_usage). Se renuevan a mediados de cada mes.

## Datos fijos

- Flujo de ElevenLabs donde está todo: `ku0GsXl9tfwwRayFHPVY`. Usa siempre ese flow_id.
- Imagen de referencia de la cara de NEOX en ese flujo: nodo `AACOJxyUmGdOuKpvYLLd`. Copia local: `contenido-reels/neox-cuenta/avatar/neox_vertical.png`. Variantes con gorra en `contenido-reels/neox-cuenta/neox-gorra/`.
- Voz de NEOX: `yuK1mrCIXjJniP9Yzh7I` ("ARMONIA DIGITAL IA - NEOX"), modelo `eleven_v4`. Voz femenina de la entrevistadora Valeria (pódcast): `SzSUM9aqTucCylaROOmf`.
- Personajes que ya han salido (mantener el mismo aspecto):
  - Hija de NEOX: 15 años, pelo castaño largo y liso, cazadora vaquera.
  - Pareja de NEOX: VALENTINA (oficial desde el 2 dic 2026). Mujer de unos 45, pelo muy corto y pegado estilo noventa, castaño muy oscuro, ojos oscuros con ahumado suave, pómulos y mandíbula marcados, media sonrisa pícara, delgada y atlética, elegante y algo misteriosa. Imagen de referencia: nodo `spJpJTA3gV6bF0tKUicE` del flujo (pásalo en connect_from junto con el de NEOX) y copia local `contenido-reels/neox-cuenta/valentina/valentina_oficial.png`. Voz: "Sofía Lavanda" `Kg0OQpD0yK15N6xy83Yo` (muy suave y lenta: probar una frase antes de usarla en diálogo). No describirla como parecida a ninguna persona real. En los capítulos 3, 5 y 7 de la primera serie salió otra mujer genérica (pelo castaño por los hombros).
- Metricool: blogId `2084290`, zona horaria Europe/Madrid. Hora habitual de publicación: 19:30.
- Página del regalo (capítulo 1 del libro): https://neox.universiadigital.com/
- Música de fondo y golpe de sonido: `contenido-reels/neox-cuenta/herramientas/musica_fondo.wav` y `boom.wav`.

## Coste de un capítulo de 30 s con avatar (lo que se cobró en "Vivía al revés", 13 y 14 de diciembre de 2026)

- Voz: 262.
- Imagen (gemini-3-pro-image, 9:16): 914 cada una.
- Plano en movimiento (veo-3.1-fast-generate-001, 4 s, 720p, sin audio): 1.212 cada uno.
- Avatar (creatify-aurora): 13.574 por 31 segundos, unos 435 por segundo.
- Transcripción (eleven_scribe_v1): 172.
- Total con 3 imágenes y 2 planos: 19.174. Con 4 imágenes y 3 planos saldría por unos 21.300.
- Los precios cambian: mira el coste estimado antes de generar.
- Kling ya no está disponible en la región; usar Veo 3.1 Fast.

## Paso a paso

### 1. Voz e imágenes (en paralelo)
- Nodo `tts` con `eleven_v4` y la voz de NEOX. Texto de unas 80-85 palabras para 30 s.
- Nodos `image-generation` con `gemini-3-pro-image`, `connect_from: ["AACOJxyUmGdOuKpvYLLd"]` y `aspect_ratio: "9:16"`. Empieza el prompt con "Photorealistic vertical photo. The same man from the reference image (identical face, hair and features)...".
  - Imagen de NEOX hablando: de frente, del pecho hacia arriba, boca cerrada, espacio libre encima de la cabeza para el texto, "No text, no logos".
  - Escenas: "Photorealistic vertical cinematic still..." con la situación concreta, "film grain", "No text" o "No readable text".
- Lanza todo con `creative_run_flow_nodes` y `generations_count: 1`.
- Sesiones que se cortan: si una llamada sale con "did not run", vuelve a crear solo ese nodo. Nunca relances una generación ya lanzada (cobra dos veces).

### 2. Preparar la voz
- Descarga el mp3 con curl (el host elevenlabsusercontent.com está permitido).
- Crea la carpeta de trabajo: `bash contenido-reels/neox-cuenta/herramientas/nuevo_episodio.sh <carpeta>` (en el scratchpad).
- `python3 voz_compacta.py voz_raw.mp3 0.15 1.12`. Objetivo: entre 28 y 32 s. Si sale larga, baja el hueco a 0.13 y sube el tempo a 1.15. No pases de 1.15 o suena acelerado.
- Sube `voz_pad.mp3` al repositorio (`contenido-reels/neox-cuenta/avatar/voz_<nombre>.mp3`), haz commit y push. Después engánchala al flujo con `creative_attach_reference_file` usando `https://raw.githubusercontent.com/juankar6825/carpetaslocales/<commit>/<ruta>`.

### 3. Avatar, planos y subtítulos (en paralelo)
- Avatar: nodo `avatar`, modelo `creatify-aurora`, `connect_from: [<nodo imagen NEOX hablando>, <nodo voz subida>]`. Prompt del tipo: "Confident man ... talking directly to the camera ..., natural head movement and hand gestures, counting on his fingers when listing steps one, two, three."
- Planos: nodo `video-generation`, modelo `veo-3.1-fast-generate-001`, `connect_from: [<nodo imagen escena>]`, `model_parameters: {"duration_secs":4,"aspect_ratio":"9:16","generate_audio":false,"resolution":"720p","negative_prompt":"morphing face, distorted hands, flickering, changing identity, text"}`. El prompt describe un movimiento sencillo de 4 s.
- Subtítulos: `creative_transcribe_audio` sobre la voz subida. Da los tiempos de cada palabra.
- El avatar tarda unos 3-5 minutos. Espera con `sleep` en segundo plano, nunca en primer plano.

### 4. Montaje
- Rellena `data_seg.js` (hay un ejemplo completo en `herramientas/ejemplo_data_seg.js`):
  - `caps`: frases de subtítulo con [inicio, fin, texto], sacadas de los tiempos de la transcripción. Las palabrotas se escriben con asterisco (P*TA, M*ERDA).
  - `keys`: los titulares grandes de arriba [inicio, "LÍNEA 1|LÍNEA 2 DORADA"]. El primero arranca en -0.4.
  - `promo`: la frase firma de la serie, que se ve en el momento en que la dice.
  - `steps`: los pasos numerados [inicio, fin, "1|PALABRA"]. La palabra tiene que ser corta: si no cabe, se ve pequeña.
  - `label` (arriba: "EPISODIO X · TEMA"), `endnote` ("MAÑANA · EPISODIO X"), `endq` (cierre "pregunta|PALABRA CLAVE"), `punch` (golpes de zoom), `end` (duración de la voz) y `tot` (end + 2,6 s).
- En `avatar_seguido.html` ajusta `const FACE=[x,y]`: dónde cae la cara en una imagen de 1080x1920 (x hacia 540; y según la foto, entre 600 y 900).
- En `comp.sh` pon los tramos donde entran los planos en lugar del avatar: `put v1.mp4 inicio fin arranque`. Normalmente cubren la parte de "lo que me pasaba", segundos 3-9.
- `python3 sync_check.py avatar.mp4 voz.wav` tiene que dar unos 0,9999 con desfase 0.0. Si no, el avatar no va con la voz: no sigas.
- `./comp.sh`, luego `node renderavs.js "$PWD" stills 1 4 15 30`. Mira las imágenes de prueba (texto bien colocado, cara visible, planos bien elegidos) y después `node renderavs.js "$PWD" video`.
- Si Juankar quiere tarjetas animadas (rótulo, pasos con checks, llamada final), usa la skill `neox-animaciones` con `fondo: "transparente"` y `./montar.sh` sobre el vídeo antes de la mezcla.
- `python3 mezcla.py <tot> "<segundos de los golpes>"` deja `final.mp4` con música, golpes y -14 LUFS.

### Si NEOX tiene que moverse o hablar con otros
Es el formato de "Lo que no negocio" (20 de diciembre) y "Que ganen todos" (21 de diciembre). Cambia el paso 3:
- En vez de un avatar, un plano de Veo por cada frase, con su duración exacta.
- Los labios se sincronizan (`sync-lipsync-v3`) solo en los planos en los que NEOX habla. En los demás va su voz en off. Es la parte más cara.
- El montaje se hace solo con las tarjetas de `neox-animaciones`, sin `data_seg.js`. El modelo a copiar es `fuente/obra_todos/planos/anim_data.js`.
- Costó 31.700 créditos con Veo 3.1 Fast y 52.500 mezclándolo con Veo 3.1 en calidad alta. El detalle está en `fuente/navidad_prueba/PLAN.md` y `fuente/obra_todos/PLAN.md`.

### 5. Guardar, enseñar y programar
- Copia `final.mp4` a `contenido-reels/neox-cuenta/tiktok/` (o la carpeta de la red que toque) y las fuentes a `contenido-reels/neox-cuenta/fuente/<nombre>/`. Commit y push a la rama de trabajo.
- Envía el vídeo a Juankar con SendUserFile.
- Programa con Metricool `createScheduledPost`: `media` = URL raw de GitHub con el commit; TikTok con `isAigc: true` y `title`; Instagram Reel con `instagramData: {"type":"REEL","isAiGenerated":true}`. Texto: frase gancho + "Guárdalo" + pregunta cerrada con palabra clave + 👇 + línea en blanco + hashtags fijos.
- Añade el vídeo a la Videoteca NEOX (artefacto https://claude.ai/artifact/ETtxukjmzmJ5xWiTd2jUuP): copia ligera a 360 px en `v/`, póster en `p/` y una entrada nueva en `const V` del HTML. Lee primero el artefacto con `action: "read"` para tener su HTML.

## Errores ya vividos (no repetirlos)

- Nombres de audio repetidos al montar el pódcast: la respuesta 3 llevaba el audio de la 2. Pon nombres distintos a cada pieza y comprueba que los subtítulos coinciden con lo que se oye.
- Marcar como "publicado" un vídeo que todavía no ha salido. Compruébalo en Metricool (`getScheduledPosts`, estado PUBLISHED) antes de cambiar su estado.
- `sleep` en primer plano está bloqueado: usa `run_in_background`.
