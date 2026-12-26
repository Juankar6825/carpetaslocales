# Guía de estilo de los vídeos de NEOX

Resumen de cómo se han hecho los vídeos de NEOX hasta diciembre de 2026, sacado de las skills del proyecto (.claude/skills/neox-produccion, viral-neox y neox-instagram). Sirve para cualquier agente o persona que vaya a hacer o editar vídeos de NEOX.

Antes de generar nada que gaste créditos, se enseña el guion a Juankar y se espera su "ok".

Los vídeos en los que sale Juankar en persona se hacen con esta misma guía. Solo cambia que la cara, los gestos, los labios y la voz son los de su grabación, que no salen personajes a su lado y que su cara no se guarda en este repositorio, porque es público. El detalle está en .claude/skills/juankar-produccion.

## Formato

- Vertical 9:16, 1080x1920. Sobre todo para TikTok.
- Duración: 30 s por capítulo de serie (unas 80-85 palabras). 15 s para piezas sueltas.
- Audio final a -14 LUFS, con música de fondo suave y golpes de sonido (boom) en los momentos clave.
- Siempre marcado como contenido hecho con IA.

## Imagen

- NEOX (avatar hecho con IA) habla a cámara, de frente, del pecho hacia arriba, con espacio libre encima de la cabeza para el titular. Gestos naturales. Cuenta con los dedos cuando dice los pasos uno, dos y tres.
- La parte de "lo que me pasaba" (más o menos del segundo 3 al 9) se cubre con 2 o 3 planos cortos de 4 s en movimiento: escenas cotidianas fotorrealistas, con aspecto de cine, grano de película y sin texto en la imagen.
- Lo que mejor funciona es NEOX en escenas del día a día: café frío, fregar, una reunión, el coche, el hotel. Las escenas sin NEOX funcionan peor.
- Personajes fijos:
  - La hija: 15 años, pelo castaño largo y liso, cazadora vaquera.
  - Valentina, la mujer de NEOX: unos 45 años, pelo muy corto estilo noventa, castaño muy oscuro, elegante y algo misteriosa.

## Texto en pantalla

- Tipografías:
  - Anton para los titulares grandes.
  - Oswald para las etiquetas y los subtítulos.
  - Cinzel para los toques de estilo.
- Colores:
  - Fondo oscuro y texto blanco.
  - Dorado para destacar (#f5d48a, #f5b942, #ffdf8a).
  - Naranja para los acentos (#ff8a1f).
  - Sombras negras para que el texto se lea bien.
- Arriba, una etiqueta: "EPISODIO X · TEMA".
- Titulares grandes en dos líneas. La segunda va en dorado.
- Subtítulos quemados, frase a frase y sincronizados con la voz. Las palabrotas se escriben con asterisco (M*ERDA, P*TA), aunque en la voz se digan enteras.
- Los 3 pasos salen numerados y en grande ("1 · PALABRA"), con palabras cortas, para que la gente los guarde.
- Golpes de zoom en las frases fuertes y un zoom lento de fondo.
- Cierre:
  - Una pregunta cerrada con la palabra clave en grande (Escribe HOY, Escribe PAZ, Comenta LIBRO...).
  - En las series, también "MAÑANA · EPISODIO X".

## Guion (estructura de 30 s que ha funcionado)

1. Gancho (0-3 s): una frase que dé la vuelta a lo que se espera. El giro es que el culpable soy yo. Ejemplos:
   - "Mi vida era una mierda. Y lo peor: la permitía yo."
   - "Le resolvía la vida a mi hija. Y así le robaba la suya."
2. Lo que me pasaba (3-9 s): tres imágenes concretas y cotidianas.
3. Identidad (9-12 s): "¿Qué haría un hombre que...?"
4. Técnica en 3 pasos (12-24 s), con una frase exacta que se pueda repetir.
5. Cómo me siento (24-27 s): paz o seguridad, sin prometer resultados.
6. Cierre (27-30 s): reto y palabra clave.

## Voz y tono

- Voz de NEOX en ElevenLabs: yuK1mrCIXjJniP9Yzh7I, modelo eleven_v4.
- Voz de Valentina: Sofía Lavanda, Kg0OQpD0yK15N6xy83Yo.
- Español de España, cercano, directo y de tú a tú. Que no suene a IA.

## Reglas de marca

- Se dice "la Divinidad" (nunca Dios) y "los Ángeles" (nunca Espíritu Santo). Nada de oraciones ni de política.
- No se prometen resultados de dinero, salud ni pareja.
- No se copia a otros creadores: se toma el patrón, nunca la frase.
- Las historias son reales, de la vida de Juankar. No se inventan.
- Texto de la publicación, en este orden:
  1. Gancho.
  2. "Guárdalo".
  3. Pregunta con palabra clave.
  4. 👇
  5. Una línea en blanco.
  6. Hashtags fijos, en este orden: #manifestacion #desarrollopersonal #espiritualidad #leydeatraccion #crecimientopersonal
- Página del regalo (capítulo 1 del libro): https://neox.universiadigital.com/

## Datos útiles

- El vídeo más visto es el capítulo 7 de "Cómo transformar tu vida", "Mi decreto": 49.555 personas alcanzadas y 9.211 me gusta.
- Le sigue el capítulo 3, "La pareja", con 15.882 personas alcanzadas.
- Todos los vídeos están en la Videoteca NEOX: https://claude.ai/artifact/ETtxukjmzmJ5xWiTd2jUuP
- El kit de montaje reutilizable está en contenido-reels/neox-cuenta/herramientas/:
  - Plantilla avatar_seguido.html.
  - renderavs.js, comp.sh y mezcla.py.
  - La música de fondo y el boom.
