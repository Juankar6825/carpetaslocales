# Filtro coherente con los bordes: alisa a lo largo del borde y afila a través de él (Kyprianidis-Kang). Sin IA.
import sys,numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as G, map_coordinates as M, sobel
def lum(a): return a@np.array([.299,.587,.114],'f4')
def tensor(y,s):
    gx=sobel(y,1)/8; gy=sobel(y,0)/8
    a,b,c=G(gx*gx,s),G(gx*gy,s),G(gy*gy,s)
    d=np.sqrt((a-c)**2+4*b*b); l=(a+c+d)/2
    tx,ty=b,l-a   # tangente = perpendicular al gradiente dominante
    tx,ty=l-a,-b
    n=np.sqrt(tx*tx+ty*ty)+1e-9; coh=d/(a+c+1e-5)
    vx,vy=tx/n,ty/n; w=n<1e-7
    return np.where(w,0,vx),np.where(w,1,vy),coh,np.sqrt(l)
def samp(img,yy,xx): return np.stack([M(img[...,c],[yy,xx],order=1,mode='nearest') for c in range(img.shape[-1])],-1)
def lic(img,vx,vy,coh,st):
    h,w=vx.shape; yy,xx=np.mgrid[0:h,0:w].astype('f4'); acc=img.copy(); tot=np.ones((h,w,1),'f4'); L=int(2*st)
    for sg in(1,-1):
        px,py=xx.copy(),yy.copy(); dx,dy=vx*sg,vy*sg
        for k in range(1,L+1):
            px+=dx;py+=dy
            nx=M(vx,[py,px],order=1,mode='nearest'); ny=M(vy,[py,px],order=1,mode='nearest'); s=np.sign(nx*dx+ny*dy); s[s==0]=1; dx,dy=nx*s,ny*s
            q=(np.exp(-k*k/(2*st*st))*np.clip(coh*1.6-.2,0,1))[...,None]; acc+=q*samp(img,py,px); tot+=q
    return acc/tot
def shock(img,vx,vy,mag,r,k):
    h,w=vx.shape; yy,xx=np.mgrid[0:h,0:w].astype('f4'); gx,gy=-vy,vx; y=G(lum(img),1.3)
    p=M(y,[yy+gy*2,xx+gx*2],order=1,mode='nearest'); q=M(y,[yy-gy*2,xx-gx*2],order=1,mode='nearest'); s=p+q-2*y   # segunda derivada a través del borde
    A=samp(img,yy+gy*r,xx+gx*r); B=samp(img,yy-gy*r,xx-gx*r); la,lb=lum(A),lum(B)
    hi=np.where((la>lb)[...,None],A,B); lo=np.where((la>lb)[...,None],B,A)
    t=np.clip(np.abs(s)*k,0,1)[...,None]*np.clip(mag*60-.12,0,1)[...,None]
    return img*(1-t)+t*np.where((s<0)[...,None],np.maximum(hi,img) if False else hi,lo)
def run(im,its,st,r,k):
    x=im
    for i in range(its):
        vx,vy,c,m=tensor(lum(x),2.6); x=lic(x,vx.astype('f4'),vy.astype('f4'),c,st); vx,vy,c,m=tensor(lum(x),2.0); x=shock(x,vx.astype('f4'),vy.astype('f4'),m,r,k)
    return np.clip(x,0,1)
if __name__=='__main__':
    im=Image.open('foto.png').convert('RGB'); W,H=im.size; Hc=348
    u=np.asarray(im.resize((W*4,H*4),Image.LANCZOS)).astype('f4')[:Hc*4]/255
    its,st,r,k=int(sys.argv[1]),float(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4]); y0,y1,x0,x1=0,Hc*4,0,W*4
    if len(sys.argv)>6: y0,y1,x0,x1=map(int,sys.argv[6].split(','))
    o=run(u[y0:y1,x0:x1],its,st,r,k); np.save(sys.argv[5]+'.npy',o.astype('f4')); Image.fromarray((o*255+.5).astype('u1')).save(sys.argv[5]+'.png')
