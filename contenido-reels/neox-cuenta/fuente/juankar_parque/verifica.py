import os, numpy as np, subprocess, json, math, cv2
P='trabajo/'; SRC=os.environ["VIDEO_ORIGINAL"]   # la grabación de Juankar no se guarda aquí: el repositorio es público
def lee(f,vf,w,h,ch='gray'):
    q=subprocess.run(['ffmpeg','-loglevel','error','-i',f,'-vf',vf,'-fps_mode','passthrough','-f','rawvideo','-pix_fmt',ch,'-'],capture_output=True).stdout; return np.frombuffer(q,np.uint8).reshape(-1,h,w).astype(np.float32)
V=lee(P+'final.mp4','scale=540:960',540,960); O=lee(SRC,'scale=540:960',540,960); print('fotogramas',len(V),len(O))
plan=json.load(open(P+'plan.json')); f0=1.8*2*math.pi
# labios: la zona de la boca del original, llevada al sitio donde queda en el vídeo nuevo, comparada con desfases de -4 a +4 fotogramas
for d in plan:
    a,b=d['a'],d['b']; N=b-a; r={}
    for lag in range(-4,5):
        cs=[]
        for i in range(6,N-6,3):
            T=(a+i)/25; v=i/(N-1); e=v*v*(3-2*v); s=d['s0']+(d['s1']-d['s0'])*e; yt=d['y0']+(d['y1']-d['y0'])*e; X=540+d['x0']+(d['x1']-d['x0'])*e
            hx=4*math.sin(f0/2*T)+2.5*math.sin(1.7*T); hy=5*math.sin(f0*T)+2*math.sin(f0/2*T+.7); q=lambda x,y:((x-540)*s+X+hx,(y-280-520)*s+yt+425*s+hy)
            x0,y0=q(390,740); x1,y1=q(640,960); j=a+i+lag
            if j<0 or j>=len(O): continue
            m=V[a+i][int(y0/2):int(y1/2),int(x0/2):int(x1/2)]; o=O[j][370:480,195:320]; m=cv2.resize(m,(125,110)); m=m-cv2.GaussianBlur(m,(0,0),12); o=o-cv2.GaussianBlur(o,(0,0),12); cs.append(np.corrcoef(m.ravel(),o.ravel())[0,1])
        r[lag]=round(float(np.mean(cs)),4)
    print(d['n'],'mejor desfase:',max(r,key=r.get),'fotogramas',r[0],'vs ±1:',r[-1],r[1])
D=np.abs(np.diff(V,axis=0)).mean((1,2)); c=[138,176,234,352,526,622,725,820,929]; print('cortes',{k:round(float(D[k-1]),1) for k in c}); x=[i+1 for i in np.where(D>9)[0] if i+1 not in c]; print('saltos fuera de cortes:',x[:20])
L=np.abs(np.diff(V[:,820:940],axis=0)).mean((1,2)); print('parte baja, cambios bruscos:',[(i+1,round(float(L[i]),1)) for i in np.where(L>4)[0] if i+1 not in c][:20])
