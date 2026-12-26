# mapa de cercanía del despacho (0 = la ciudad, 1 = lo más próximo), por trozos cuadrados que se solapan
import onnxruntime as ort, numpy as np, cv2
O='trabajo/oficina/'; s=ort.InferenceSession('trabajo/prof/da2s.onnx',providers=['CPUExecutionProvider']); n=s.get_inputs()[0].name
im=cv2.cvtColor(cv2.imread(O+'of.png'),cv2.COLOR_BGR2RGB); H,W=im.shape[:2]
def dep(x):
    y=cv2.resize(x,(518,518),interpolation=cv2.INTER_AREA).astype(np.float32)/255; y=(y-np.array([.485,.456,.406],np.float32))/np.array([.229,.224,.225],np.float32)
    return cv2.resize(s.run(None,{n:y.transpose(2,0,1)[None]})[0][0],(x.shape[1],x.shape[0]),interpolation=cv2.INTER_CUBIC)
G=dep(im); G=(G-G.min())/(G.max()-G.min())                         # visión de conjunto, para casar los trozos
A=np.zeros((H,W),np.float32); C=np.zeros((H,W),np.float32); xs=np.linspace(0,W-H,5).astype(int); r=np.clip(np.minimum(np.arange(H),np.arange(H)[::-1])/300,.02,1)[None]
for x in xs:
    d=dep(im[:,x:x+H]); g=G[:,x:x+H]; M=np.stack([d.ravel()[::97],np.ones(d.size)[::97]],1); k=np.linalg.lstsq(M,g.ravel()[::97],rcond=None)[0]; A[:,x:x+H]+=(d*k[0]+k[1])*r; C[:,x:x+H]+=r
D=A/C
def guia(I,p,rad,eps):
    b=lambda z:cv2.blur(z,(2*rad+1,2*rad+1)); mi,mp=b(I),b(p); a=(b(I*p)-mi*mp)/(b(I*I)-mi*mi+eps); return b(a)*I+b(mp-a*mi)
D=guia(cv2.cvtColor(im,cv2.COLOR_RGB2GRAY).astype(np.float32)/255,D,10,1e-3); lo,hi=np.percentile(D,3),np.percentile(D,99); D=np.clip((D-lo)/(hi-lo),0,1); np.save(O+'cerca.npy',D.astype(np.float32)); cv2.imwrite(O+'cerca.jpg',cv2.resize((D*255).astype(np.uint8),(1600,int(1600*H/W))))
