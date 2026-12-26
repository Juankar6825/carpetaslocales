#!/bin/bash
# avatar a 30fps 720x1280 y sustituye frames por los planos de apoyo
set -e
rm -rf frames2 && mkdir frames2
ffmpeg -loglevel error -i avatar.mp4 -vf fps=30,scale=720:1280 -q:v 3 frames2/%05d.jpg
put(){ # clip inicio fin offset_en_clip
  n=$(python3 -c "print(round(($3-$2)*30))"); s=$(python3 -c "print(round($2*30)+1)")
  rm -rf tmpb && mkdir tmpb
  ffmpeg -loglevel error -ss $4 -i $1 -vf "fps=30,scale=720:1280:force_original_aspect_ratio=increase,crop=720:1280" -frames:v $n -q:v 3 tmpb/%05d.jpg
  i=0; for f in $(ls tmpb); do printf -v dst "frames2/%05d.jpg" $((s+i)); cp tmpb/$f $dst; i=$((i+1)); done
}
put v1.mp4 3.55 5.2 0.2
put v2.mp4 5.2 7.3 1.4
put v3.mp4 7.3 8.85 1.0
