#!/usr/bin/env python3
"""Acorta los silencios de la voz de NEOX y la acelera un poco.
Uso: python3 voz_compacta.py voz_raw.mp3 [hueco=0.15] [tempo=1.12]
Deja voz.wav (con 0,05 s al principio y 0,3 s al final) y voz_pad.mp3."""
import subprocess as sp, re, sys
src=sys.argv[1]; gap=float(sys.argv[2]) if len(sys.argv)>2 else 0.15; tempo=float(sys.argv[3]) if len(sys.argv)>3 else 1.12
out=sp.run(['ffmpeg','-i',src,'-af','silencedetect=n=-38dB:d=0.15','-f','null','-'],capture_output=True,text=True).stderr
st=[float(x) for x in re.findall(r'silence_start: ([0-9.]+)',out)];en=[float(x) for x in re.findall(r'silence_end: ([0-9.]+)',out)]
dur=float(sp.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',src]))
segs=[];t=0
for a,b in zip(st,en):
  if a<0.05: t=b-0.05;continue
  segs.append((t,a+0.04)); t=b-0.04
if t<dur-0.1: segs.append((t,dur))
fc='';parts=[]
for i,(a,b) in enumerate(segs):
  fc+=f'[0]atrim={a}:{b},asetpts=PTS-STARTPTS[s{i}];';parts.append(f'[s{i}]')
  if i<len(segs)-1: fc+=f'anullsrc=r=44100:cl=mono,atrim=0:{gap}[g{i}];';parts.append(f'[g{i}]')
fc+=''.join(parts)+f'concat=n={len(parts)}:v=0:a=1,atempo={tempo}[o]'
sp.run(['ffmpeg','-y','-loglevel','error','-i',src,'-filter_complex',fc,'-map','[o]','-ar','44100','-ac','1','voz_trim.wav'],check=True)
sp.run(['ffmpeg','-y','-loglevel','error','-f','lavfi','-t','0.05','-i','anullsrc=r=44100:cl=mono','-i','voz_trim.wav','-f','lavfi','-t','0.3','-i','anullsrc=r=44100:cl=mono','-filter_complex','[0][1][2]concat=n=3:v=0:a=1','voz.wav'],check=True)
sp.run(['ffmpeg','-y','-loglevel','error','-i','voz.wav','-b:a','192k','voz_pad.mp3'],check=True)
print('duracion',sp.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0','voz.wav'],text=True).strip())
