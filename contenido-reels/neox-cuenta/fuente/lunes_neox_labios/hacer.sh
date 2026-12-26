#!/bin/bash
# Vídeo entero sin créditos y sin más IA que Claude: ./hacer.sh carpeta_temporal salida.mp4   (unos 3 minutos)
# Si cambias la foto o los puntos de la cara (puntos.py): python3 dientes.py && python3 rig.py && rm -f rig.js
set -euo pipefail; cd "$(dirname "$0")"; mkdir -p "$1"; [ -f rig.js ] || python3 -c "open('rig.js','w').write('window.RIG='+open('rig.json').read()+';')"
python3 guion.py; python3 audio.py "$1/a.wav"; rm -rf "$1/f"; P=()
for k in 0 1 2 3; do node render.js "$1/f" "$(seq -s, $k 4 899)" 4 2 & P+=($!); done; for p in "${P[@]}"; do wait "$p"; done
ffmpeg -y -loglevel error -framerate 30 -i "$1/f/f%04d.jpg" -i "$1/a.wav" -vf hqdn3d=5:4:7:6 -c:v libx264 -preset fast -crf 20 -maxrate 13M -bufsize 26M -pix_fmt yuv420p -c:a aac -b:a 256k -movflags +faststart -t 30 "$2"
