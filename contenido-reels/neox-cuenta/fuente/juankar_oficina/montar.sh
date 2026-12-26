#!/bin/bash
cd trabajo/oficina
ffmpeg -y -loglevel error -i base.mp4 -framerate 25 -i anim/frames/a%04d.png -i aud/mezcla.wav -filter_complex "[0:v]setpts=PTS-STARTPTS[b];[b][1:v]overlay=0:0:eof_action=pass,format=yuv420p[v]" -map "[v]" -map 2:a -c:v libx264 -preset medium -crf 20.5 -maxrate 6500k -bufsize 13M -profile:v high -c:a aac -b:a 192k -ar 48000 -t 42.6 -movflags +faststart final.mp4 && echo MONTADO
