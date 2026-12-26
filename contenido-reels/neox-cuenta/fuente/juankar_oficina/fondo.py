# movimiento de cámara lento sobre la foto del despacho: lo cercano (perfiles, mesa) se desplaza más que la ciudad
import numpy as np, cv2, json, sys, subprocess, math
O='trabajo/oficina/'; cv2.setNumThreads(2); W,H=1080,1920
im=cv2.cvtColor(cv2.imread(O+'of.png'),cv2.COLOR_BGR2RGB); D=np.load(O+'cerca.npy'); IH,IW=im.shape[:2]; k=IW/2000.
D=cv2.GaussianBlur(cv2.dilate(D,np.ones((5,5))),(0,0),3)
# sala acristalada: la cercanía depende solo de la columna, así los perfiles negros y las líneas de luz siguen rectos al moverse
_r0,_r1=int(.28*IH),int(.60*IH); C=np.median(np.load(O+'cerca.npy')[_r0:_r1],axis=0); C=cv2.GaussianBlur(cv2.dilate(C[None].astype(np.float32),np.ones((1,7))),(0,0),4)[0]; DR=np.repeat(C[None],IH,0).astype(np.float32)
X,Y=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(H,dtype=np.float32))
def cuadro(d,v):
    z=d['z']+(d['z1']-d['z'])*v; h=IH/z; w=h*W/H; e=w/W; cx=d['cx']*k; y0=min(IH-h-1,max(0,.532*IH-.455*h)); t=(v-.5)*2; sx=cx-w/2+X*e; sy=y0+Y*e
    dd=cv2.remap(DR if d.get('recto') else D,sx,sy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); f=d['mx']*k*.62*t
    return cv2.remap(im,sx+f*(.22+1.0*dd),sy,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
if __name__=='__main__':
    P=json.load(open(O+'plan.json'))
    for j in map(int,sys.argv[1:]):
        d=P[j]; n=d['b']-d['a']; q=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','25','-i','-','-c:v','libx264','-preset','veryfast','-crf','11','-pix_fmt','yuv420p','-threads','2',O+f"o_{d['n']}.mp4"],stdin=subprocess.PIPE)
        for i in range(n): u=i/(n-1); q.stdin.write(cuadro(d,.5*u+.5*u*u*(3-2*u)).tobytes())
        q.stdin.close(); q.wait(); print(d['n'],n)
