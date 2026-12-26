#!/usr/bin/env bash
set -e
K=/home/user/carpetaslocales/contenido-reels/neox-cuenta/herramientas/animaciones
B=$(pwd)
for v in v1_lo_que_toleras v2_manana_empiezo v3_el_dia_25; do
  rm -rf $v; cp -r $K $v; cp $v.js $v/anim_data.js; img=$(cat $v.img)
  ffmpeg -y -loglevel error -framerate 30 -loop 1 -t 15 -i $img -stream_loop -1 -i musica_fondo.wav -i boom.wav -i boom.wav \
   -filter_complex "[0]scale=1080:1920,setsar=1,zoompan=z='1.02+0.0007*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30,eq=brightness=-0.10:saturation=0.95[v];\
[1:a]atrim=0:15,volume=0.55,afade=t=in:d=0.4,afade=t=out:st=13.8:d=1.2[m];[2:a]volume=0.8[b1];[3:a]adelay=13000|13000,volume=0.6[b2];\
[m][b1][b2]amix=inputs=3:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]" \
   -map "[v]" -map "[a]" -t 15 -c:v libx264 -pix_fmt yuv420p -crf 18 -c:a aac -b:a 192k $v/base.mp4
  (cd $v && bash montar.sh base.mp4 >/dev/null)
  cp $v/animacion_encima.mp4 $B/$v.mp4
  for t in 1.5 4 8 10.5 12 14.5; do ffmpeg -y -loglevel error -ss $t -i $B/$v.mp4 -frames:v 1 -vf scale=216:384 $B/${v}_$t.png; done
done
python3 - <<'PY'
from PIL import Image
rows=[]
for v in ['v1_lo_que_toleras','v2_manana_empiezo','v3_el_dia_25']:
  ims=[Image.open(f'{v}_{t}.png') for t in ['1.5','4','8','10.5','12','14.5']]
  r=Image.new('RGB',(216*6,384));[r.paste(im,(i*216,0)) for i,im in enumerate(ims)];rows.append(r)
c=Image.new('RGB',(216*6,384*3));[c.paste(r,(0,i*384)) for i,r in enumerate(rows)];c.save('hoja.png')
PY
echo HECHO
