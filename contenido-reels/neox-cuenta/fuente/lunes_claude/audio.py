# Música y efectos, sintetizados desde cero (128 bpm, 64 beats = 30 s)
import numpy as np, wave, sys
from scipy.signal import butter,sosfilt
SR=48000;B=60/128;N=SR*30;rng=np.random.default_rng(7);L=np.zeros(N+SR*3);R=L.copy();duck=np.ones_like(L)
def add(x,b,v=1,pan=0,bus=None):
    i=int(b*B*SR);n=min(len(x),len(L)-i);L[i:i+n]+=x[:n]*v*(1-max(0,pan));R[i:i+n]+=x[:n]*v*(1+min(0,pan))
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
def whoosh(d,up=1):t=T(d);x=noise(d);k=t/d if up else 1-t/d;return (flt(x,900)*(1-k)+flt(x,[1500,7000],'band')*k)*k**2.2
def tear():t=T(.17);return flt(noise(.17),[1800,9000],'band')*(rng.random(len(t))**2)*np.exp(-t*16)*1.6
def riser(d,a,b):t=T(d);f=a*(b/a)**(t/d);ph=2*np.pi*np.cumsum(f)/SR;return (np.sin(ph)*.35+flt(noise(d),[1200,8000],'band')*.6)*(t/d)**2
def step():t=T(.1);return flt(noise(.1),700)*np.exp(-t*50)*2.2
n=lambda m:440*2**((m-69)/12)
# 0-8 calendario: páginas y tic-tac con pulso
for k in range(16):add(tear(),k*.5,.8,(-1)**k*.5)
for b in range(0,12):add(kick(),b,.62);
for b in np.arange(0,12,.5):add(hat(),b,.35)
for b in range(0,12,2):add(bass(n(33),B*1.8),b,.35)
add(boom(),0,.7);add(tear(),5,1.3);add(boom(.8),5,.4)
# 8-11 despertador
t=T(3*B);ring=(np.sin(2*np.pi*2150*t)+np.sin(2*np.pi*2780*t)*.7+np.sin(2*np.pi*4300*t)*.3)*(.5+.5*np.sign(np.sin(2*np.pi*22*t)))*(.35+.65*t/t[-1]);add(ring,8,.13);add(riser(3*B,150,900),8,.35)
add(boom(),11,.95);add(flt(noise(.8),3000,'high')*np.exp(-T(.8)*7),11,.5)
# 12-15 ojo: vacío y latido
for b in(12,12.4,13,13.4,14,14.4):add(kick(.3,90,42),b,.6)
add(whoosh(B*.8),14.2,.6)
# 15-20 techo: golpes cada vez más graves; 20-22 tensión
for i,b in enumerate((15,16,17,18,19)):add(boom(),b,.75+.07*i);add(stab([n(33-i),n(45-i),n(46-i)],.9,900),b,.6);add(flt(noise(.5),1500)*np.exp(-T(.5)*9),b,.4)
add(riser(2*B,120,1500),20,.7)
for k in range(16):add(clap(),20+k/8,.12+.03*k)
add(boom(),22,1.1);add(flt(noise(1.6),2500,'high')*np.exp(-T(1.6)*3),22,.45);add(sum(saw(n(m),2*B,5200) for m in(57,61,64,69))/4*np.exp(-T(2*B)*1.6),22,.75)
# 24-32 subida
ro=[45,45,48,43]
for b in range(24,30):add(kick(),b,.8)
for b in(25,27,29):add(clap(),b,.6)
for b in(25,26,27):add(tear()[::-1],b-.3,.9);add(stab([n(69),n(76)],.2),b,.45)
for b in np.arange(24,31,.5):add(hat(),b,.5);add(bass(n(33),B*.45),b,.42)
add(whoosh(1.5*B),29,.8);add(boom(.9),29,.5);add(riser(2*B,200,2400),30,.75)
for k in range(8):add(clap(),31+k/8,.2+.05*k)
# 32-57 carrera a tope (40-44 a medio gas: cámara lenta)
ch=[[57,60,64],[53,57,60],[48,52,55],[55,59,62]];rt=[33,29,36,31]
def groove(a,z):
    for b in np.arange(a,z,.5):
        i=int((b-32)//4)%4;w=b%1==.5
        if b%1==0:add(kick(),b,1)
        if b%2==1:add(clap(),b,.85)
        add(hat(w),b,.6 if w else .35,.3);add(hat(),b+.25,.28,-.3);add(bass(n(rt[i]+(12 if w else 0)),B*.45),b,.6)
    for b in np.arange(a,z,4):
        i=int((b-32)//4)%4
        for q in(0,.75,1.5,2.5,3.25):
            if b+q<z:add(stab([n(m+12) for m in ch[i]]),b+q,.75,.2)
        for q in np.arange(0,4,.25):
            if b+q<z:add(stab([n(ch[i][int(q*4)%3]+24)],.16,6000),b+q,.2,(-1)**int(q*4)*.6)
groove(32,40);groove(44,57)
for b in np.arange(32,40,1):add(step(),b,.6)
add(boom(),32,1);add(boom(),36,.6)
for b in range(40,44):add(kick(.5,80,40),b,.45)
add(sum(saw(n(m),4*B,1500) for m in(48,55,60,64))/4*np.minimum(1,T(4*B)*3),40,.5);add(boom(2),41,.9)
sp=flt(noise(1.3),[600,5200],'band')*np.exp(-T(1.3)*4);add(sp,41,.9);add(riser(1.5*B,200,2000),42.5,.6)
add(boom(),44,.8);add(tear(),48.5,2);add(boom(),48.5,.8);add(boom(),51,.7);add(boom(),54,.8);add(flt(noise(1.5),3000,'high')*np.exp(-T(1.5)*3),54,.35)
# 57-64 cierre
for b in(57,57.35,57.9,58.3):add(kick(),b,.8);add(stab([n(45),n(57)],.3),b,.6)
add(riser(1*B,300,2600),59,.7);add(boom(),60,1.1);add(boom(),60.5,.9)
for b in(60,61,62,63):add(kick(),b,.9)
for b in(61,63):add(clap(),b,.8)
for b in np.arange(60,64,.5):add(bass(n(33),B*.45),b,.5);add(hat(1),b+.0,.3)
add(sum(saw(n(m),4*B,5000) for m in(57,61,64,69,73))/5*np.exp(-T(4*B)*.9),60.5,.8)
x=np.stack([L,R])[:,:N];x=np.stack([flt(c,28,'high') for c in x]);x=np.tanh(x*.95);f=int(.12*SR);x[:,-f:]*=np.linspace(1,0,f);x/=abs(x).max()*1.05
w=wave.open(sys.argv[1],'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((x.T*32767).astype('<i2').tobytes());w.close()
