# Juankar (recortado de su propia grabación, sin tocar su cara ni sus labios) paseando por el parque.
# uso: compone2.py plan.json indice salida.mp4 [--fotos t1 t2 ...]
import os, numpy as np, cv2, subprocess, sys, json, math
cv2.setNumThreads(1)
SRC=os.environ["VIDEO_ORIGINAL"]   # la grabación de Juankar no se guarda aquí: el repositorio es público
M='trabajo/mate/'; P='trabajo/'
W,H=1080,1920; FW,FH,Y0=1080,960,280; EXT=1400; FPS=25; R0,R1=780,900
plan=json.load(open(sys.argv[1])); d=plan[int(sys.argv[2])]; out=sys.argv[3]
fotos=[float(x) for x in sys.argv[5:]] if len(sys.argv)>4 else None
a,b=d['a'],d['b']; N=b-a
def lee(f,ini,n,pf,w,h,ch,vf=None):
    p=subprocess.Popen(['ffmpeg','-loglevel','error','-ss',f'{max(ini/FPS-.002,0):.4f}','-i',f]+(['-vf',vf] if vf else [])+['-frames:v',str(n),'-fps_mode','passthrough','-f','rawvideo','-pix_fmt',pf,'-'],stdout=subprocess.PIPE)
    while True:
        q=p.stdout.read(w*h*ch)
        if len(q)<w*h*ch: return
        yield np.frombuffer(q,np.uint8).reshape((h,w)+((ch,) if ch>1 else ()))
A=lee(M+'alfa.mkv',a,N,'gray',FW,FH,1); F=lee(M+'fig.mkv',a,N,'rgb24',FW,FH,3); S=lee(SRC,a,N,'rgb24',FW,R1-R0,3,f'crop={FW}:{R1-R0}:0:{Y0+R0}')
B=lee(P+d['fondo'],d['f0'],N,'rgb24',W,H,3)
yy=np.arange(R0,R1)+Y0; al_f=np.clip((yy-1072)/140,0,.72)[:,None,None].astype(np.float32); CF=np.array([18.5,24.5,30.5],np.float32)   # fundido a oscuro del original
rng=np.random.default_rng(7)
def tela():
    """pliegues suaves en diagonal para la parte de chaqueta que no existe en la grabación"""
    n=rng.normal(size=(EXT,FW)).astype(np.float32); K=cv2.getRotationMatrix2D((FW/2,EXT/2),14,1)
    g=cv2.GaussianBlur(n,(0,0),sigmaX=26,sigmaY=150); g=cv2.warpAffine(g,K,(FW,EXT),borderMode=cv2.BORDER_REFLECT); f=cv2.GaussianBlur(n,(0,0),sigmaX=9,sigmaY=60); f=cv2.warpAffine(f,K,(FW,EXT),borderMode=cv2.BORDER_REFLECT)
    return (g/np.abs(g).max())*.22+(f/np.abs(f).max())*.10
TL=tela(); ant=None
def cuerpo(f,al,src,rc):
    """rc: última fila buena. Por encima de 838 manda el recorte; hasta rc, la grabación con el fundido deshecho; por debajo, tela continuada"""
    global ant
    g=np.zeros((EXT,FW,3),np.float32); g[:FH]=f; m=np.zeros((EXT,FW),np.float32); m[:FH]=al
    u=((src.astype(np.float32)-al_f*CF)/(1-al_f)).clip(0,255)
    if rc>800:
        n=rc-R0; w=np.clip((np.arange(n)-6)/14,0,1)[:,None,None]; us=cv2.GaussianBlur(u,(0,0),2.6); kk=np.clip((np.arange(n)-30)/60,0,1)[:,None,None]; g[R0:rc]=g[R0:rc]*(1-w)+(u[:n]*(1-kk)+us[:n]*kk)*w
        am=al[826:838].astype(np.float32).mean(0); m[838:]=am; k=np.clip((np.arange(820,838)-820)/18,0,1)[:,None]; m[820:838]=al[820:838]*(1-k)+am*k
    else: am=al[rc-12:rc].astype(np.float32).mean(0); m[rc:]=am
    if rc>800:                                                                                               # mismo tono de tela arriba y abajo (el fundido deshecho tiraba a violeta)
        co=(np.arange(FW)>200)&(np.arange(FW)<330)|(np.arange(FW)>660)&(np.arange(FW)<1000); t0=g[770:800][:,co].mean((0,1)); t1=g[rc-22:rc][:,co].mean((0,1)); q_=t0/np.maximum(t1,1); lu=float(q_@np.array([.3,.59,.11])); q_=q_/lu*(1+.6*(lu-1)); q_=np.clip(q_,.75,1.35)
        g[800:rc]*=1+(q_-1)*np.linspace(0,1,rc-800)[:,None,None]**.7
    base=np.median(g[rc-14:rc],0); 
    if ant is not None and ant[1]==rc: base=ant[0]*.6+base*.4                                                # quita el parpadeo entre fotogramas
    ant=(base,rc)
    piel=(base[:,0]-base[:,2]>14)&(np.arange(FW)>330)&(np.arange(FW)<640); idx=np.where(piel)[0]; limpio=base.copy()
    if len(idx)>6:
        l,r=idx.min()-6,idx.max()+7; w=np.linspace(0,1,r-l)[:,None]; limpio[l:r]=base[l-6:l].mean(0)*(1-w)+base[r:r+6].mean(0)*w
    nv=[cv2.GaussianBlur(limpio[None],(0,0),sigmaX=s_,sigmaY=.1,borderType=cv2.BORDER_REPLICATE)[0] for s_ in (2,8,22,50)]
    n=EXT-rc; dy=np.arange(n,dtype=np.float32); q=np.interp(dy,[0,40,130,300],[0,1,2,3]); i0=np.minimum(q.astype(int),2); fr=(q-i0)[:,None,None]; nv=np.stack(nv)
    c0=470.; xs=c0+(np.arange(FW)-c0)[None]*(1+dy[:,None]/1500); dentro=np.where(am>240)[0]; izq=(dentro.min()+22) if len(dentro) else 0; X=xs.clip(izq,FW-1).astype(int)
    z=nv[i0][np.arange(n)[:,None],X]*(1-fr)+nv[i0+1][np.arange(n)[:,None],X]*fr
    z=z*(1+TL[rc:]*np.minimum(dy/90,1)[:,None])[...,None]
    if len(idx)>6:                                                                                            # el pico del polo se cierra
        cc=(idx.min()+idx.max())/2; w0=(idx.max()-idx.min())/2; ww=w0-.55*dy
        e=np.clip((ww[:,None]+1.5-np.abs(np.arange(FW)[None]-cc))/3,0,1)*(ww>1)[:,None]; uu=np.clip((np.arange(FW)[None]-cc)/np.maximum(ww,1)[:,None],-1,1); piel_=base[(cc+uu*w0).clip(0,FW-1).astype(int)]; z=z*(1-e[...,None])+piel_*e[...,None]
    J=44 if rc>800 else 14; k=np.clip(np.arange(J)/J,0,1)[:,None,None]; k=k*k*(3-2*k); g[rc-J:rc]=g[rc-J:rc]*(1-k)+z[:1]*k; g[rc:]=z
    r0=838 if rc>800 else rc; dd=np.arange(EXT-r0)[:,None]*.34; xi=(np.arange(FW)[None]+dd*(np.arange(FW)[None]<360)).clip(0,FW-1).astype(int); m[r0:]=am[xi]; m[r0:,:360]=np.maximum(m[r0:,:360],am[None,:360])
    return g,m
AL=json.load(open(P+'alinea.json')); CONG={}
def ref(nom):
    # chaqueta limpia (con la tela recuperada) del fotograma de referencia
    global ant
    if nom not in CONG:
        n=AL[nom]['ref']; ant=None
        CONG[nom]=cuerpo(next(lee(M+'fig.mkv',n,1,'rgb24',FW,FH,3)),next(lee(M+'alfa.mkv',n,1,'gray',FW,FH,1)),next(lee(SRC,n,1,'rgb24',FW,R1-R0,3,f'crop={FW}:{R1-R0}:0:{Y0+R0}')),884); ant=None
    return CONG[nom]
def prestada(f,al,nom,k,r0,tr):
    G,MM=ref(nom); W_=np.array(AL[nom]['W'][str(k)],np.float32).reshape(2,3); fl=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP
    G=cv2.warpAffine(G,W_,(FW,EXT),flags=fl,borderMode=cv2.BORDER_REPLICATE); MM=cv2.warpAffine(MM,W_,(FW,EXT),flags=fl,borderMode=cv2.BORDER_REPLICATE)
    b=(al[r0:r0+tr]>250)&(MM[r0:r0+tr]>250); q_=(f[r0:r0+tr][b].mean(0)+2)/(G[r0:r0+tr][b].mean(0)+2); G=G*np.clip(q_,.9,1.12)
    w=np.clip((np.arange(FH)-r0)/tr,0,1); w=(w*w*(3-2*w)); g=G.copy(); m=MM.copy(); g[:FH]=f*(1-w)[:,None,None]+G[:FH]*w[:,None,None]; m[:FH]=al*(1-w)[:,None]+MM[:FH]*w[:,None]; return g,m
x=np.arange(256)/255.; gan=np.array(d.get('gana',[1.27,1.22,1.17]))
LUT=np.stack([np.clip(255*(np.clip(x*g_,0,1.6)/(1+.16*np.clip(x*g_,0,1.6)**3))**.94,0,255) for g_ in gan],1).astype(np.float32)
gy=d.get('gy',1470); grad=np.ones((H,1,1),np.float32); t_=np.linspace(0,1,H-gy); grad[gy:,0,0]=1-.72*(t_*t_*(3-2*t_))
grano=[rng.normal(0,2.2,(H,W,1)).astype(np.float32) for _ in range(6)]
def mat(s,X,Y,rot,cx,cy):
    c,si=math.cos(rot)*s,math.sin(rot)*s; return np.array([[c,-si,X-c*cx+si*cy],[si,c,Y-si*cx-c*cy]],np.float32)
enc=None if fotos else subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','12','-pix_fmt','yuv420p','-threads','2',out],stdin=subprocess.PIPE)
quiero=None if fotos is None else {round(t*FPS)-a for t in fotos}; f0=1.8*2*math.pi; ub=None; hechos=0
for i in range(N):
    try: f=next(F); al=next(A); src=next(S)
    except StopIteration: print('fin de la figura en',i); break
    try: ub=next(B)
    except StopIteration: pass
    if quiero is not None and i not in quiero: continue
    T=(a+i)/FPS; v=i/max(N-1,1); e=v*v*(3-2*v); s=d['s0']+(d['s1']-d['s0'])*e; yt=d['y0']+(d['y1']-d['y0'])*e; X=W/2+d['x0']+(d['x1']-d['x0'])*e
    k_=a+i
    if k_<85: g,m=prestada(f,al,'ini',k_,715,45)
    elif k_>981: g,m=prestada(f,al,'fin',k_,640,50)
    else: g,m=cuerpo(f,al,src,884)
    gi=g.clip(0,255).astype(np.uint8); g=np.stack([LUT[gi[...,c],c] for c in range(3)],-1)
    # paso al caminar: el móvil va en la mano, así que se mueve sobre todo el parque
    hx=4*math.sin(f0/2*T)+2.5*math.sin(1.7*T); hy=5*math.sin(f0*T)+2*math.sin(f0/2*T+.7); hr=math.radians(.30*math.sin(f0/2*T+.4))
    K=mat(s,X+hx,yt+(520-95)*s+hy,hr,540,520); fi=cv2.warpAffine(g,K,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); q=cv2.warpAffine(m,K,(W,H),flags=cv2.INTER_LINEAR)/255
    fi=(fi+.55*(fi-cv2.GaussianBlur(fi,(0,0),2.0))).clip(0,255)
    bx=9*math.sin(f0/2*T+3.4)+4*math.sin(1.1*T); by=12*math.sin(f0*T+2.8)+3*math.sin(f0/2*T+1); br=math.radians(.42*math.sin(f0/2*T+3))
    bg=cv2.warpAffine(ub.astype(np.float32),mat(1.06,W/2+bx,H/2+by,br,W/2,H/2),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT); bg=cv2.GaussianBlur(bg,(0,0),d.get('blur',3.4))
    q=np.clip((q-.06)/.90,0,1); lz=cv2.resize(cv2.GaussianBlur(cv2.resize(bg,(135,240),interpolation=cv2.INTER_AREA),(0,0),5),(W,H)); bor=cv2.resize(cv2.GaussianBlur(cv2.resize(1-q,(270,480),interpolation=cv2.INTER_AREA),(0,0),4),(W,H))
    fi=255-(255-fi)*(255-lz*(bor*d.get('luz',.42))[...,None])/255
    o=((fi*q[...,None]+bg*(1-q[...,None]))*grad+grano[i%6]).clip(0,255).astype(np.uint8); hechos+=1
    if fotos: cv2.imwrite(P+out.replace('.mp4',f'_{T:.2f}.jpg'),o[...,::-1],[cv2.IMWRITE_JPEG_QUALITY,93])
    else: enc.stdin.write(o.tobytes())
if enc: enc.stdin.close(); enc.wait()
print('plano',sys.argv[2],'hecho',hechos)
