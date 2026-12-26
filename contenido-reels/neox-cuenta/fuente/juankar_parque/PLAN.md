# Juankar pasea por un parque (26 dic 2026)

Encargo: convertir el vídeo de presentación de Juankar (42,6 s, él hablando a cámara en modo selfi) al estilo de NEOX, paseando por un parque, conservando su imagen y su voz.
Estado: HECHO y enviado a Juankar por el chat el 26 dic (42,6 s). No publicado ni programado: falta su ok. El vídeo terminado tampoco se guarda aquí, por lo mismo.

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

## Coste real (ElevenLabs): 31.553 créditos

- 7 imágenes de partida (gemini-3-pro-image): 6.093. 4 fondos de 6 a 8 s y 3 apoyos de 4 s (veo-3.1-fast, 1080p, sin sonido): 25.452. Sonido del parque (eleven_text_to_sound_v3): 8.
- Todo está en el flujo ku0GsXl9tfwwRayFHPVY. Los clips no se guardan aquí por peso; se vuelven a descargar gratis de sus nodos:
  f1 YBA0jOlKuzfAAK4No57t, f2 lQfWpxCww8CTSfY6JceX, f3 w7qTLpynHlEb3eo7oYOs, f4 iCLYJuDFmggE1PUHPZzg, a1 Vp3tAEXPfyJHLNLXrqJp, a2 f79wnmzeP42P7PwhAlOB, a3 jozIHdy5KWMXyVH32RAr.

## Cómo se hace, por orden

1. `recorte.py`: saca a Juankar de su grabación, solo la franja en la que se le ve (1080x960 desde y=280). Se lanza en cuatro partes a la vez y después se juntan en alfa.mkv y fig.mkv, en trabajo/mate/. Para un vídeo nuevo, mejor `herramientas/juankar/juankar.py recorte`, que recorta la imagen entera.
2. Fondos al revés: Veo siempre avanza hacia el fondo y aquí Juankar camina hacia la cámara, así que el parque tiene que alejarse. Se invierten los cuatro clips y se dejan a 25 fps, fotograma a fotograma: r_f1.mp4 a r_f4.mp4.
3. `alinea.py`: el original lleva un rótulo pegado al principio (0-3,3 s) y otro al final (desde 39,3 s). Mide cómo se mueve el cuerpo para poner ahí la chaqueta limpia de un fotograma cercano.
4. `compone.py plan.json <plano> salida.mp4` (con `--fotos 1.2 3.4` saca fotos de prueba): monta cada plano hablado. Deshace el fundido a negro de la chaqueta, iguala la luz con la del parque y añade el paso.
5. `apoyo.py 1|2|3`: los tres planos sin cara. En a1 se usan un fotograma fijo y los fotogramas 30 a 88, porque en medio Veo metió un fundido.
6. `tarjetas/`: el kit de animaciones a 25 fps con piezas nuevas: `contraste` (una frase que se tacha y la buena debajo), `nota`, `libro` (portada real en 3D), `firma`, y rótulo con foto redonda. Necesita al lado portada.jpg (libro/regalo_capitulo1/portada_capitulo1.jpg sin el filo de la derecha y al doble de tamaño) y neox_perfil.png (perfil/neox_perfil_tiktok_opcion1.png).
7. `mezcla_parque.sh`: su voz original, el parque, la música de NEOX bajita y dos golpes suaves. -14 LUFS.
8. `montar.sh` y después `verifica.py`: comprueba que los labios van a tiempo comparándolos con la grabación original (tiene que salir desfase 0 en los seis planos).

## Para la próxima

- Pedirle a Juankar la grabación original, sin subtítulos ni carteles y sin el fundido negro de abajo: se ahorra el paso 3 y casi todo el 4.
- No hay pregunta final con palabra clave porque no la dice en la grabación.
- Desde el 26 de diciembre, los vídeos de Juankar se hacen con la receta de la skill `juankar-produccion`.
