#!/bin/bash
set -e
rm -rf frames2 && mkdir frames2
ffmpeg -loglevel error -i avatar.mp4 -vf fps=30,scale=720:1280 -q:v 3 frames2/%05d.jpg
put(){
  n=$(python3 -c "print(round(($3-$2)*30))"); s=$(python3 -c "print(round($2*30)+1)")
  rm -rf tmpb && mkdir tmpb
  ffmpeg -loglevel error -ss $4 -i $1 -vf "fps=30,scale=720:1280:force_original_aspect_ratio=increase,crop=720:1280" -frames:v $n -q:v 3 tmpb/%05d.jpg
  i=0; for f in $(ls tmpb); do printf -v dst "frames2/%05d.jpg" $((s+i)); cp tmpb/$f $dst; i=$((i+1)); done
}
put v1.mp4 4.15 5.4 0.4
put v2.mp4 5.4 6.45 1.2
put v3.mp4 6.45 8.1 1.0
