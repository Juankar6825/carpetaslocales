import onnxruntime as ort, numpy as np, subprocess, sys, time
F=sys.argv[1]  # el vídeo de Juankar (no está en el repositorio, que es público)
D=sys.argv[2].rstrip('/')+'/'  # carpeta de trabajo, con rvm_r50.onnx dentro
t0,n,out=float(sys.argv[3]),int(sys.argv[4]),sys.argv[5]
W,H,Y=1080,960,280
o=ort.SessionOptions(); o.intra_op_num_threads=int(sys.argv[6]) if len(sys.argv)>6 else 4
s=ort.InferenceSession(D+'rvm_r50.onnx',o,providers=['CPUExecutionProvider'])
p=subprocess.Popen(['ffmpeg','-loglevel','error','-ss',str(t0),'-i',F,'-frames:v',str(n),'-vf',f'crop={W}:{H}:0:{Y}','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
r=[np.zeros((1,1,1,1),np.float32)]*4; dr=np.array([.4],np.float32); T=time.time(); A=[];FG=[]
for i in range(n):
    b=p.stdout.read(W*H*3)
    if len(b)<W*H*3: break
    x=np.frombuffer(b,np.uint8).reshape(H,W,3)
    inp=(x.astype(np.float32)/255).transpose(2,0,1)[None]
    f,a,*r=s.run(None,{'src':inp,'r1i':r[0],'r2i':r[1],'r3i':r[2],'r4i':r[3],'downsample_ratio':dr})
    A.append((a[0,0]*255+.5).astype(np.uint8)); FG.append((f[0].transpose(1,2,0).clip(0,1)*255+.5).astype(np.uint8))
np.savez(D+out,a=np.stack(A),f=np.stack(FG)); print(len(A),'fotogramas en',round(time.time()-T,1),'s')
