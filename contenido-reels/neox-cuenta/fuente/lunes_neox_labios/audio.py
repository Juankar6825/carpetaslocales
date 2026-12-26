# Voz de NEOX (grabaciones que ya existían) + música y efectos sintetizados desde cero. 128 bpm, 64 beats = 30 s
import numpy as np,wave,sys,json
from scipy.signal import butter,sosfilt,sosfiltfilt,fftconvolve,resample_poly
from scipy.ndimage import maximum_filter1d,minimum_filter1d
from guion import INI,R as FR,wav,pal,B
GAN,TP=1.12,.86   # ganancia final y pico máximo
SR=48000;N=SR*30;rng=np.random.default_rng(7);Z=lambda:np.zeros((2,N+SR*3));MU,FX,VO=Z(),Z(),Z()
def put(bus,x,b,v,pan):
    i=int(round(b*B*SR))
    if i<0:x=x[-i:];i=0
    n=min(len(x),bus.shape[1]-i);bus[0,i:i+n]+=x[:n]*v*(1-max(0,pan));bus[1,i:i+n]+=x[:n]*v*(1+min(0,pan))
add=lambda x,b,v=1,pan=0:put(MU,x,b,v,pan)
fx=lambda x,b,v=1,pan=0:put(FX,x,b,v,pan)
T=lambda d:np.arange(int(d*SR))/SR
def flt(x,f,k='low',o=2):return sosfilt(butter(o,f,k,fs=SR,output='sos'),x)
noise=lambda d:rng.standard_normal(int(d*SR))
def kick(d=.42,f0=150,f1=46):t=T(d);return np.tanh(1.8*np.sin(2*np.pi*(f1*t+(f0-f1)/28*(1-np.exp(-28*t))))*np.exp(-6.5*t))+.25*flt(noise(d),2500,'high')*np.exp(-250*t)
def boom(d=1.7):t=T(d);return np.tanh(2.4*np.sin(2*np.pi*(34*t+(110-34)/9*(1-np.exp(-9*t))))*np.exp(-2.6*t))+.7*flt(noise(d),900)*np.exp(-7*t)
def clap():t=T(.28);e=sum(np.where(t>q,np.exp(-(t-q)*42),0) for q in(0,.012,.024));return flt(noise(.28),[900,6500],'band')*e*.8
def hat(o=0):d=.2 if o else .06;t=T(d);return flt(noise(d),7500,'high')*np.exp(-t*(16 if o else 70))*.5
def saw(f,d,c):t=T(d);x=sum(2*((f*k*t+rng.random())%1)-1 for k in(.994,1,1.007));return flt(x/3,c)
def bass(f,d):t=T(d);return np.tanh(2*saw(f,d,420)+.8*np.sin(2*np.pi*f*t))*np.minimum(1,t*200)*np.exp(-t*3)
def stab(fs,d=.36,c=3200):t=T(d);return sum(saw(f,d,c) for f in fs)/len(fs)*np.exp(-t*8)*np.minimum(1,t*400)
def pad(ms,d,c,at=3,de=.6):t=T(d);return sum(saw(n(m),d,c) for m in ms)/len(ms)*np.minimum(1,t*at)*np.exp(-t*de)*np.minimum(1,(d-t)*8)
def whoosh(d,up=1):t=T(d);x=noise(d);k=t/d if up else 1-t/d;return (flt(x,900)*(1-k)+flt(x,[1500,7000],'band')*k)*k**2.2
def tear(d=.17):t=T(d);return flt(noise(d),[1800,9000],'band')*(rng.random(len(t))**2)*np.exp(-t*2.7/d)*1.6
def crash(d=1.6,f=2500):return flt(noise(d),f,'high')*np.exp(-T(d)*3)
def riser(d,a,b):t=T(d);f=a*(b/a)**(t/d);ph=2*np.pi*np.cumsum(f)/SR;return (np.sin(ph)*.35+flt(noise(d),[1200,8000],'band')*.6)*(t/d)**2
def step():t=T(.1);return flt(noise(.1),700)*np.exp(-t*50)*2.2
def pop(f=620):t=T(.11);return np.sin(2*np.pi*(f*t+900*t*t*3))*np.exp(-t*38)*np.minimum(1,t*700)
def tick(f=2600):t=T(.035);return (np.sin(2*np.pi*f*t)+.5*flt(noise(.035),4000,'high'))*np.exp(-t*170)
def bell(f=1318,d=1.4):t=T(d);return sum(a*np.sin(2*np.pi*f*k*t)*np.exp(-t*e) for k,a,e in((1,1,3),(2.01,.5,5),(3.02,.25,8),(5.4,.12,14)))
n=lambda m:440*2**((m-69)/12)
w=lambda f,i,k=0:[q for q in pal if q['f']==f][i]['t1' if k else 't0']/B
# ---------- voz ----------
O=sorted((v['src'],v['t0'],v['t1'],k) for k,v in FR.items())
for i,(s,a,z,k) in enumerate(O):
    nx=O[i+1][1] if i+1<len(O) and O[i+1][0]==s else z+.4;pv=O[i-1][2] if i and O[i-1][0]==s else a-.4
    q0=a-min(.035,(a-pv)*.45);q1=z+min(.16,(nx-z)*.5);x=wav[s][int(q0*SR):int(q1*SR)].copy();f=int(.006*SR);x[:f]*=np.linspace(0,1,f);f=int(min(.05,(q1-z)*.8)*SR);x[-f:]*=np.linspace(1,0,f)
    put(VO,x,(INI[k]-(a-q0))/B,1.0 if s=='a' else 1.1,0)
v=VO[0];v=flt(v,75,'high');v=v+.28*flt(v,[2600,6500],'band')                                  # aire y presencia
e=np.sqrt(flt(maximum_filter1d(v*v,int(.012*SR)),18).clip(1e-9));th=.11;g=np.where(e>th,(th/e)**.55,1);v=v*flt(g,40).clip(.2,1)*1.75   # compresor suave
ir=noise(.32)*np.exp(-T(.32)*17);ir=flt(ir,[300,5200],'band');ir/=np.sqrt((ir**2).sum());wet=fftconvolve(v,ir)[:len(v)]*.085
VO=np.stack([v+wet,v+np.roll(wet,int(.009*SR))])
# ---------- música y efectos ----------
def beatbox(a,z,k=.7,c=.5,h=.4,ba=.4,rt=(33,29,36,31),st=0,ar=0,ch=((57,60,64),(53,57,60),(48,52,55),(55,59,62))):
    for b in np.arange(a,z,.5):
        i=int((b-a)//4)%4;off=b%1==.5
        if b%1==0 and k:add(kick(),b,k)
        if b%2==1 and c:add(clap(),b,c)
        if h:add(hat(off),b,h if off else h*.6,.3);add(hat(),b+.25,h*.45,-.3)
        if ba:add(bass(n(rt[i]+(12 if off else 0)),B*.45),b,ba)
        if st and b%4 in(0,1.5,2.5):add(stab([n(m+12) for m in ch[i]]),b,st,.2)
    if ar:
        for b in np.arange(a,z,.25):add(stab([n(ch[int((b-a)//4)%4][int(b*4)%3]+24)],.16,6000),b,ar,(-1)**int(b*4)*.6)
# 0-6 lunes tras lunes
beatbox(0,6,.75,0,.4,.42,(33,33,33,33));add(boom(),0,.6)
for k in range(1,12):fx(tear(.13),k*.5-.02,.42,(-1)**k*.5)
fx(tear(.3),5.38,1.1);fx(boom(.8),5.42,.5)
# 6-8 despertador
d=1.35*B;t=T(d);ring=(np.sin(2*np.pi*2150*t)+np.sin(2*np.pi*2780*t)*.7+np.sin(2*np.pi*4300*t)*.3)*(.5+.5*np.sign(np.sin(2*np.pi*22*t)))*(.4+.6*t/t[-1]);fx(ring,6,.17);fx(riser(d,150,1000),6,.5);fx(boom(),7.35,1.0);fx(crash(1.1,2200),7.35,.55)
# 8-14 hoy es sábado / no espero al lunes
beatbox(8,10.5,.8,.5,.5,.45,(33,33,33,33),.5);ts,tl=w('B',2),w('C',4);br=w('C',4,1)-.62;beatbox(11,13.5,.8,.5,.4,.45,(29,29,29,29),0)
fx(whoosh(.2),ts-.45,.7);fx(boom(.9),ts,.65);fx(whoosh(.2),tl-.45,.7);fx(boom(.9),tl,.6);fx(tear(.32),br,1.7);fx(boom(),br,.9);fx(crash(.8),br,.35);fx(riser(.55*B,200,900),13.4,.3)
# 14-19 el techo baja
h=[w('D',0),w('D',4)+.12,w('D',7)+.1]
for i,b in enumerate(h):fx(whoosh(.22),b-.5,.6);fx(boom(),b,.85+.12*i);add(stab([n(33-i),n(45-i),n(46-i)],.9,900),b,.55);fx(flt(noise(.5),1500)*np.exp(-T(.5)*9),b,.45)
add(pad((33,45,46),5*B,520,2,.1),14,.42)
for b in np.arange(15,19,1):add(kick(.3,90,42),b,.42);add(kick(.3,90,42),b+.35,.28)
# 19-24 empuja y rompe
add(riser(3*B,110,1700),19,.85)
for k in range(24):add(clap(),19+k/8,.08+.022*k)
for b in(19.5,20.25,21,21.5):fx(flt(noise(.3),500)*np.exp(-T(.3)*11),b,1.1);fx(tear(.2),b,.5)
fx(boom(),22,1.25);fx(crash(),22,.55);add(pad((57,61,64,69,73),2.2*B,5600,60,1.2),22,.95);add(bass(n(33),1.6*B),22,.6);add(kick(),22,1);add(kick(),23,.8);add(hat(1),22.5,.5);add(hat(1),23.5,.5)
# 24-28 zapatillas
beatbox(24,28,.85,.6,.5,.45,(33,33,33,33),.35)
for b in(w('E',3)+.1,w('E',5)+.1,w('E',5)+.75):fx(tear(.2)[::-1],b-.35,.8);fx(kick(.2,240,90),b,.5)
# 28-32 el portal se abre
fx(boom(.9),28.05,.6);fx(whoosh(1.3*B),28.2,.55);add(pad((57,64,69,73),4*B,2600,1.2,.05),28,.5);add(kick(),28,.7);add(kick(),30,.6);add(riser(2*B,200,2600),30,.8)
for k in range(16):add(clap(),30+k/8,.07+.028*k)
for k in range(4):fx(step(),29.6+k*.6,.5)
# 32-39 a correr
beatbox(32,39,1,.85,.6,.6,(33,29,36,31),.75,.2);add(boom(),32,1);fx(crash(),32,.5)
for b in range(32,39):fx(step(),b,.6)
fx(whoosh(.3),35.35,.8);fx(boom(.8),36,.5)
# 39-41 charco a cámara lenta
add(pad((48,55,60,64),2.1*B,1500,6,.2),39,.55);fx(whoosh(.2),39,.4);fx(boom(1.4),39.45,.95);fx(flt(noise(1.1),[600,5200],'band')*np.exp(-T(1.1)*4.5),39.45,.95);add(riser(1*B,250,2200),40,.6)
# 41-47.5 escaleras
beatbox(41,47.5,1,.85,.6,.6,(33,29,33,29),.7,.18);a1,a2=w('G',5,1)-.12,w('G',9,1)-.25
for b in np.arange(41,47.5,1):fx(step(),b,.5)
for b,k in((a1,1),(a2,1.2)):fx(whoosh(.2),b-.42,.5);fx(tear(.35),b,1.8*k);fx(boom(),b,.8*k);fx(crash(.9),b,.3*k)
# 47.5-53.5 cinco minutos
fx(crash(),47.5,.3);beatbox(48,53.5,.85,.6,.45,.5,(36,36,31,31),.5,.12,((60,64,67),(60,64,67),(59,62,67),(59,62,67)))
for b in np.arange(47.5,53.5,.5):fx(tick(2600 if b%1 else 2000),b,.32,.2)
fx(bell(1318),w('G2',4),.24)
# 53.5-59 pregunta y subida
fx(boom(.9),53.5,.6);beatbox(54,56.5,.75,0,.35,.42,(33,33,33,33));fx(bell(988,1),w('H',1),.13);fx(boom(.7),56.5,.5);add(riser(2.4*B,220,2900),56.5,.75)
for k in range(12):add(clap(),57.5+k/8,.05+.03*k)
# 59-64 HOY
q=w('H3',0);fx(boom(),q,1.25);fx(crash(1.8),q+.62,.42);add(pad((57,61,64,69,73),4.4*B,5200,3.2,.55),q+.1,1.05);add(kick(),59,1)
beatbox(60,63.5,.95,.8,.5,.55,(33,33,33,33),.6,.16,((57,61,64),)*4)
for i in range(9):fx(pop(520+60*(i%4)),q+.7+i*.45,.33,.4 if i%2==0 else -.4)
fx(boom(1),63.5,.6)
# ---------- mezcla: la voz manda ----------
en=flt(maximum_filter1d((np.abs(VO[0])>.02).astype(float),int(.16*SR)),7).clip(0,1);low=lambda x:np.stack([sosfiltfilt(butter(2,170,'low',fs=SR,output='sos'),c) for c in x])
ML,FL=low(MU),low(FX);dm,dh=1-.42*en,1-.72*en;M=ML*dm+(MU-ML)*dh;F=FL*(1-.35*en)+(FX-FL)*(1-.60*en)
bed=(M*.40+F*.44);mix=VO+bed
x=mix[:,:N];x=np.stack([flt(c,28,'high') for c in x]);x*=GAN
up=np.abs(resample_poly(x,4,1,axis=1)).reshape(2,-1,4).max((0,2));k=int(.004*SR);gr=minimum_filter1d(np.minimum(1,TP/np.maximum(up,1e-6)),2*k+1);gr=np.convolve(gr,np.hanning(2*k+1)/np.hanning(2*k+1).sum(),'same');x=x*gr   # limitador con anticipación (pico real)
f=int(.14*SR);x[:,-f:]*=np.linspace(1,0,f)
def guarda(p,x):
    with wave.open(p,'wb') as o:o.setnchannels(2);o.setsampwidth(2);o.setframerate(SR);o.writeframes((x.T.clip(-1,1)*32767).astype('<i2').tobytes())
guarda(sys.argv[1],x)
r=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9)
for k,vv in FR.items():
    i,j=int(INI[k]*SR),int((INI[k]+vv['t1']-vv['t0'])*SR);hp=lambda x:np.stack([flt(c,[250,5000],'band') for c in x[:,i:j]]);print(k,'voz %.1f dB  fondo %.1f dB  →  la voz va %.1f dB por encima (250-5000 Hz)'%(r(hp(VO)),r(hp(bed)),r(hp(VO))-r(hp(bed))))
print('pico %.2f'%np.abs(x).max())
