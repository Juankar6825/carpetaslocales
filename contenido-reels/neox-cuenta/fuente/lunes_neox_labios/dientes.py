# Saca los dientes de la foto como piezas sueltas (arriba y abajo) a x8, con borde suave
import numpy as np
from PIL import Image,ImageDraw
from scipy.ndimage import gaussian_filter as G,distance_transform_edt as EDT
from puntos import *
x0,y0,x1,y1=138,156,206,194; Z=8
im=Image.open('cara_x4.png').convert('RGB').crop((x0*4,y0*4,x1*4,y1*4)).resize(((x1-x0)*Z,(y1-y0)*Z),Image.LANCZOS); a=np.asarray(im).astype('f4')
yy=y0+(np.arange(a.shape[0])+.5)/Z
def pieza(P,yt,dark,ext):
    m=Image.new('L',(im.width*2,im.height*2)); ImageDraw.Draw(m).polygon([((x-x0)*Z*2,(y-y0)*Z*2) for x,y in P],fill=255); m=np.asarray(m.resize(im.size,Image.BOX)).astype('f4')/255
    c=a.copy(); 
    if ext>0:   # prolonga el diente hacia arriba, por debajo del labio
        r=int((yt-y0)*Z); base=c[r:r+4].mean(0); k=yy<yt; c[k]=base[None]*np.clip(1-(yt-yy[k])/ext,.35,1)[:,None,None]
    else:
        r=int((yt-y0)*Z); base=c[r-4:r].mean(0); k=yy>yt; c[k]=base[None]*np.clip(1-(yy[k]-yt)/4,.5,1)[:,None,None]
    i=EDT(m<.98,return_distances=False,return_indices=True); c=c[i[0],i[1]]; al=G(m,1.6)
    return np.dstack([np.clip(c*dark,0,255),al*255]).astype('u1')
up=pieza(TEETH_UP,166.9,1.0,4.5); lo=pieza(TEETH_LO,173.9,.82,-1)
Image.fromarray(np.vstack([up,lo])).save('dientes.png')
