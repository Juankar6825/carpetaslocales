# planos de apoyo: sin cara. Mismo oscurecido suave abajo que en los planos hablados
import numpy as np, cv2, subprocess, math, sys
P='trabajo/'; W,H=1080,1920; cv2.setNumThreads(1)
def fr(f,a,n):
    q=subprocess.run(['ffmpeg','-loglevel','error','-i',P+f,'-vf',f"select='between(n,{a},{a+n-1})'",'-fps_mode','passthrough','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout; return np.frombuffer(q,np.uint8).reshape(-1,H,W,3)
gr=np.ones((H,1,1),np.float32); t=np.linspace(0,1,H-1420); gr[1420:,0,0]=1-.5*(t*t*(3-2*t))
def saca(n,out,fuente,s0,s1,ax,ay,sway=0.,baja=0.):
    e=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','25','-i','-','-c:v','libx264','-preset','veryfast','-crf','12','-pix_fmt','yuv420p','-threads','1',P+out],stdin=subprocess.PIPE)
    for i in range(n):
        u=i/max(n-1,1); s=s0+(s1-s0)*(u*u*(3-2*u)*.5+u*.5); im=fuente[min(i,len(fuente)-1)].astype(np.float32); dx=sway*math.sin(i/25*4.1); dy=sway*.7*math.sin(i/25*5.3+1)
        K=np.array([[s,0,ax*(1-s)+dx],[0,s,ay*(1-s)+dy+baja]],np.float32); o=cv2.warpAffine(im,K,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)*gr; e.stdin.write(o.clip(0,255).astype(np.uint8).tobytes())
    e.stdin.close(); e.wait(); print(out,n)
k=sys.argv[1]
if k=='1': saca(38,'s1a.mp4',fr('a1.mp4',4,1),1.03,1.13,540,900,2.); saca(58,'s1b.mp4',fr('a1.mp4',30,58),1.035,1.06,540,1100,0.,30.)
if k=='2': saca(96,'s2.mp4',fr('a2.mp4',0,96),1.14,1.18,1020,1500)
if k=='3': saca(95,'s3.mp4',fr('a3.mp4',0,95),1.02,1.07,540,1000)
