# Sonidos de cada palabra con su tiempo, leídos a ojo en el espectrograma. "palabra: sonido inicio ... fin"
import json
SRC={'a':'../../avatar/voz_tiktok_serie1_parte4_el_lunes_que_nunca_llega.mp3','b':'../../avatar/voz_seguida_video4.mp3'}
F=[
('A','a',"""Tres|t .045 r .06 e .085 s .19 .29
años|a .29 ny .365 o .43 s .53 .58
diciendo:|d .58 i .60 z .66 y .77 e .795 n .85 d .94 o .96 1.16
«El|e 1.37 l 1.45 1.53
lunes|l 1.53 u 1.61 n 1.69 e 1.76 s 1.81 1.905
empiezo».|e 1.905 m 1.955 p 2.03 y 2.09 e 2.12 z 2.215 o 2.34 2.53"""),
('B','a',"""Hoy|o 2.92 i 3.00 3.06
es|e 3.06 s 3.15 3.24
sábado.|s 3.24 a 3.32 b 3.39 a 3.43 d 3.49 o 3.53 3.73"""),
('C','a',"""Y|i 4.00 4.10
no|n 4.10 o 4.18 4.28
espero|e 4.28 s 4.31 p 4.37 e 4.425 r 4.52 o 4.55 4.61
al|a 4.61 l 4.665 4.72
lunes.|l 4.72 u 4.78 n 4.865 e 4.89 s 5.00 5.20"""),
('D','a',"""Lo|l 5.53 o 5.59 5.66
que|k 5.66 e 5.70 5.77
toleras|t 5.77 o 5.81 l 5.89 e 5.94 r 6.00 a 6.03 s 6.10 6.155
de|d 6.155 e 6.175 6.24
ti|t 6.24 i 6.305 6.50
es|e 6.68 s 6.77 6.87
tu|t 6.87 u 6.91 7.00
techo.|t 7.00 e 7.05 ch 7.15 o 7.28 7.48"""),
('E','a',"""Así|a 7.79 s 7.86 i 7.94 8.00
que|k 8.00 e 8.05 8.11
me|m 8.11 e 8.18 8.24
ato|a 8.24 t 8.30 o 8.365 8.42
las|l 8.42 a 8.46 s 8.50 8.55
zapatillas|z 8.55 a 8.60 p 8.65 a 8.695 t 8.75 i 8.80 y 8.87 a 8.94 s 9.05 9.18"""),
('E2','a',"""y|i 9.26 9.31
salgo.|s 9.31 a 9.42 l 9.52 g 9.58 o 9.61 9.78"""),
('F','a',"""Diez|d 10.14 y 10.20 e 10.235 z 10.30 10.36
minutos.|m 10.36 i 10.40 n 10.45 u 10.52 t 10.56 o 10.61 s 10.72 10.87"""),
('F2','a',"""No|n 11.07 o 11.15 11.19
hace|a 11.19 z 11.265 e 11.33 11.38
falta|f 11.38 a 11.44 l 11.49 t 11.51 a 11.555 11.61
más.|m 11.61 a 11.67 s 11.77 11.93"""),
('G','b',"""El|e 13.64 l 13.70 13.745
cambio|k 13.745 a 13.79 m 13.87 b 13.945 y 13.96 o 13.99 14.08
no|n 14.08 o 14.14 14.20
empieza|e 14.20 m 14.26 p 14.32 y 14.37 e 14.41 z 14.465 a 14.555 14.605
el|e 14.605 l 14.65 14.70
lunes|l 14.70 u 14.765 n 14.85 e 14.93 s 15.03 15.12
ni|n 15.12 i 15.18 15.26
el|e 15.26 l 15.31 15.36
día|d 15.36 i 15.405 a 15.50 15.58
uno.|u 15.58 n 15.70 o 15.77 15.95"""),
('G2','b',"""Empieza|e 16.28 m 16.335 p 16.43 y 16.49 e 16.53 z 16.59 a 16.665 16.72
en|e 16.72 n 16.76 16.79
los|l 16.79 o 16.83 s 16.875 16.975
próximos|p 16.975 r 17.04 o 17.06 k 17.135 s 17.185 i 17.285 m 17.33 o 17.375 s 17.425 17.535
cinco|z 17.535 i 17.625 n 17.68 k 17.815 o 17.87 17.935
minutos.|m 17.935 i 17.985 n 18.035 u 18.09 t 18.17 o 18.24 s 18.365 18.50"""),
('H','a',"""¿Empiezas|e 12.37 m 12.42 p 12.48 y 12.53 e 12.565 z 12.63 a 12.685 s 12.74 12.81
hoy?|o 12.81 i 12.89 13.00"""),
('H2','a',"""Escribe|e 13.35 s 13.40 k 13.50 r 13.56 i 13.60 b 13.69 e 13.73 13.87"""),
('H3','a',"""HOY.|o 14.12 i 14.22 14.46""")]
def frases():
    out={}
    for n,src,t in F:
        W=[]
        for l in t.split('\n'):
            w,r=l.split('|'); q=r.split(); ph=[(q[i],float(q[i+1])) for i in range(0,len(q)-1,2)]; fin=float(q[-1]); T=[p[1] for p in ph]+[fin]
            assert all(b>a for a,b in zip(T,T[1:])),(w,T); W.append(dict(w=w,t0=T[0],t1=fin,ph=[dict(p=p[0],t0=T[i],t1=T[i+1]) for i,p in enumerate(ph)]))
        out[n]=dict(src=src,t0=W[0]['t0'],t1=W[-1]['t1'],words=W)
    return out
if __name__=='__main__':
    R=frases(); print({k:round(v['t1']-v['t0'],2) for k,v in R.items()},'total',round(sum(v['t1']-v['t0'] for v in R.values()),2))
