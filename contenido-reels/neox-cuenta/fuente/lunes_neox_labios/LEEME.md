# NEOX hablando solo con código (0 créditos)

Una foto de NEOX convertida en títere: mueve boca, ojos, cejas y cabeza, y se pega sobre fondos y dibujos animados. No usa ElevenLabs, Veo ni ninguna otra IA de imagen o vídeo. La voz no se genera aquí: se reutilizan grabaciones de NEOX que ya existían.

- `foto.png`: foto original (337x502). `cara_x4.png`: la misma, ampliada y limpiada con `mejora.py` y `coherente.py`.
- `puntos.py`, `rig.py`, `dientes.py`: puntos de la cara, malla y formas de la boca (M, A, E, I, O, U, F, S, L, K).
- `neox.js`: pinta a NEOX con la boca, la mirada y el gesto que se le pida. `prueba.js` saca hojas de prueba.
- `fonemas.py`: cada sonido de cada palabra con su tiempo, leído en el espectrograma de la voz.
- `guion.py`: coloca las frases en el vídeo y calcula boca, cabeza, cejas y parpadeos (`datos.js`).
- `escena.js`: las 12 escenas. El texto sale palabra a palabra con los tiempos de la voz.
- `audio.py`: voz, música y efectos. `hacer.sh`: lo hace todo.

Para otro vídeo: cambiar la grabación y los tiempos en `fonemas.py`, los inicios en `guion.py` y las escenas en `escena.js`. La cabeza solo gira un poco (es una sola foto) y siempre sonríe; con una foto suya en serio se podría alternar.
