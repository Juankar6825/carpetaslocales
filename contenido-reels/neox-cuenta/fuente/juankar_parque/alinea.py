# mide cómo se mueve el cuerpo respecto a un fotograma limpio, para reutilizar su chaqueta donde el original llevaba carteles pegados
import numpy as np, cv2, subprocess, json
M='trabajo/mate/'; P='trabajo/'; FW,FH=1080,960
def lee(f,ini,n,pf,ch):
    q=subprocess.run(['ffmpeg','-loglevel','error','-ss',f'{max(ini/25-.002,0):.4f}','-i',f,'-frames:v',str(n),'-fps_mode','passthrough','-f','rawvideo','-pix_fmt',pf,'-'],capture_output=True).stdout
    return np.frombuffer(q,np.uint8).reshape((-1,FH,FW)+((ch,) if ch>1 else ()))
res={}
for nom,a,b,ref,r0,r1 in (('ini',0,86,85,590,765),('fin',981,1066,981,540,690)):
    F=lee(M+'fig.mkv',a,b-a,'rgb24',3); A=lee(M+'alfa.mkv',a,b-a,'gray',1)
    def prep(i):
        g=cv2.cvtColor(F[i][r0:r1],cv2.COLOR_RGB2GRAY).astype(np.float32); g=g-cv2.GaussianBlur(g,(0,0),18); return cv2.GaussianBlur(g,(0,0),1.6)
    R=prep(ref-a); orden=range(ref-a,-1,-1) if nom=='ini' else range(0,b-a); W=np.eye(2,3,dtype=np.float32); sal={}; cc=[]
    for i in orden:
        m=(A[i][r0:r1]>250).astype(np.uint8)*255; m[:,360:600]=0                      # el cuello no cuenta: se mueve con la cabeza
        try: c,W=cv2.findTransformECC(prep(i),R,W.copy(),cv2.MOTION_EUCLIDEAN,(cv2.TERM_CRITERIA_EPS|cv2.TERM_CRITERIA_COUNT,80,1e-5),m,5)
        except cv2.error as e: c=-1
        # a coordenadas de la figura entera
        T=W.copy(); T[0,2]+=-T[0,1]*r0; T[1,2]+=r0-T[1,1]*r0; sal[a+i]=T.copy(); cc.append(c)
    k=sorted(sal); V=np.array([sal[j].ravel() for j in k]); V2=V.copy(); n=len(k)
    for j in range(n): x=np.arange(max(0,j-3),min(n,j+4)); w=np.exp(-((x-j)/1.6)**2); V2[j]=(V[x]*w[:,None]).sum(0)/w.sum()
    V2[-1 if nom=='ini' else 0]=np.eye(2,3).ravel(); res[nom]={'ref':ref,'W':{str(j):V2[t].tolist() for t,j in enumerate(k)}}
    print(nom,'corr min/med',round(min(cc),3),round(float(np.median(cc)),3),'desplaz max',np.abs(V2[:,2]).max().round(1),np.abs(V2[:,5]).max().round(1),'giro max',np.degrees(np.abs(V2[:,3]).max()).round(2))
json.dump(res,open(P+'alinea.json','w'))
