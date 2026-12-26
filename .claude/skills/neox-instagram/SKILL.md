---
name: neox-instagram
description: Llevar a NEOX a Instagram (reels, carruseles, stories, textos y comentarios) con todo lo aprendido en TikTok. Usar cuando Juankar hable de Instagram, IG, reels, carruseles o stories de NEOX o de El Gran Manifestador, o cuando quiera adaptar a Instagram un vídeo de TikTok.
---

# NEOX en Instagram

Antes de nada, carga también las skills `viral-neox` (marca, tono, serie y ganchos) y `neox-produccion` (cómo se fabrica un vídeo). Esta skill solo añade lo que cambia en Instagram. Si en el vídeo sale Juankar en persona, carga también `juankar-produccion`.

## Situación al 1 de diciembre de 2026 (compruébala, puede haber cambiado)

- En Metricool solo está conectada la cuenta de TikTok (@neoxmanifestador). Instagram no está conectado. Compruébalo con `getBrandSettings`: si `networksData` no trae Instagram, no se puede programar desde aquí.
  - Para conectarlo, Juankar tiene que entrar en Metricool y añadir Instagram a la marca "neoxmanifestador". Para publicar solo, Metricool pide normalmente una cuenta profesional (empresa o creador). Si Metricool le pide algo distinto, que siga lo que diga Metricool.
  - Mientras no esté conectado: se prepara el vídeo y el texto, y Juankar lo sube a mano.
- Instagram bloquea la lectura de reels desde este entorno y pide iniciar sesión. Para estudiar un reel de otro creador, pide a Juankar la transcripción, el texto en pantalla, las cifras y capturas.
- Windsor tiene el conector `instagram` para leer métricas y comentarios cuando la cuenta esté conectada allí.

## Primeras preguntas en el chat nuevo (solo si no están ya contestadas aquí)

1. ¿Nombre exacto de la cuenta de Instagram de NEOX? ¿Es profesional?
2. ¿Subimos los mismos vídeos de TikTok adaptados, contenido distinto o una mezcla?
3. ¿Ya está conectada en Metricool y en Windsor?

## Qué se reutiliza tal cual

- Los vídeos de TikTok ya son 9:16 (1080x1920), sin marca de agua porque son los originales, con subtítulos quemados y una duración de 30 s. Valen como reels.
- Lo que tienes que revisar antes de subir uno:
  - La parte de abajo del reel la tapan los botones y el texto de Instagram. Los subtítulos están a unos dos tercios de la altura y no deberían taparse, pero compruébalo en una captura.
  - En la cuadrícula del perfil el reel se recorta a 3:4 por arriba y por abajo. Lo importante tiene que estar en el centro. Si hace falta, elige una portada con `videoCoverMilliseconds` en un momento con el titular grande.
  - El cierre "MAÑANA · EPISODIO X" solo vale si en Instagram también se publica un capítulo al día. Si no, haz una versión sin esa línea (cambia `endnote` en `data_seg.js` y vuelve a montar, sin generar nada nuevo).
- Las series de TikTok están en la Videoteca NEOX (https://claude.ai/artifact/ETtxukjmzmJ5xWiTd2jUuP) y en `contenido-reels/neox-cuenta/tiktok/`.

## Qué cambia en Instagram

- El texto de la publicación pesa más que en TikTok. Solo se ve la primera línea antes de "más", así que esa línea tiene que ser el gancho completo. Usa la skill `anthropic-skills:ig-caption` y luego `anthropic-skills:ig-human` para quitar cualquier rastro de IA.
- Comentarios con palabra clave: en Instagram, quien comenta LIBRO espera recibir el enlace por mensaje privado. Texto propuesto: "Comenta LIBRO y te mando el capítulo 1 por privado". Juankar contesta a mano. Prepara con `anthropic-skills:ig-dm` el mensaje privado con el enlace https://neox.universiadigital.com/.
- Carruseles: los 3 pasos de cada capítulo de "Cómo transformar tu vida" funcionan muy bien como carrusel para guardar. Portada con el gancho, una diapositiva por paso con la frase exacta y cierre con la palabra clave. Usa `anthropic-skills:ig-carousel` (1080x1350).
- Stories: sirven para llevar gente a la página del regalo (enlace) y para encuestas tipo "¿Qué toleras tú? A / B". Usa `anthropic-skills:ig-story`.
- Plan semanal: `anthropic-skills:ig-plan`. Revisión de lo publicado: `anthropic-skills:ig-audit`. Comentarios: `anthropic-skills:ig-reply`.
- Programar con Metricool (cuando esté conectado): `providers: [{"network":"instagram"}]` e `instagramData: {"type":"REEL","isAiGenerated":true,"showReelOnFeed":true}`. Para carrusel, `type: "POST"` con varias imágenes en `media`. Hashtags: los 5 fijos de la marca, al final del texto.

## Reglas de marca (las mismas que en TikTok)

- "La Divinidad", nunca Dios. "Los Ángeles", nunca Espíritu Santo. Nada de oraciones ni de política.
- No se prometen resultados de dinero, salud ni pareja.
- Siempre se marca como contenido hecho con IA.
- Tono de Juankar: cercano, sencillo, de tú a tú, sin negritas y sin que suene a IA.
- Primero el guion y después el "ok". Siempre autocrítica al final.
