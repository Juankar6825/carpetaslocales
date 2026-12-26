// Títere de NEOX: mueve la foto con la malla de rig.json. Sin IA: geometría y WebGL.
const f32=s=>new Float32Array(Uint8Array.from(atob(s),c=>c.charCodeAt(0)).buffer),u32=s=>new Uint32Array(Uint8Array.from(atob(s),c=>c.charCodeAt(0)).buffer);
const carga=src=>new Promise((r,j)=>{const i=new Image();i.onload=()=>r(i);i.onerror=()=>j(new Error('no carga '+src));i.src=src});
class Neox{
  static async crea(dir=''){const[cara,rec,di]=await Promise.all(['cara_x4.png','recorte.png','dientes.png'].map(f=>carga(dir+f)));return new Neox(window.RIG,cara,rec,di)}
  constructor(R,cara,rec,di){
    this.R=R;this.di=di;this.pos=f32(R.pos);this.z=f32(R.z);this.hw=f32(R.hw);this.e=f32(R.e);this.D=f32(R.D);this.K={};R.names.forEach((n,i)=>this.K[n]=i);this.out=new Float32Array(R.n*2);
    const cv=this.cv=document.createElement('canvas');cv.width=1080;cv.height=1920;const g=this.g=cv.getContext('webgl',{alpha:true,premultipliedAlpha:true,antialias:true,preserveDrawingBuffer:true});g.getExtension('OES_element_index_uint');
    const prog=(v,f)=>{const p=g.createProgram();[[g.VERTEX_SHADER,v],[g.FRAGMENT_SHADER,f]].forEach(([t,s])=>{const h=g.createShader(t);g.shaderSource(h,s);g.compileShader(h);if(!g.getShaderParameter(h,g.COMPILE_STATUS))throw new Error(g.getShaderInfoLog(h));g.attachShader(p,h)});g.linkProgram(p);return p};
    this.P=prog(`attribute vec2 p,t;attribute float e;uniform mat3 m;varying vec2 u;varying float v;void main(){u=t;v=e;gl_Position=vec4((m*vec3(p,1.)).xy,0.,1.);}`,
`precision highp float;uniform sampler2D T,R;uniform vec2 sz;uniform float modo,borde,aa,corte,som;uniform vec3 cb,luz;uniform float parp;varying vec2 u;varying float v;
void main(){vec2 q=u/sz;vec4 r=texture2D(R,q);vec3 c=mix(texture2D(T,q).rgb,vec3(.10,.055,.04),r.b*parp*.9)*luz;float d=((modo<.5?r.r:r.g)-.5)*20.;
float A=smoothstep(-aa,aa,d-.85),B=smoothstep(-aa,aa,d+borde),f=smoothstep(.0,.2,v);vec3 k=mix(cb,c,A);float al=B*f*(1.-smoothstep(corte-aa,corte+aa,u.y));
if(som>0.){k=vec3(.02,.015,.03);al=B*som*(1.-smoothstep(corte-aa,corte+aa,u.y));}gl_FragColor=vec4(k*al,al);}`);
    this.Q=prog(`attribute vec2 p,t;uniform mat3 m;varying vec2 u;void main(){u=t;gl_Position=vec4((m*vec3(p,1.)).xy,0.,1.);}`,`precision highp float;uniform sampler2D T;uniform vec3 luz;varying vec2 u;void main(){vec4 c=texture2D(T,u);gl_FragColor=vec4(c.rgb*luz,1.);}`);
    const tex=(im,u)=>{const t=g.createTexture();g.activeTexture(g.TEXTURE0+u);g.bindTexture(g.TEXTURE_2D,t);g.pixelStorei(g.UNPACK_COLORSPACE_CONVERSION_WEBGL,g.NONE);if(im)g.texImage2D(g.TEXTURE_2D,0,g.RGBA,g.RGBA,g.UNSIGNED_BYTE,im);[g.TEXTURE_WRAP_S,g.TEXTURE_WRAP_T].forEach(k=>g.texParameteri(g.TEXTURE_2D,k,g.CLAMP_TO_EDGE));g.texParameteri(g.TEXTURE_2D,g.TEXTURE_MIN_FILTER,g.LINEAR);g.texParameteri(g.TEXTURE_2D,g.TEXTURE_MAG_FILTER,g.LINEAR);return t};
    this.tc=tex(cara,0);this.tr=tex(rec,1);this.tb=tex(null,2);
    const buf=(d,t=g.ARRAY_BUFFER,m=g.STATIC_DRAW)=>{const b=g.createBuffer();g.bindBuffer(t,b);g.bufferData(t,d,m);return b};this.bt=buf(this.pos);this.be=buf(this.e);this.bp=buf(this.out,g.ARRAY_BUFFER,g.DYNAMIC_DRAW);this.bi=buf(u32(R.tri),g.ELEMENT_ARRAY_BUFFER);this.nt=R.nt*3;this.bq=g.createBuffer();
    const b=this.b=document.createElement('canvas');b.width=680;b.height=380;this.bg=b.getContext('2d');g.enable(g.BLEND);g.blendFunc(g.ONE,g.ONE_MINUS_SRC_ALPHA)}
  cab(o){const cy=Math.cos(o.yaw||0),sy=Math.sin(o.yaw||0),cp=Math.cos(o.pitch||0),sp=Math.sin(o.pitch||0),cr=Math.cos(o.roll||0),sr=Math.sin(o.roll||0),hx=o.hx||0,hy=o.hy||0;
    return(X,Y,z)=>{const x=157+(X-157)*cy+z*sy,y=140+(Y-140)*cp-z*sp,a=x-158,b=y-208;return[158+a*cr-b*sr+hx,208+a*sr+b*cr+hy]}}
  // o: {boca:{M:..,A:..}, lengua, PARP_I, PARP_D, CEJAS, CENO, SERIO, yaw,pitch,roll,hx,hy}
  pose(o){const{pos,D,z,hw,out,K}=this,n=this.R.n,W=[];const B=o.boca||{};for(const k in B)if(B[k])W.push([K[k]*n*2,B[k]]);for(const k of['PARP_I','PARP_D','CEJAS','CENO','SERIO','MIRADA'])if(o[k])W.push([K[k]*n*2,o[k]]);
    const T=this.cab(o);for(let i=0;i<n;i++){let x=pos[2*i],y=pos[2*i+1];for(const[a,w]of W){x+=D[a+2*i]*w;y+=D[a+2*i+1]*w}const h=hw[i];if(h>0){const q=T(x,y,z[i]);x+=(q[0]-x)*h;y+=(q[1]-y)*h}out[2*i]=x;out[2*i+1]=y}
    this.o=o;let jx=0,jy=0;for(const k in B){const j=this.R.jaw[k];jx+=j[0]*B[k];jy+=j[1]*B[k]}this.J=[jx,jy];this.interior()}
  curvaLabio(ids){const n=this.R.n,W=[],B=this.o.boca||{};for(const k in B)if(B[k])W.push([this.K[k]*n*2,B[k]]);if(this.o.SERIO)W.push([this.K.SERIO*n*2,this.o.SERIO]);return ids.map(i=>{let x=this.pos[2*i],y=this.pos[2*i+1];for(const[a,w]of W){x+=this.D[a+2*i]*w;y+=this.D[a+2*i+1]*w}return[x,y]})}
  interior(){const c=this.bg,[jx,jy]=this.J,l=this.o.lengua||0;c.setTransform(1,0,0,1,0,0);c.filter='none';c.globalAlpha=1;c.fillStyle='#0b0304';c.fillRect(0,0,680,380);c.setTransform(10,0,0,10,-1380,-1560);
    const u=this.curvaLabio(this.R.iu),d=this.curvaLabio(this.R.il);
    // fondo de la boca y lengua
    let G=c.createRadialGradient(173+jx,176+jy*.8,1,173+jx,176+jy*.8,17);G.addColorStop(0,'#5a130c');G.addColorStop(.55,'#360a07');G.addColorStop(1,'rgba(11,3,4,0)');c.fillStyle=G;c.fillRect(138,156,68,38);
    const ty=(180.6+jy)*(1-l)+(172.9+jy*.25)*l,rx=14.5-3.5*l,ry=6.2-2.6*l;c.filter='blur(5px)';G=c.createRadialGradient(173.5+jx,ty-ry*.35,.5,173.5+jx,ty,rx);G.addColorStop(0,'#a8463a');G.addColorStop(.6,'#7f2a21');G.addColorStop(1,'#3d0d09');c.fillStyle=G;c.beginPath();c.ellipse(173.5+jx,ty,rx,ry,0,0,7);c.fill();c.filter='none';
    // dientes: los de abajo van con la mandíbula, los de arriba con la cabeza
    c.globalAlpha=.92;c.drawImage(this.di,0,304,544,304,138+jx,156+jy,68,38);c.globalAlpha=1;c.drawImage(this.di,0,0,544,304,138,156,68,38);
    // sombra del labio de arriba y de las comisuras
    const tr=(P,dy)=>{c.beginPath();P.forEach((p,i)=>i?c.lineTo(p[0],p[1]+dy):c.moveTo(p[0],p[1]+dy));c.stroke()};
    c.filter='blur(7px)';c.strokeStyle='rgba(20,4,3,.72)';c.lineWidth=2.1;tr(u,.2);c.strokeStyle='rgba(20,4,3,.5)';c.lineWidth=1.2;tr(d,-.1);
    [[u[0],7],[u[40],5.5]].forEach(([p,r])=>{const G=c.createRadialGradient(p[0],p[1]+1.5,.5,p[0],p[1]+1.5,r);G.addColorStop(0,'rgba(10,2,2,.95)');G.addColorStop(1,'rgba(10,2,2,0)');c.fillStyle=G;c.fillRect(p[0]-r,p[1]-r,2*r,2*r)});c.filter='none'}
  // v: {x,y: dónde cae el punto (ax,ay) de la foto; s: escala; rot; modo:0 busto/1 cabeza; borde (px de la foto); color; sombra:[dx,dy,alfa]; corte; luz}
  pinta(v){const g=this.g,W=this.cv.width,H=this.cv.height,s=v.s,c=Math.cos(v.rot||0)*s,q=Math.sin(v.rot||0)*s,ax=v.ax??158,ay=v.ay??208,fl=v.espejo?-1:1;g.viewport(0,0,W,H);if(!v.sigue){g.clearColor(0,0,0,0);g.clear(g.COLOR_BUFFER_BIT)}
    const M=(ox,oy)=>{const tx=v.x+ox-(c*fl*ax-q*ay),ty=v.y+oy-(q*fl*ax+c*ay);return new Float32Array([2*c*fl/W,-2*q*fl/H,0,-2*q/W,-2*c/H,0,2*tx/W-1,1-2*ty/H,1])};
    const cara=(m,som)=>{const p=this.P;g.useProgram(p);const U=n=>g.getUniformLocation(p,n);g.uniformMatrix3fv(U('m'),false,m);g.uniform1i(U('T'),0);g.uniform1i(U('R'),1);g.uniform2f(U('sz'),this.R.W,this.R.H);g.uniform1f(U('modo'),v.modo||0);g.uniform1f(U('borde'),v.borde||0);g.uniform1f(U('aa'),Math.max(.16,.7/s));g.uniform1f(U('corte'),v.corte??341);g.uniform1f(U('som'),som);g.uniform1f(U('parp'),Math.min(1,Math.max(this.o.PARP_I||0,this.o.PARP_D||0)));g.uniform3fv(U('cb'),v.color||[.969,.925,.867]);g.uniform3fv(U('luz'),v.luz||[1,1,1]);
      [['p',this.bp,2],['t',this.bt,2],['e',this.be,1]].forEach(([n,b,k])=>{const l=g.getAttribLocation(p,n);g.bindBuffer(g.ARRAY_BUFFER,b);g.enableVertexAttribArray(l);g.vertexAttribPointer(l,k,g.FLOAT,false,0,0)});g.bindBuffer(g.ELEMENT_ARRAY_BUFFER,this.bi);g.drawElements(g.TRIANGLES,this.nt,g.UNSIGNED_INT,0)};
    g.bindBuffer(g.ARRAY_BUFFER,this.bp);g.bufferData(g.ARRAY_BUFFER,this.out,g.DYNAMIC_DRAW);
    if(v.sombra)cara(M(v.sombra[0],v.sombra[1]),v.sombra[2]);
    const m=M(0,0);// interior de la boca
    g.activeTexture(g.TEXTURE2);g.bindTexture(g.TEXTURE_2D,this.tb);g.texImage2D(g.TEXTURE_2D,0,g.RGBA,g.RGBA,g.UNSIGNED_BYTE,this.b);const o=this.o,pu=this.curvaLabio(this.R.iu),pl=this.curvaLabio(this.R.il),px=-5*Math.sin(o.yaw||0),py=5*Math.sin(o.pitch||0),a=[];
    for(let i=0;i<pu.length;i++){const p=this.R.iu[i],q=this.R.il[i],e=.9;a.push(this.out[2*p],this.out[2*p+1]-e,(pu[i][0]-px-138)/68,(pu[i][1]-e-py-156)/38,this.out[2*q],this.out[2*q+1]+e,(pl[i][0]-px-138)/68,(pl[i][1]+e-py-156)/38)}
    g.useProgram(this.Q);g.uniformMatrix3fv(g.getUniformLocation(this.Q,'m'),false,m);g.uniform1i(g.getUniformLocation(this.Q,'T'),2);g.uniform3fv(g.getUniformLocation(this.Q,'luz'),v.luz||[1,1,1]);g.bindBuffer(g.ARRAY_BUFFER,this.bq);g.bufferData(g.ARRAY_BUFFER,new Float32Array(a),g.DYNAMIC_DRAW);const lp=g.getAttribLocation(this.Q,'p'),lt=g.getAttribLocation(this.Q,'t');for(let i=0;i<3;i++)g.disableVertexAttribArray(i);g.enableVertexAttribArray(lp);g.enableVertexAttribArray(lt);g.vertexAttribPointer(lp,2,g.FLOAT,false,16,0);g.vertexAttribPointer(lt,2,g.FLOAT,false,16,8);g.drawArrays(g.TRIANGLE_STRIP,0,a.length/4);
    cara(m,0);return this.cv}
}
// estado de la cara en el segundo t (datos.js lo calcula guion.py)
const estado=t=>{const D=window.DAT,x=Math.min(D.W.length-1.001,Math.max(0,t*D.fs)),i=Math.floor(x),f=x-i,l=a=>a[i]*(1-f)+a[i+1]*f,boca={};let lengua=0;D.can.forEach((c,k)=>{const v=D.W[i][k]*(1-f)+D.W[i+1][k]*f;if(c==='lengua')lengua=v;else boca[c]=v});const C=D.C;return{boca,lengua,yaw:l(C.yaw),pitch:l(C.pitch),roll:l(C.roll),hx:l(C.hx),hy:l(C.hy),CEJAS:l(C.CEJAS),CENO:l(C.CENO),SERIO:l(C.SERIO),MIRADA:l(C.MIRADA),PARP_I:l(C.PARP),PARP_D:l(C.PARP)}};
