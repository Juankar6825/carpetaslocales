#!/bin/bash
# Prepara un vídeo en el que sale Juankar, con las mismas herramientas de montaje que los de NEOX.
# Uso: bash nuevo_video.sh <grabación original> <carpeta de trabajo> ["0.4-5.2,5.6-12.1"]
#   Los tramos (en segundos) son lo que se conserva: sirven para quitar silencios largos y repeticiones.
set -e
H=$(cd "$(dirname "$0")" && pwd); REPO=$(cd "$H/../../../.." && pwd); D=$(realpath -m "$2")
case "$D/" in "$REPO"/*) echo "Esa carpeta está dentro del repositorio, que es público, y ahí no puede ir su cara. Usa el scratchpad."; exit 1;; esac
bash "$H/../nuevo_episodio.sh" "$D" >/dev/null
cp -r "$H/../animaciones" "$D/"; cp "$H/juankar.py" "$H/ejemplo_plan.json" "$D/"
python3 -c "import onnxruntime,cv2,numpy,sherpa_onnx" 2>/dev/null || pip install -q onnxruntime opencv-python-headless numpy sherpa-onnx
M=${JUANKAR_MODELOS:-$HOME/.cache/juankar_modelos}; mkdir -p "$M"; G=https://github.com
baja(){ [ -s "$M/$1" ] || { curl -fsSL -m 600 -o "$M/$1.parte" "$2" && mv "$M/$1.parte" "$M/$1"; }; }
baja rvm_r50.onnx $G/PeterL1n/RobustVideoMatting/releases/download/v1.0.0/rvm_resnet50_fp32.onnx & P1=$!
baja da2s.onnx $G/fabio-sim/Depth-Anything-ONNX/releases/download/v2.0.0/depth_anything_v2_vits.onnx & P2=$!
C=sherpa-onnx-nemo-fast-conformer-ctc-es-1424
{ [ -s "$M/$C/model.onnx" ] || { baja $C.tar.bz2 $G/k2-fsa/sherpa-onnx/releases/download/asr-models/$C.tar.bz2 && tar xjf "$M/$C.tar.bz2" -C "$M" && rm "$M/$C.tar.bz2"; }; } & P3=$!
wait $P1; wait $P2; wait $P3
cd "$D" && python3 juankar.py prepara "$1" "${3:-}"
echo "Listo en $D"
