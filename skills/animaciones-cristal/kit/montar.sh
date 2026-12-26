#!/usr/bin/env bash
# Monta el vídeo final de las animaciones.
#   ./montar.sh                      -> animacion.mp4 con su propio fondo (fondo: imagen en anim_data.js), sin sonido
#   ./montar.sh video_base.mp4       -> animacion_encima.mp4: las piezas encima de un vídeo (fondo: "transparente"),
#                                       con el audio del vídeo base
set -euo pipefail
cd "$(dirname "$0")"
rm -rf frames
if [ $# -ge 1 ]; then
  node render.js "$PWD" alpha
  ffmpeg -y -loglevel error -i "$1" -framerate 30 -i frames/a%04d.png \
    -filter_complex "[0:v]scale=1080:1920,setsar=1,fps=30[b];[b][1:v]overlay=0:0:eof_action=pass[v]" \
    -map "[v]" -map 0:a? -c:v libx264 -pix_fmt yuv420p -crf 19 -c:a copy animacion_encima.mp4
  echo "Listo: animacion_encima.mp4"
else
  node render.js "$PWD" video
  ffmpeg -y -loglevel error -framerate 30 -i frames/f%04d.jpg -c:v libx264 -pix_fmt yuv420p -crf 20 animacion.mp4
  echo "Listo: animacion.mp4"
fi
