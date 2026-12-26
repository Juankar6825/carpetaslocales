#!/usr/bin/env python3
"""Mezcla voz + música (se baja sola cuando habla NEOX) + golpes, a -14 LUFS, y une con el vídeo.
Uso: python3 mezcla.py TOTAL_SEGUNDOS "0,3.4,9.85" [video_sin_audio=avs_noaudio.mp4] [salida=final.mp4]
Necesita en la carpeta: voz.wav, boom.wav y musica_fondo.wav."""
import subprocess as sp,sys
tot=float(sys.argv[1]);b=[float(x) for x in sys.argv[2].split(',') if x]
vid=sys.argv[3] if len(sys.argv)>3 else 'avs_noaudio.mp4';outp=sys.argv[4] if len(sys.argv)>4 else 'final.mp4'
ins=['-i','voz.wav','-stream_loop','-1','-i','musica_fondo.wav']+sum([['-i','boom.wav'] for _ in b],[])
fc=f"[0]aformat=sample_rates=44100:channel_layouts=stereo,apad=whole_dur={tot},asplit=2[v][sc];[1]atrim=0:{tot},volume=0.2,afade=t=out:st={tot-1.2}:d=1.2,aformat=sample_rates=44100:channel_layouts=stereo[mu];[mu][sc]sidechaincompress=threshold=0.03:ratio=8:attack=20:release=300[md];"
for i,t in enumerate(b):fc+=f"[{i+2}]adelay={int(t*1000)}|{int(t*1000)},volume=0.45,aformat=sample_rates=44100:channel_layouts=stereo[b{i}];"
fc+="[v][md]"+''.join(f"[b{i}]" for i in range(len(b)))+f"amix=inputs={2+len(b)}:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[o]"
sp.run(['ffmpeg','-y','-loglevel','error']+ins+['-filter_complex',fc,'-map','[o]','-t',str(tot),'-ar','44100','mixn.wav'],check=True)
sp.run(['ffmpeg','-y','-loglevel','error','-i',vid,'-i','mixn.wav','-map','0:v','-map','1:a','-c:v','libx264','-crf','21','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',outp],check=True)
print('ok',outp)
