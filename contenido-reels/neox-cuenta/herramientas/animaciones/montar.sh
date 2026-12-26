#!/usr/bin/env bash
# Monta el vídeo final de las animaciones.
#   ./montar.sh                      -> animacion.mp4 con su propio fondo (fondo: imagen en anim_data.js), sin sonido
#   ./montar.sh video_base.mp4       -> animacion_encima.mp4: las piezas encima de un vídeo (fondo: "transparente"),
#                                       con el audio del vídeo base
set -euo pipefail
cd "$(dirname "$0")"
rm -rf frames
read -r FPS N <<<"$(node -e "global.window={};require('./anim_data.js');const A=window.ANIM,f=A.fps||30;console.log(f,Math.round(A.dur*f))")"   # 30 por segundo si anim_data.js no dice otra cosa
dibuja(){ # reparte los fotogramas entre los procesadores
  local K=$(nproc) P=() i p; [ $K -gt 4 ] && K=4
  for ((i=0;i<K;i++)); do node render.js "$PWD" $1 $((N*i/K))-$((N*(i+1)/K)) >/dev/null & P+=($!); done
  for p in "${P[@]}"; do wait $p; done
  [ "$(ls frames | wc -l)" = "$N" ] || { echo "Faltan fotogramas"; exit 1; }
}
if [ $# -ge 1 ]; then
  dibuja alpha
  ffmpeg -y -loglevel error -i "$1" -framerate $FPS -i frames/a%04d.png \
    -filter_complex "[0:v]scale=1080:1920,setsar=1,fps=$FPS[b];[b][1:v]overlay=0:0:eof_action=pass[v]" \
    -map "[v]" -map 0:a? -c:v libx264 -pix_fmt yuv420p -crf 19 -c:a copy animacion_encima.mp4
  echo "Listo: animacion_encima.mp4"
else
  dibuja video
  ffmpeg -y -loglevel error -framerate $FPS -i frames/f%04d.jpg -c:v libx264 -pix_fmt yuv420p -crf 20 animacion.mp4
  echo "Listo: animacion.mp4"
fi
