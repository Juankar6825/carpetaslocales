# Construye el "títere" de NEOX a partir de una sola foto: malla, bocas (visemas), párpados, cejas, profundidad y recortes.
# Todo es geometría: malla triangular + deformación biarmónica. No usa ninguna red neuronal.
import numpy as np,json,base64,sys,time
from PIL import Image,ImageDraw
from scipy.spatial import Delaunay
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import splu
from scipy.ndimage import gaussian_filter as G,distance_transform_edt as EDT
from puntos import *
T0=time.time(); W,Hc,Z=337,348,4; NL=41
A=lambda P:np.array([p[:2] for p in P],float)
def dentro(P,x,y):
    P=np.asarray(P,float); r=np.zeros(np.shape(x),bool); j=len(P)-1
    for i in range(len(P)):
        (xi,yi),(xj,yj)=P[i],P[j]; c=((yi>y)!=(yj>y)); 
        with np.errstate(divide='ignore',invalid='ignore'): r^=c&(x<(xj-xi)*(y-yi)/(yj-yi)+xi)
        j=i
    return r
def dseg(P,x,y,cerrado=False):
    P=np.asarray(P,float); Q=np.vstack([P,P[:1]]) if cerrado else P; d=np.full(np.shape(x),1e9)
    for a,b in zip(Q[:-1],Q[1:]):
        v=b-a; t=np.clip(((x-a[0])*v[0]+(y-a[1])*v[1])/(v@v+1e-12),0,1); d=np.minimum(d,np.hypot(x-a[0]-t*v[0],y-a[1]-t*v[1]))
    return d
# ---------- vértices ----------
V=[]; idx={}
def add(n,P):
    P=np.asarray(P,float); idx[n]=np.arange(sum(map(len,V)),sum(map(len,V))+len(P)); V.append(P)
ui,li,uo,lo=curva(UI,NL),curva(LI,NL),curva(UO,NL),curva(LO,NL)
boca=np.vstack([ui,li[::-1][1:-1]])
add('ui',ui); add('li_',li[1:-1]); idx['li']=np.r_[idx['ui'][0],idx['li_'],idx['ui'][-1]]
add('uo',uo); add('lo',lo)
for k in(.35,.7): add(f'um{k}',(ui*(1-k)+uo*k)[2:-2])
for k in(.25,.5,.75): add(f'lm{k}',(li*(1-k)+lo*k)[2:-2])
for k in(1.8,3.8): add(f'ur{k}',uo[1:-1]-[0,k]); add(f'lr{k}',lo[2:-2]+[0,k])
add('chin',A(CHIN)); add('jr',A(JAW_R)); add('jl',A(JAW_L))
for n,P in(('elu',EYE_L_UP),('eru',EYE_R_UP)): add(n,curva(P,25))
for n,P in(('ell',EYE_L_LO),('erl',EYE_R_LO)): add(n,curva(P,25)[1:-1])
for n in('elu','eru'):
    for k in(1.1,2.3): add(n+str(k),V[[*idx].index(n)-1 if False else 0][:0].reshape(0,2))
add('cl',curva(CEJA_I,13)); add('cr',curva(CEJA_D,11)); add('bl',curva(BROW_L,13)); add('br',curva(BROW_R,11))
cur=np.vstack(V)
cajas=[((138,149,207,196),1.9,1.25),((134,103,169,130),1.35,.8),((179,102,213,130),1.35,.8),((86,22,222,232),3.2,1.7),((0,0,W,Hc),9,5)]
pts=[cur]
for q,(b,s,dm) in enumerate(cajas):
    x,y=np.meshgrid(np.arange(b[0],b[2]+.01,s),np.arange(b[1],b[3]+.01,s)); y=y.copy(); y[:,1::2]+=s*.5; x,y=x.ravel(),y.ravel(); y=np.minimum(y,b[3])
    k=np.ones(len(x),bool)
    for (c,_,_) in cajas[:q]: k&=~((x>c[0]-s*.3)&(x<c[2]+s*.3)&(y>c[1]-s*.3)&(y<c[3]+s*.3))
    x,y=x[k],y[k]
    if q==0: k=~dentro(boca,x,y)&(dseg(boca,x,y,True)>.9); x,y=x[k],y[k]
    dd=np.min(np.hypot(x[:,None]-cur[None,:,0],y[:,None]-cur[None,:,1]),1); k=dd>dm; pts.append(np.stack([x[k],y[k]],-1))
borde=[(x,y) for x in np.linspace(0,W,38) for y in(0,Hc)]+[(x,y) for y in np.linspace(0,Hc,40)[1:-1] for x in(0,W)]
P=np.vstack(pts+[np.array(borde)]); P,ui_=np.unique(np.round(P,3),axis=0,return_index=True) if False else (P,None)
# quita duplicados del borde sin tocar los índices de los puntos con nombre
n0=len(cur); _,first=np.unique(np.round(P,2),axis=0,return_index=True); keep=np.zeros(len(P),bool); keep[first]=True; keep[:n0]=True
P=P[keep]; N=len(P); X,Y=P.T
tri=Delaunay(P,qhull_options='QJ').simplices
c=P[tri].mean(1); ar=.5*np.abs(np.cross(P[tri[:,1]]-P[tri[:,0]],P[tri[:,2]]-P[tri[:,0]])) if False else .5*np.abs((P[tri[:,1],0]-P[tri[:,0],0])*(P[tri[:,2],1]-P[tri[:,0],1])-(P[tri[:,2],0]-P[tri[:,0],0])*(P[tri[:,1],1]-P[tri[:,0],1]))
tri=tri[~dentro(boca,c[:,0],c[:,1])&(ar>1e-4)]
print('vértices',N,'triángulos',len(tri))
# ---------- laplaciano cotangente y solución biarmónica ----------
I,J,K=[],[],[]; M=np.zeros(N)
p=P[tri]
for a in range(3):
    i,j,k=tri[:,a],tri[:,(a+1)%3],tri[:,(a+2)%3]; u,v=P[i]-P[k],P[j]-P[k]
    cr=np.abs(u[:,0]*v[:,1]-u[:,1]*v[:,0])+1e-9; w=.5*np.clip((u*v).sum(1)/cr,-5,20); I+=[i,j,i,j]; J+=[j,i,i,j]; K+=[-w,-w,w,w]
    np.add.at(M,i,cr/6)
L=coo_matrix((np.concatenate(K),(np.concatenate(I),np.concatenate(J))),shape=(N,N)).tocsr(); Q=(L@diags(1/np.maximum(M,1e-3))@L).tocsc()
def resuelve(C):
    ci=np.array(sorted(C)); cv=np.array([C[i] for i in ci]); f=np.ones(N,bool); f[ci]=False; fi=np.where(f)[0]
    U=np.zeros((N,2)); U[ci]=cv; lu=splu(Q[fi][:,fi]+diags(np.full(len(fi),1e-9)).tocsc()); U[fi]=lu.solve(-(Q[fi][:,ci]@cv)); return U
headP=curva(HEAD+HEAD[:1],400); bustP=np.array(BUST,float)
dh=dseg(headP,X,Y,True)*np.where(dentro(headP,X,Y),1,-1)      # + dentro de la cabeza
mic=dentro(MIC,X,Y)|(dseg(MIC,X,Y,True)<5)
fijoB=(Y<147)|(X<104)|(X>216)|(Y>229)|mic|(dh<-13)|((Y<152.5)&(X>157)&(X<191))
cue=[(163,226.5),(157,226),(148,221),(138,215),(128,208),(119,200),(113,190)]
fijoB|=(dseg(curva(cue,60),X,Y)<1.6)
# ---------- visemas ----------
def sx(C): return np.clip((C[:,0]-CL[0])/(CR[0]-CL[0]),0,1)
pl=lambda s:1-np.abs(2*s-1)**3.2
q=lambda s:np.sin(np.pi*s)**.62
def visema(dx=(0,0),dy=(0,0),J=(0,0),up=0,low=None,uoy=None,loy=None,expl=None):
    """dx,dy: comisuras; J: mandíbula; up: labio de arriba; low: labio de abajo. expl=(curva,H,arriba,rango,pot,Tu,Tl) fija la forma entera"""
    C={int(i):(0,0) for i in np.where(fijoB)[0]}; D={}
    for n,cu in(('ui',ui),('li',li),('uo',uo),('lo',lo)):
        s=sx(cu); ex=dx[0]*(1-s)+dx[1]*s; ey=dy[0]*(1-s)+dy[1]*s
        if expl:
            cv,H,fu,rg,pw,Tu,Tl=expl; base=(CL[1]+dy[0])*(1-s)+(CR[1]+dy[1])*s+cv*np.sin(np.pi*s)**.9
            r=np.clip((s-rg[0])/(rg[1]-rg[0]),0,1); h=H*np.clip(np.sin(np.pi*r),0,1)**pw; ov=.38*(1-np.clip(h/2.2,0,1))
            tu=.9+(Tu-.9)*np.sin(np.pi*s)**.75; tl=1.1+(Tl-1.1)*np.sin(np.pi*s)**.8
            yy={'ui':base-fu*h+ov,'li':base+(1-fu)*h-ov,'uo':base-fu*h-tu,'lo':base+(1-fu)*h+tl}[n]; D[n]=np.stack([ex,yy-cu[:,1]],-1)
        else:
            lw=J[1] if low is None else low
            v={'ui':ey+up*pl(s),'uo':ey+(up*.8 if uoy is None else uoy)*pl(s),'li':ey+lw*q(s),'lo':ey+(lw if loy is None else loy)*q(s)}[n]
            D[n]=np.stack([ex+J[0]*q(s)*(n in('li','lo')),v],-1)
    for n in('uo','lo','ui','li'):
        for i,d in zip(idx[n],D[n]): C[int(i)]=tuple(d)
    e=.5*(D['ui'][0]+D['li'][0]); C[int(idx['ui'][0])]=tuple(e); e=.5*(D['ui'][-1]+D['li'][-1]); C[int(idx['ui'][-1])]=tuple(e)
    for i in idx['chin']: C[int(i)]=(J[0],J[1])
    for n,PP in(('jr',JAW_R),('jl',JAW_L)):
        for i,pp in zip(idx[n],PP): C[int(i)]=(J[0]*pp[2],J[1]*pp[2])
    U=resuelve(C); return U
VIS={
 'M':dict(dx=(1.6,-1.5),dy=(.7,.6),J=(0,-1.5),expl=(4.2,0,.5,(0,1),1,6.7,7.7)),
 'A':dict(dx=(2.8,-2.6),dy=(1.7,1.6),J=(-.5,5.2),up=-.6),
 'E':dict(dx=(.4,-.4),dy=(.3,.3),J=(-.2,2.2),up=-.3),
 'I':dict(dx=(-.9,.8),dy=(-.3,-.3),J=(0,-1.0),up=-.2,low=-1.7,loy=-1.3),
 'O':dict(dx=(7.6,-6.8),dy=(1.6,1.6),J=(-.4,3.2),expl=(3.2,9.2,.42,(.1,.9),.78,6.6,8.0)),
 'U':dict(dx=(10.2,-9.2),dy=(2.0,2.0),J=(-.2,.6),expl=(2.4,4.2,.45,(.18,.82),.8,7.2,8.4)),
 'F':dict(dx=(.8,-.8),dy=(.4,.4),J=(0,-.4),up=-.5,low=-4.9,loy=-3.0),
 'S':dict(dx=(-.4,.4),dy=(0,0),J=(0,-1.3),up=-.1,low=-2.4,loy=-1.9),
 'L':dict(dx=(.6,-.6),dy=(.2,.2),J=(0,.6),up=-.2),
 'K':dict(dx=(.9,-.9),dy=(.4,.4),J=(-.1,1.5),up=0),
 'SERIO':dict(dx=(2.6,-2.4),dy=(2.3,2.1),J=(0,0),up=.5,low=-.4,loy=-.4)}
U={k:visema(**v) for k,v in VIS.items()}; JAW={k:v['J'] for k,v in VIS.items()}
# ---------- ojos y cejas ----------
def ojo(up,lo_,cej,cx,cy,rx=24,ry=17):
    C={int(i):(0,0) for i in np.where(((X-cx)/rx)**2+((Y-cy)/ry)**2>1)[0]}
    a=P[idx[up]]; b=np.vstack([a[:1],P[idx[lo_]],a[-1:]])
    ya=lambda x:np.interp(x,a[:,0],a[:,1]); yb=lambda x:np.interp(x,b[:,0],b[:,1])
    for i,(x,y) in zip(idx[up],a): C[int(i)]=(0,max(0,yb(x)-.35-.12-y))
    for i in idx[lo_]: C[int(i)]=(0,-.35)
    k=np.where((X>a[0,0])&(X<a[-1,0])&(Y>ya(X)+.05)&(Y<yb(X)-.05))[0]     # el globo del ojo se comprime sin plegarse
    for i in k: t=(Y[i]-ya(X[i]))/(yb(X[i])-ya(X[i])+1e-6); C[int(i)]=(0,yb(X[i])-.35-.12*(1-t)-Y[i])
    for i in idx[cej]: C[int(i)]=(0,.35)
    for i in idx['cl' if cej=='bl' else 'cr']: C[int(i)]=(0,.8)
    return resuelve(C)
U['PARP_I']=ojo('elu','ell','bl',151,117); U['PARP_D']=ojo('eru','erl','br',195.6,117,21,17)
def cejas(fl,fr,ojosk):
    C={int(i):(0,0) for i in np.where((Y<56)|(Y>123)|(X<110)|(X>215)|((np.abs(X-175)<6)&(Y>116)))[0]}
    for n,f in(('bl',fl),('br',fr)):
        for i in idx[n]: C[int(i)]=f(P[i,0])
    for n in('elu','eru'):
        for i in idx[n][3:-3]: C[int(i)]=(0,ojosk)
        for i in(idx[n][0],idx[n][-1]): C[int(i)]=(0,0)
    for n in('ell','erl'):
        for i in idx[n]: C[int(i)]=(0,0)
    return resuelve(C)
def mirada(dx,dy=0):
    C={}
    for (cx,cy),u,l in((IRIS[0],'elu','ell'),(IRIS[1],'eru','erl')):
        for i in np.where(np.hypot(X-cx,(Y-cy))<3.4)[0]: C[int(i)]=(dx,dy)
        for n in(u,l):
            for i in idx[n]: C[int(i)]=(0,0)
    for i in np.where((np.minimum(np.hypot((X-151)/14.5,(Y-117.8)/5),np.hypot((X-195.4)/13.5,(Y-117.6)/5))>1))[0]: C[int(i)]=(0,0)
    return resuelve(C)
U['MIRADA']=mirada(-2.7,.15)
U['CEJAS']=cejas(lambda x:(0,-3.2),lambda x:(0,-3.2),-.5)
U['CENO']=cejas(lambda x:(1.8*np.clip((x-140)/27,0,1),-.6+3.2*np.clip((x-140)/27,0,1)),lambda x:(-1.8*np.clip((205-x)/19,0,1),-.6+3.2*np.clip((205-x)/19,0,1)),.55)
# ---------- cabeza en 3D y pesos ----------
r=1-((X-157)/63)**2-((Y-118)/98)**2; z=56*np.sqrt(np.clip(r,0,None))
z+=15*np.exp(-((X-181)**2/98+(Y-139)**2/210))+3*np.exp(-((X-172)**2/400+(Y-172)**2/90))+4*np.exp(-((X-172)**2/160+(Y-199)**2/90))-3*np.exp(-((X-152)**2/90+(Y-118)**2/30))-3*np.exp(-((X-196)**2/80+(Y-118)**2/30))
z=np.where(X<112,np.minimum(z,14),z)
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
hw=ss(-24,0,dh); cu=ss(8,34,-(Y-226)+0*X)                # se apaga hacia el cuello de la camisa
nk=np.where(Y>176,ss(0,1,1-(Y-176-np.interp(X,[104,120,145,170,200],[-14,2,16,24,4]))/30),1.0); hw*=np.clip(nk,0,1)
dm=dseg(MIC,X,Y,True)*np.where(dentro(MIC,X,Y),-1,1); hw*=ss(1,20,dm); hw[Y>230]=0
bordeL=np.minimum(dseg(ui,X,Y),dseg(li,X,Y)); e=np.clip(bordeL/4,0,1)
# orden de pintado: el labio de arriba al final, para que tape al de abajo cuando se cierran
sup=np.zeros(N,bool); sup[np.r_[idx['ui'],idx['um0.35'],idx['um0.7'],idx['uo'][2:-2]]]=True; k=sup[tri].sum(1)>=2; tri=np.vstack([tri[~k],tri[k]])
names=list(U); D=np.stack([U[n] for n in names]).astype('f4')
b64=lambda a:base64.b64encode(np.ascontiguousarray(a).tobytes()).decode()
json.dump(dict(n=N,W=W,H=Hc,pos=b64(P.astype('f4')),z=b64(z.astype('f4')),hw=b64(hw.astype('f4')),e=b64(e.astype('f4')),tri=b64(tri.astype('u4')),nt=len(tri),names=names,D=b64(D),jaw=JAW,iu=idx['ui'].tolist(),il=idx['li'].tolist()),open('rig.json','w'))
# ---------- recortes como campo de distancia (para el borde de pegatina) ----------
from scipy.spatial import cKDTree
def sdf(Po):
    Q=curva(list(map(tuple,Po))+[tuple(Po[0])],30000); g=2; y,x=np.mgrid[0:Hc*g,0:W*g]; x=(x+.5)/g; y=(y+.5)/g
    m=Image.new('L',(W*8,Hc*8)); ImageDraw.Draw(m).polygon([(a*8,b*8) for a,b in Q[::6]],fill=255); m=np.asarray(m)[2::4,2::4]>0
    d=cKDTree(Q).query(np.stack([x.ravel(),y.ravel()],-1),distance_upper_bound=11)[0].reshape(x.shape); d=np.where(np.isfinite(d),d,11)*np.where(m,1,-1)
    return np.clip(127.5+d*127.5/10,0,255)
b=sdf(BUST); h=sdf(HEAD)
# línea de pestañas (se oscurece al cerrar el ojo)
yy,xx=np.mgrid[0:Hc*2,0:W*2]; xx=(xx+.5)/2; yy=(yy+.5)/2; pest=np.zeros(xx.shape)
for E in(EYE_L_UP,EYE_R_UP):
    c_=curva(E,200); k=(xx>E[0][0]-1)&(xx<E[-1][0]+1)&(yy>105)&(yy<126); d=np.interp(xx[k],c_[:,0],c_[:,1])-yy[k]; fin=np.clip(np.minimum(xx[k]-E[0][0],E[-1][0]-xx[k])/2.5,0,1); pest[k]=np.maximum(pest[k],255*np.exp(-((d-.2)/.55)**2)*fin)
Image.fromarray((np.stack([np.asarray(Image.fromarray(q.astype('f4')).resize((W*4,Hc*4),Image.BICUBIC)) for q in(b,h,pest)],-1).clip(0,255)+.5).astype('u1')).save('recorte.png')
np.savez('/tmp/claude-0/s/496957202046/scratchpad/labios/rigdbg.npz',P=P,tri=tri,z=z,hw=hw,e=e,D=D)
print('listo en %.1fs'%(time.time()-T0),{n:round(float(np.abs(U[n]).max()),1) for n in names})
