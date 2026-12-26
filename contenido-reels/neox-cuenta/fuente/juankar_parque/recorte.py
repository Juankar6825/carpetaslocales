# Uso: python3 recorte.py <vídeo> <carpeta con rvm_r50.onnx> <a> <b> <parte>
# Recorta los fotogramas [a,b) con calentamiento; guarda alfa_<parte>.mkv y fig_<parte>.mkv. El vídeo no está en el repositorio, que es público.
import onnxruntime as ort, numpy as np, subprocess, sys, time
F=sys.argv[1]
D=sys.argv[2].rstrip('/')+'/'; W,H,Y=1080,960,280
a,b=int(sys.argv[3]),int(sys.argv[4]); k=sys.argv[5]; w=min(a,12)
o=ort.SessionOptions(); o.intra_op_num_threads=1
s=ort.InferenceSession(D+'rvm_r50.onnx',o,providers=['CPUExecutionProvider'])
p=subprocess.Popen(['ffmpeg','-loglevel','error','-i',F,'-vf',f"select='between(n,{a-w},{b-1})',crop={W}:{H}:0:{Y}",'-fps_mode','passthrough','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
def sal(n,pf,c): return subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt',pf,'-s',f'{W}x{H}','-r','25','-i','-']+c+[D+n],stdin=subprocess.PIPE)
al=sal(f'alfa_{k}.mkv','gray',['-c:v','ffv1']); fg=sal(f'fig_{k}.mkv','rgb24',['-c:v','libx264rgb','-preset','ultrafast','-crf','6'])
r=[np.zeros((1,1,1,1),np.float32)]*4; dr=np.array([.4],np.float32); T=time.time(); n=0
for i in range(a-w,b):
    q=p.stdout.read(W*H*3)
    if len(q)<W*H*3: break
    x=(np.frombuffer(q,np.uint8).reshape(H,W,3).astype(np.float32)/255).transpose(2,0,1)[None]
    f,m,*r=s.run(None,{'src':x,'r1i':r[0],'r2i':r[1],'r3i':r[2],'r4i':r[3],'downsample_ratio':dr})
    if i>=a:
        al.stdin.write((m[0,0]*255+.5).astype(np.uint8).tobytes()); fg.stdin.write((f[0].transpose(1,2,0).clip(0,1)*255+.5).astype(np.uint8).tobytes()); n+=1
for z in (al,fg): z.stdin.close(); z.wait()
print(k,n,'fotogramas',round(time.time()-T),'s',flush=True)
