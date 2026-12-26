#!/bin/bash
# Pasa avatar.mp4 a fotogramas 720x1280 (frames2/) y mete encima los planos de apoyo.
# Edita las líneas "put": clip inicio fin segundo_de_arranque_dentro_del_clip
set -e
rm -rf frames2 && mkdir frames2
ffmpeg -loglevel error -i avatar.mp4 -vf fps=30,scale=720:1280 -q:v 3 frames2/%05d.jpg
put(){
  n=$(python3 -c "print(round(($3-$2)*30))"); s=$(python3 -c "print(round($2*30)+1)")
  rm -rf tmpb && mkdir tmpb
  ffmpeg -loglevel error -ss $4 -i $1 -vf "fps=30,scale=720:1280:force_original_aspect_ratio=increase,crop=720:1280" -frames:v $n -q:v 3 tmpb/%05d.jpg
  i=0; for f in $(ls tmpb); do printf -v dst "frames2/%05d.jpg" $((s+i)); cp tmpb/$f $dst; i=$((i+1)); done
}
put v1.mp4 3.8 4.65 0.4
put v2.mp4 4.65 5.9 0.6
put v3.mp4 5.9 7.35 1.0
