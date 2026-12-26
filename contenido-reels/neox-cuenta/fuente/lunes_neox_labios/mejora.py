# Superresolución clásica x4 (variación total + desenfoque estimado). Nada de redes neuronales.
import sys,numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as G
from concurrent.futures import ProcessPoolExecutor
S=4; SIG=float(sys.argv[1]); LAM=float(sys.argv[2]); IT=int(sys.argv[3]); OUT=sys.argv[4]
im=Image.open('foto.png').convert('RGB'); W,H=im.size
rgb=np.asarray(im).astype('f4')/255
Y=rgb@np.array([.299,.587,.114],'f4')
def solve(a):
    y,=a; h,w=y.shape
    x=np.asarray(Image.fromarray(y).resize((w*S,h*S),Image.LANCZOS)).astype('f4'); v=x.copy(); t=1.; eps=.012
    step=1/(1.05+8*LAM/eps)
    for i in range(IT):
        r=G(v,SIG*S,mode='nearest').reshape(h,S,w,S).mean((1,3))-y
        g=G(np.repeat(np.repeat(r,S,0),S,1),SIG*S,mode='nearest')
        dx=np.diff(v,axis=1,append=v[:,-1:]); dy=np.diff(v,axis=0,append=v[-1:]); n=np.sqrt(dx*dx+dy*dy+eps*eps); dx/=n; dy/=n
        div=dx.copy(); div[:,1:]-=dx[:,:-1]; div+=dy; div[1:]-=dy[:-1]
        nx=v-step*(g-LAM*div); tn=(1+np.sqrt(1+4*t*t))/2; v=nx+(t-1)/tn*(nx-x); x=nx; t=tn
    return x
if __name__=='__main__':
    P=16; Hc=348; rows=np.linspace(0,Hc,5).astype(int); jobs=[]
    for a,b in zip(rows[:-1],rows[1:]): jobs.append((max(0,a-P),a,b,min(H,b+P)))
    with ProcessPoolExecutor(4) as ex: R=list(ex.map(solve,[(Y[p:q],) for p,a,b,q in jobs]))
    y=np.concatenate([r[(a-p)*S:(b-p)*S] for r,(p,a,b,q) in zip(R,jobs)],0)
    # color: croma interpolada + luminancia nueva
    big=np.stack([np.asarray(Image.fromarray(rgb[:Hc,:,c]).resize((W*S,Hc*S),Image.BICUBIC)) for c in range(3)],-1)
    yb=big@np.array([.299,.587,.114],'f4'); out=np.clip(big+(y-yb)[...,None],0,1)
    np.save(OUT+'.npy',out.astype('f4')); Image.fromarray((out*255+.5).astype('u1')).save(OUT+'.png')
