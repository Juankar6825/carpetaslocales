# Juankar pasea por un parque (26 dic 2026)

Encargo: convertir el vídeo de presentación de Juankar (42,6 s, él hablando a cámara en modo selfi) al estilo de NEOX, paseando por un parque, conservando su imagen y su voz.
Estado: plan hecho y recorte probado. NO generado, pendiente del ok de Juankar.

El vídeo original no se guarda aquí porque este repositorio es público y sale su cara y su voz reales.

## Método elegido

- Planos en los que habla: su grabación de verdad (cara, gestos, labios y voz sin tocar), recortada con recorte.py (Robust Video Matting, gratis, en local) y puesta sobre un parque en movimiento. Vaivén de paso, luz igualada y tarjetas de cristal palabra a palabra.
- Planos de apoyo: un hombre como él (chaqueta azul marino, pelo gris corto, gafas en la cabeza) de espaldas o de lejos, y unas manos escribiendo en una libreta. Sin enseñar la cara.
- El libro: portada real en tarjeta 3D del kit.
- La chaqueta solo es aprovechable hasta y=1130 del original; por debajo se funde a negro. El rótulo de 0,3 a 3 s y la tarjeta del final (desde 39,6 s) tapan el pecho: van debajo de los nuestros.

## Texto exacto y planos (los cortes caen en sus pausas)

| Seg. | Plano | Lo que dice |
| --- | --- | --- |
| 0-5,5 | habla, andando hacia cámara (fondo 1) | Soy Juankar. Soy neurointegrador y mentor. Acompaño a personas que están confusas. |
| 5,5-9,4 | apoyo 1: de espaldas, cruce de caminos | Que no ven claro qué quieren. Y que han dejado de confiar en sí mismas. |
| 9,4-14,1 | habla, más cerca (fondo 2) | Y te voy a decir qué hago yo cuando me pasa a mí: aplico lo que enseña NEOX. |
| 14,1-21 | habla, junto al estanque (fondo 3) | La primera técnica es muy simple, y cuesta: no manifiestas lo que quieres. Manifiestas lo que toleras. |
| 21-24,9 | apoyo 2: manos y libreta en un banco | Hazlo hoy. Escribe una sola cosa que llevas tiempo aguantando. |
| 24,9-29 | habla (fondo 4) | Y decide un hecho, uno solo, que demuestre que ya no la permites. |
| 29-32,8 | apoyo 3: echa a andar, sol entre los árboles | La claridad no llega pensando. Llega cuando haces eso. |
| 32,8-37,1 | habla (fondo 4) | En este canal te voy a ir dando consejos para aplicar sus técnicas, paso a paso. |
| 37,1-42,6 | habla, con el libro en 3D (fondo 1) | Y si quieres ir a la fuente, lee su libro: El Gran Manifestador. El primer capítulo es gratis. |

Pausas de la voz: 0,66-1,14 · 2,97-3,32 · 5,39-5,65 · 6,91-7,16 · 9,23-9,56 · 11,88-12,37 · 13,92-14,26 · 15,97-16,30 · 16,81-17,22 · 18,76-19,10 · 20,83-21,23 · 21,70-22,11 · 24,77-25,05 · 26,92-27,15 · 28,94-29,12 · 31,22-31,37 · 32,60-33,01 · 37,06-37,25 · 38,44-38,65 · 39,36-39,61 · 40,62-40,83.

## Coste calculado (ElevenLabs)

- 4 fondos de 8 s con veo-3.1-fast a 1080p: 19.392. 3 apoyos de 4 s: 7.272. 7 imágenes de partida (gemini-3-pro-image, hasta 914): 6.398. Total: unos 33.000. Quedaban 418.319.
- Alternativas miradas (por segundo de vídeo): kling-o3-edit 967, kling-4-edit 1.623, runway-aleph2 1.612, omnihuman-1.5 921, eleven_lipsync_v1 317 (sync-lipsync-v3 costó unos 806).
- Los cálculos dejaron en el flujo ku0GsXl9tfwwRayFHPVY unas cajas sin ejecutar; no cuestan nada.
