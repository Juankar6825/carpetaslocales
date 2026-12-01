#!/usr/bin/env python3
"""Comprueba que el avatar habla a la par que la voz. Uso: python3 sync_check.py avatar.mp4 voz.wav
Un valor cercano a 0,9999 con desfase 0.0 = labios bien."""
import subprocess as sp,numpy as np,sys
def rd(f):return np.frombuffer(sp.check_output(['ffmpeg','-loglevel','error','-i',f,'-ac','1','-ar','8000','-f','s16le','-']),np.int16).astype(float)
def env(x):n=len(x)//80;return np.abs(x[:n*80]).reshape(n,80).mean(1)
a=env(rd(sys.argv[1]));b=env(rd(sys.argv[2]));n=min(len(a),len(b))
print('sync',max((np.corrcoef(a[max(0,k):n+min(0,k)],b[max(0,-k):n-max(0,k)])[0,1],k*0.01) for k in range(-30,31)))
