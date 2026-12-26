# Juankar en un despacho acristalado (26 dic 2026)

Encargo, después de ver la versión del parque: quitar el efecto de los pasos y cambiar el fondo por un despacho acristalado, en unas oficinas de un edificio moderno "como los de Dubai".
Estado: HECHO y enviado a Juankar por el chat el 26 dic (42,6 s). No publicado ni programado: falta su ok y que diga en qué canal va.

Ni el vídeo ni la grabación original se guardan aquí: el repositorio es público y sale su cara y su voz.

## Qué cambia respecto al parque

- Fuera el vaivén de andar, las pisadas y los pájaros. La cámara solo se acerca despacio.
- Juankar sale en pantalla los 42,6 segundos: ya no hay planos de apoyo con otra persona. Son 13 planos, con los cortes en sus pausas (plan.json).
- Las tarjetas que iban arriba bajan a la altura del pecho, para no taparle la cara. Los textos y los tiempos son los mismos.
- La ciudad es inventada, sin edificios que se reconozcan ni rótulos.

## Coste real (ElevenLabs): 609 créditos

Una sola imagen muy ancha, `despacho.jpg` (gemini-3-pro-image, 21:9, 2K, nodo vnpFDqaM7nChOtXYqZs7 del flujo ku0GsXl9tfwwRayFHPVY). De ella salen todos los rincones del despacho. El movimiento de cámara se hace con código, sin pagar vídeos.

## Cómo se hace, por orden

Parte de lo que ya hay en `../juankar_parque`: el recorte de Juankar (`recorte.py`) y la chaqueta limpia (`alinea.py`).

1. `hondura.py`: calcula qué está cerca y qué está lejos en la foto (modelo Depth-Anything V2 small en ONNX, gratis, en local, en trabajo/prof/da2s.onnx).
2. `fondo.py 0 1 2...`: saca de la foto un fondo en movimiento por plano. `cx` es el rincón, `z` y `z1` el acercamiento y `mx` el desplazamiento. Con `recto` las columnas negras se mantienen rectas al moverse; sin eso se ondulan.
3. `compone.py plan.json <plano> salida.mp4`: pone a Juankar delante. `sol` da un toque de luz cálida en el lado del ventanal (-1 izquierda, 1 derecha) y `fs` su fuerza.
4. `tarjetas/anim_data.js`: con la plantilla y el render de `../juankar_parque/tarjetas`. Para sacar todos los fotogramas: `alpha 0-1065` (el último número no se incluye).
5. `mezcla_oficina.sh`: su voz, la música de NEOX bajita y dos golpes suaves. -14 LUFS.
6. `montar.sh` y `verifica.py`: los labios tienen que dar desfase 0 en los 13 planos.

## Para la próxima

- Este método sirve para cualquier sitio: una foto ancha del lugar y la grabación de Juankar. Unos 600 créditos en vez de los 31.000 del parque.
- No hay pregunta final con palabra clave porque no la dice en la grabación.
- Desde el 26 de diciembre, los vídeos de Juankar se hacen con la receta de la skill `juankar-produccion`. La versión general de estos scripts está en `herramientas/juankar/`.
