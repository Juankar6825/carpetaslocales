#!/bin/bash
# Genera el vídeo entero sin créditos: ./hacer.sh carpeta_temporal salida.mp4
set -euo pipefail; cd "$(dirname "$0")"; mkdir -p "$1"; rm -rf "$1/f"
node render.js "$1/f"; python3 audio.py "$1/a.wav"
ffmpeg -y -loglevel error -framerate 30 -i "$1/f/f%04d.jpg" -i "$1/a.wav" -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 -vf hqdn3d=9:7:12:10 -c:v libx264 -preset fast -crf 22 -maxrate 12M -bufsize 24M -pix_fmt yuv420p -c:a aac -b:a 256k -movflags +faststart -t 30 "$2"
