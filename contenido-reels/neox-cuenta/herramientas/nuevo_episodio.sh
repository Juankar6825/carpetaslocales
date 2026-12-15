#!/bin/bash
# Crea una carpeta de trabajo con todo lo necesario para montar un vídeo de NEOX.
# Uso: bash nuevo_episodio.sh /ruta/de/trabajo
set -e
H=$(cd "$(dirname "$0")" && pwd); D=$1; mkdir -p "$D"
cp "$H"/avatar_seguido.html "$H"/renderavs.js "$H"/boom.wav "$H"/musica_fondo.wav "$H"/comp.sh "$H"/*.py "$D"/
if [ ! -d "$H/node_modules/@fontsource" ]; then (cd "$H" && npm install --silent); fi
ln -sfn "$H/node_modules" "$D/node_modules"
cp "$H/ejemplo_data_seg.js" "$D/data_seg.js"
echo "Listo en $D"
