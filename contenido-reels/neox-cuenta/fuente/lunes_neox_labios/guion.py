# Coloca cada frase en el vídeo y calcula boca, cabeza, cejas y párpados a 120 muestras por segundo -> datos.js
import json,numpy as np,subprocess
from scipy.io import wavfile
from scipy.ndimage import gaussian_filter1d as G1
from fonemas import frases,SRC
B=60/128; FS=120; DUR=30.0; N=int(DUR*FS)+1; T=np.arange(N)/FS
INI={'A':.03,'B':8.25*B,'C':10.6*B,'D':14.1*B,'E':24.1*B,'E2':28.5*B,'F':33*B,'F2':36.5*B,'G':41.6*B,'G2':48*B,'H':54*B,'H2':57.25*B-.015,'H3':59*B-.015}
R=frases(); CAN=['M','A','E','I','O','U','F','S','L','K','lengua']
wav={}
for k,f in SRC.items():
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f,'-ac','1','-ar','48000',f'/tmp/_v{k}.wav'],check=True); wav[k]=wavfile.read(f'/tmp/_v{k}.wav')[1]/32768
V=lambda **k:np.array([k.get(c,0.) for c in CAN])
TAR={'a':V(A=.92,M=.08),'e':V(E=.82,M=.18),'i':V(I=.76,M=.24),'o':V(O=.96,M=.04),'u':V(U=.96,M=.04),'y':V(I=.7,M=.3),'m':V(M=1),'p':V(M=1),'b':V(M=.93),'f':V(F=.92,M=.08),'s':V(S=.74,M=.26),'z':V(S=.72,M=.28,lengua=.45),'ch':V(S=.3,U=.55,M=.15)}
for c in('l','n','t','d','r','ny'): TAR[c]=V(L=.62,M=.38,lengua=1)
for c in('k','g'): TAR[c]=V(K=.62,M=.38)
DOM=dict(m=1,p=1,b=1,f=.95,ch=.9,s=.62,z=.62,y=.7,l=.5,n=.5,t=.55,d=.5,r=.4,ny=.55,k=.35,g=.35); VOC='aeiou'
REPOSO=V(M=.93); sm=lambda x:(lambda t:t*t*(3-2*t))(np.clip(x,0,1))
W=np.tile(REPOSO,(N,1)); pal=[]; cierres=[]; tonicas=[]
for n,f in R.items():
    off=INI[n]-f['t0']; x=wav[f['src']]; ph=[p for w in f['words'] for p in w['ph']]
    env=lambda a,b:np.sqrt((x[int(a*48000):int(b*48000)]**2).mean()); mx=max(env(p['t0'],p['t1']) for p in ph if p['p'] in VOC)
    tg=[]
    for i,p in enumerate(ph):
        c=p['p']; v=TAR[c].copy()
        if c in VOC: k=float(np.clip(.60+.46*np.sqrt(env(p['t0'],p['t1'])/mx),.6,1.05)); v=v*k; v[0]+=(1-k)*.9 if k<1 else 0
        else:
            vv=[TAR[ph[j]['p']] for j in(i-1,i-2) if j>=0 and ph[j]['p'] in VOC][:1]+[TAR[ph[j]['p']] for j in(i+1,i+2) if j<len(ph) and ph[j]['p'] in VOC][:1]
            if vv: d=DOM[c]; l=v[-1]; v=d*v+(1-d)*np.mean(vv,0); v[-1]=l
        tg.append(v)
    K=[(ph[0]['t0']-.30,REPOSO),(ph[0]['t0']-.17,REPOSO),(ph[0]['t0']-.07,.55*REPOSO+.45*tg[0])]
    for i,(p,v) in enumerate(zip(ph,tg)):
        a,b=p['t0'],p['t1']; d=b-a; m=min(.36*d,.032)
        if p['p'] in 'mpb': K+=[(a-.004,v),(max(a+.004,b-.010),v)]; cierres.append((a+off,b+off,p['p']))
        else: K+=[(a+m,v),(b-m,v)]
        if i+1<len(ph) and ph[i+1]['t0']-b>.06: g=ph[i+1]['t0']-b; q=.35*v+.65*REPOSO; K+=[(b+.35*g,q),(b+.7*g,q)]
    K+=[(ph[-1]['t1']+.13,REPOSO),(ph[-1]['t1']+.3,REPOSO)]
    tk=np.array([k[0] for k in K])+off; vk=np.array([k[1] for k in K]); o=np.argsort(tk,kind='stable'); tk,vk=tk[o],vk[o]
    s=(T>=tk[0])&(T<=tk[-1]); j=np.clip(np.searchsorted(tk,T[s],side='right')-1,0,len(tk)-2); u=sm((T[s]-tk[j])/np.maximum(tk[j+1]-tk[j],1e-4))[:,None]; W[s]=vk[j]*(1-u)+vk[j+1]*u
    for w in f['words']: pal.append(dict(f=n,w=w['w'],t0=round(w['t0']+off,3),t1=round(w['t1']+off,3)))
W=G1(W,1.5,axis=0)
for a,b,c in cierres:   # los cierres de labios se respetan siempre
    C=sm((T-(a-.022))/.028)*sm(((b+.022)-T)/.032); W=W*(1-C[:,None])+C[:,None]*TAR[c]
AD=.018; W=np.stack([np.interp(T+AD,T,W[:,i]) for i in range(W.shape[1])],-1)      # la boca va un pelín por delante del sonido
# ---------- cabeza y gestos ----------
rng=np.random.default_rng(11)
def ruido(per,amp): k=np.arange(0,DUR+per*3,per); return np.interp(T,k,G1(rng.standard_normal(len(k)),.6))*amp
C={'yaw':G1(ruido(.8,.028),14),'pitch':G1(ruido(.7,.018),14),'roll':G1(ruido(1.1,.018),18),'hx':G1(ruido(.9,1.0),14),'hy':G1(ruido(.8,.7),14)}
Z=lambda:np.zeros(N); C.update(CEJAS=Z(),CENO=Z(),SERIO=Z(),MIRADA=Z(),PARP=Z())
def gol(c,t,v,at=.09,re=.28): C[c]+=v*np.where(T<t,np.exp(-((T-t)/at)**2*2),np.exp(-((T-t)/re)**2*2))   # gesto puntual
def tramo(c,a,b,v,s=.14): C[c]+=v*sm((T-a+s/2)/s)*sm((b+s/2-T)/s)
P=lambda f,w:next(p['t0'] for p in pal if p['f']==f and p['w'].lower().strip('«».:,¿?').startswith(w))
def cab(t,k=1): gol('pitch',t,.050*k); gol('hy',t,1.5*k); 
def no(t,k=1): gol('yaw',t,-.055*k,.07,.10); gol('yaw',t+.17,.075*k,.08,.10); gol('yaw',t+.34,-.045*k,.08,.14)
tramo('MIRADA',0,6.6,1); tramo('SERIO',0,2.6,.45); cab(P('A','tres')+.08); gol('CEJAS',P('A','años')+.05,.8,.12,.4); cab(P('A','años')+.06,.8); no(P('A','lunes'),1.0); cab(P('A','empiezo')+.2,.7); gol('CENO',P('A','lunes')+.15,.55,.2,.5)
gol('roll',1.75,.035,.3,.5); gol('roll',.4,-.03,.3,.5)
gol('CEJAS',P('B','sábado')+.1,1.0,.12,.5); cab(P('B','hoy')+.05); cab(P('B','sábado')+.1,1.2); gol('roll',P('B','sábado')+.15,-.045,.2,.5)
no(P('C','no'),1.15); cab(P('C','espero')+.12,.8); gol('CENO',P('C','no')+.1,.7,.15,.5); cab(P('C','lunes')+.08,1.1); gol('CEJAS',P('C','lunes')+.15,.6,.12,.35)
tramo('MIRADA',6.6,9.0,.75); tramo('CENO',6.65,10.25,1.0); tramo('SERIO',6.6,10.25,.95)
tramo('CENO',14.9,22.0,.45); tramo('CEJAS',14.9,22.0,.15); cab(P('F','diez')+.1,.8); cab(P('F2','hace')+.05,.8); cab(P('G','cambio')+.05); no(P('G','no'),.7); cab(P('G','lunes')+.1); cab(P('G','uno')+.05)
tramo('MIRADA',22.2,30,1); cab(P('G2','empieza')+.25); cab(P('G2','próximos')+.08); gol('CEJAS',P('G2','cinco')+.08,1.0,.12,.45); cab(P('G2','cinco')+.08,1.2); gol('roll',P('G2','minutos'),.035,.25,.5)
gol('CEJAS',P('H','hoy')+.05,1.15,.14,.7); cab(P('H','empiezas')+.2,.7); gol('pitch',P('H','hoy')+.1,-.05,.12,.6); gol('roll',P('H','hoy')+.1,.05,.18,.8)
cab(P('H2','escribe')+.28); cab(P('H3','hoy')+.06,1.7); gol('CEJAS',P('H3','hoy')+.08,.9,.1,.9)
for t in(1.25,2.78,4.80,6.35,9.55,16.45,18.15,22.25,24.85,26.35,28.55,29.6):   # parpadeos
    C['PARP']=np.maximum(C['PARP'],np.where(T<t,sm((T-t+.075)/.075),sm((t+.155-T)/.125)))
for k in('CEJAS','CENO','SERIO','MIRADA','PARP'): C[k]=np.clip(C[k],0,1.15)
C['yaw']=np.clip(C['yaw'],-.13,.13)
json.dump(dict(fs=FS,can=CAN,W=[[round(float(v),3) for v in r] for r in W],C={k:[round(float(x),4) for x in v] for k,v in C.items()},pal=pal,ini=INI),open('/tmp/_datos.json','w'))
open('datos.js','w').write('window.DAT='+open('/tmp/_datos.json').read()+';')
if __name__=='__main__':
    for n in R: print(n,'%.2f→%.2f  (beat %.1f→%.1f)'%(INI[n],INI[n]+R[n]['t1']-R[n]['t0'],INI[n]/B,(INI[n]+R[n]['t1']-R[n]['t0'])/B),' '.join(p['w'] for p in pal if p['f']==n))
    m=[(round(a,2),c,round(float(W[int(((a+b)/2-AD*0)*FS),0]),2)) for a,b,c in cierres]; print('cierres de labios (peso M en el centro):',m)
