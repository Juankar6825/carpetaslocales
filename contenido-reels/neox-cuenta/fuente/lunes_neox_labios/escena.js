// "El lunes que nunca llega" con NEOX hablando. Todo por código: dibujo en canvas + títere de la foto (neox.js)
const W=1080,H=1920,B=60/128,cv=document.getElementById('c'),g=cv.getContext('2d');let nx=null;
const OR='#ff7a2f',OR2='#ffb066',CR='#f7ecdd',NK='#0b0d15',NV='#22345a',TI='#141926',SK='#dc9c6e',HA='#17110f';
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),mix=(a,b,k)=>a+(b-a)*k,p=(b,a,z)=>cl((b-a)/(z-a));
const eo=k=>1-Math.pow(1-k,4),ei=k=>k*k*k,back=k=>{const c=2.2;return 1+(c+1)*Math.pow(k-1,3)+c*Math.pow(k-1,2)},io=k=>k<.5?4*k*k*k:1-Math.pow(-2*k+2,3)/2;
const R=n=>{const x=Math.sin(n*127.1+311.7)*43758.5453;return x-Math.floor(x)};
const hit=(b,at,d=1)=>b<at?0:Math.exp(-(b-at)*4/d),beat=b=>Math.exp(-(b-Math.floor(b))*4);
const PAL={};DAT.pal.forEach(q=>(PAL[q.f]??=[]).push(q));const tw=(f,i,k=0)=>PAL[f][i][k?'t1':'t0'],bw=(f,i,k=0)=>tw(f,i,k)/B;   // tiempo (o beat) de cada palabra dicha
function rr(x,y,w,h,r){g.beginPath();g.roundRect(x,y,w,h,r)}
function bg(a,b){const G=g.createLinearGradient(0,0,0,H);G.addColorStop(0,a);G.addColorStop(1,b);g.fillStyle=G;g.fillRect(-400,-400,W+800,H+800)}
function cam(z,rot,sh,b,f,cx=W/2,cy=H/2){g.save();const s=sh*30,n=b*11,i=Math.floor(n),u=(n-i)*(n-i)*(3-2*(n-i)),q=o=>mix(R(i+o),R(i+1+o),u)-.5;g.translate(cx+q(0)*s,cy+q(500)*s);g.rotate(rot);g.scale(z,z);g.translate(-cx,-cy);f();g.restore()}
// texto que entra palabra a palabra justo cuando NEOX la dice. it: [[palabra, segundo, resaltada], ...]
function txt(t,it,y,size,o={}){const max=o.max||930,cx=o.x??W/2;g.font=`${size}px Anton`;let sp=size*.24;const an=()=>it.reduce((s,w)=>s+g.measureText(w[0]).width,0)+sp*(it.length-1);let tot=an();if(tot>max){size*=max/tot;g.font=`${size}px Anton`;sp=size*.24;tot=an()}
  let x=cx-tot/2;g.textBaseline='alphabetic';g.textAlign='center';it.forEach(([w,t0,hi])=>{if(t0<.2)t0-=.25;const ww=g.measureText(w).width,k=p(t,t0-.03,t0+.13);if(t>=t0-.03){g.save();g.translate(x+ww/2,y);const s=mix(1.75,1,back(k));g.scale(s,s);g.globalAlpha=cl(k*4);if(o.sh!==0){g.fillStyle=o.shc||'rgba(0,0,0,.6)';g.fillText(w,size*.045,size*.06)}g.fillStyle=hi?(o.hi||OR):(o.col||CR);g.fillText(w,0,0);g.restore()}x+=ww+sp});return{x0:cx-tot/2,tot,size}}
const dice=(f,a,z,hi=[],lim=/[«»]/g)=>PAL[f].slice(a,z+1).map((q,i)=>[q.w.toUpperCase().replace(lim,''),q.t0,hi.includes(a+i)]);
// NEOX: respeta la cámara que haya puesta
function neox(t,v,extra){const o={...estado(t),...(extra||{})};nx.pose(o);const m=g.getTransform(),s=Math.hypot(m.a,m.b),r=Math.atan2(m.b,m.a);nx.pinta({...v,x:m.a*v.x+m.c*v.y+m.e,y:m.b*v.x+m.d*v.y+m.f,s:v.s*s,rot:(v.rot||0)+r,sombra:v.sombra&&[v.sombra[0]*s,v.sombra[1]*s,v.sombra[2]]});g.save();g.setTransform(1,0,0,1,0,0);g.drawImage(nx.cv,0,0);g.restore()}
// ---------- cuerpo dibujado ----------
const pt=(x,y,a,l)=>[x+Math.sin(a)*l,y+Math.cos(a)*l];
function seg(a,b,w,c){g.strokeStyle=c;g.lineWidth=w;g.lineCap='round';g.lineJoin='round';g.beginPath();g.moveTo(...a);g.lineTo(...b);g.stroke()}
function guy(x,y,s,P,o={}){
  g.save();g.translate(x,y);g.scale(s,s);const rim=o.rim||CR,sil=o.sil,col=c=>sil||c,le=P.lean||0,sh=[Math.sin(le)*150,-Math.cos(le)*150],wd=o.front?44:0;
  const leg=(q,sx)=>{const h=[sx,0],k=pt(h[0],h[1],q[0],112),a=pt(k[0],k[1],q[0]-q[1],112),ft=(q[2]??0)+Math.PI/2+(q[0]-q[1]),t=pt(a[0],a[1],o.front?(sx<0?-1:1)*.9:ft,46);return{h,k,a,t}};
  const arm=(q,sx)=>{const a=[sh[0]+sx,sh[1]+16],e=pt(a[0],a[1],q[0],80*(o.br||1)),h=pt(e[0],e[1],q[0]+q[1],74*(o.br||1));return{a,e,h}};
  const L=leg(P.ll,-wd*.6),Rr=leg(P.lr,wd*.6),AL=arm(P.al,-wd*1.35),AR=arm(P.ar,wd*1.35);
  const dl=(q,e,dk)=>{seg(q.h,q.k,54+e,e?rim:col(dk?'#0d111b':TI));seg(q.k,q.a,42+e,e?rim:col(dk?'#0d111b':TI));seg(q.a,q.t,36+e,e?rim:col(dk?'#9c4a1c':OR));if(!e&&!sil){const u=[q.a[0]+(q.t[0]-q.a[0])*-.2,q.a[1]+(q.t[1]-q.a[1])*-.2];g.save();g.translate(0,17);seg(u,q.t,8,'#fff3e4');g.restore()}};
  const da=(q,e,dk)=>{seg(q.a,q.e,42+e,e?rim:col(dk?'#17243f':NV));seg(q.e,q.h,34+e,e?rim:col(dk?'#17243f':NV));const m=[q.h[0]+(q.h[0]-q.e[0])*.14,q.h[1]+(q.h[1]-q.e[1])*.14];g.fillStyle=e?rim:col(dk?'#b06f45':SK);g.beginPath();g.arc(m[0],m[1],e?26:20,0,7);g.fill()};
  const na=(P.head||0)+le*.4,hd=[sh[0]+Math.sin(na)*78,sh[1]-Math.cos(na)*78];
  const torso=e=>{g.save();g.rotate(le);const w=o.front?74:50;g.fillStyle=e?rim:col(NV);rr(-w-e/2,-172-e/2,2*w+e,190+e,36);g.fill();if(!e&&!sil){g.fillStyle=OR;g.fillRect(-w,-104,2*w,13);g.fillStyle='#fff3e4';g.fillRect(-w,-88,2*w,4)}g.restore()};
  const head=e=>{seg(sh,hd,34+e,e?rim:col('#c98a5e'));g.save();g.translate(...hd);g.rotate(na);g.fillStyle=e?rim:col(o.front==='back'?HA:SK);g.beginPath();g.ellipse(0,0,46+e/2,56+e/2,0,0,7);g.fill();if(!e&&o.front==='back'&&!sil){g.fillStyle=SK;g.beginPath();g.ellipse(0,40,30,22,0,0,7);g.fill();g.fillStyle=HA;g.beginPath();g.ellipse(0,-6,48,50,0,0,7);g.fill()}g.restore()};
  if(!sil){const e=11;da(AL,e);dl(L,e);dl(Rr,e);torso(e);if(!o.foto)head(e);da(AR,e)}
  da(AL,0,!o.front);dl(L,0,!o.front);dl(Rr,0);torso(0);
  if(o.foto){o.foto(sh,na);g.save();g.translate(...sh);g.rotate(le);const w=o.front?52:44;   // cuello del chándal, por delante del cuello de la foto
    g.fillStyle=NV;g.beginPath();g.moveTo(-w-6,-34);g.quadraticCurveTo(0,4,w+6,-34);g.lineTo(w+16,26);g.lineTo(-w-16,26);g.closePath();g.fill();g.strokeStyle=OR;g.lineWidth=7;g.beginPath();g.moveTo(-w-6,-34);g.quadraticCurveTo(0,4,w+6,-34);g.stroke();g.restore()}
  else head(0);
  da(AR,0);g.restore()}
function ik(ax,ay,tx,ty,l1,l2,k){const dx=tx-ax,dy=ty-ay,d=Math.min(l1+l2-.5,Math.hypot(dx,dy)),A=Math.acos(cl((l1*l1+d*d-l2*l2)/(2*l1*d),-1,1)),q=Math.atan2(dx,dy)+k*A,e=pt(ax,ay,q,l1);return[q,Math.atan2(tx-e[0],ty-e[1])-q]}
function run(ph,lean=.24){const l=f=>{const th=.22+.86*Math.cos(f),sw=Math.max(0,-Math.sin(f-.25));return[th,.28+1.55*Math.pow(sw,1.2),.12-.5*Math.max(0,Math.sin(f))*.8]};const a=f=>[-.12+.92*Math.cos(f),1.5+.2*Math.cos(f)];return{lean,head:-.12,ll:l(ph),lr:l(ph+Math.PI),al:a(ph+Math.PI),ar:a(ph),bob:-Math.abs(Math.sin(ph+.5))*26}}
const KH=1.22;   // tamaño de la cabeza de la foto respecto al cuerpo dibujado
const cabeza=(t,ex,rot=0)=>(sh,na)=>neox(t,{x:sh[0]+2,y:sh[1]-2,s:KH,rot:na*.55+rot,ax:158,ay:213,modo:1,borde:3.1,corte:400},ex);
// ---------- piezas ----------
function sun(x,y,r,k=1){const G=g.createRadialGradient(x,y,r*.3,x,y,r*4);G.addColorStop(0,`rgba(255,196,120,${.75*k})`);G.addColorStop(1,'rgba(255,120,40,0)');g.fillStyle=G;g.fillRect(-400,-400,W+800,H+800);g.fillStyle='#ffe2b0';g.beginPath();g.arc(x,y,r,0,7);g.fill()}
function rayos(x,y,b,n,c,v=.05){g.save();g.translate(x,y);g.rotate(b*v);g.fillStyle=c;for(let i=0;i<n;i++){g.rotate(Math.PI*2/n);g.beginPath();g.moveTo(0,0);g.lineTo(-Math.tan(Math.PI/n/2)*2400,-2400);g.lineTo(Math.tan(Math.PI/n/2)*2400,-2400);g.fill()}g.restore()}
function city(off,base,hm,col,win,seed){const w=170,i0=Math.floor(off/w)-3;for(let i=i0;i<i0+14;i++){const x=i*w-off,h=hm*(.45+.55*R(i+seed));g.fillStyle=col;g.fillRect(x,base-h,w+2,h+900);if(R(i*3+seed)>.6)g.fillRect(x+40,base-h-60,14,60);if(R(i*5+seed)>.5){g.beginPath();g.moveTo(x,base-h);g.lineTo(x+w/2,base-h-50);g.lineTo(x+w,base-h);g.fill()}if(win){g.fillStyle=win;for(let a=0;a<4;a++)for(let c=0;c<Math.floor(h/80);c++)if(R(i*31+a*7+c*13+seed)>.62)g.fillRect(x+20+a*36,base-h+34+c*74,18,34)}}}
function speed(b,n,c,y0=0,y1=H){g.strokeStyle=c;for(let i=0;i<n;i++){const v=2600+2600*R(i),x=W+500-((b*B*v+R(i+50)*2600)%2600),y=mix(y0,y1,R(i+90));g.lineWidth=2+6*R(i+20);g.globalAlpha=.15+.5*R(i+3);g.beginPath();g.moveTo(x,y);g.lineTo(x+200+300*R(i+7),y);g.stroke()}g.globalAlpha=1}
function shards(b,at,n,x,y,pw,c,seed=0,gr=1500){const t=(b-at)*B;if(t<0||t>1.6)return;for(let i=0;i<n;i++){const a=R(i+seed)*6.28,v=pw*(.35+R(i+seed+40)),X=x+(R(i+seed+5)-.5)*500+Math.cos(a)*v*t,Y=y+(R(i+seed+8)-.5)*160+Math.sin(a)*v*t-300*t+gr*t*t,s=16+70*R(i+seed+60);g.save();g.translate(X,Y);g.rotate(a+t*9*(R(i+seed+2)-.5));g.fillStyle=Array.isArray(c)?c[i%c.length]:c;g.beginPath();g.moveTo(-s,-s*.5);g.lineTo(s*.8,-s*.7);g.lineTo(s*.5,s*.8);g.lineTo(-s*.6,s*.5);g.fill();g.restore()}}
function sheet(x,y,w,h,a,b_,rot,al=1,sc=1,o={}){g.save();g.translate(x,y);g.rotate(rot);g.scale(sc,sc);g.globalAlpha=al;if(!o.plana){g.fillStyle='rgba(0,0,0,.35)';rr(-w/2+14,-h/2+20,w,h,34);g.fill()}g.fillStyle=CR;rr(-w/2,-h/2,w,h,34);g.fill();g.fillStyle=o.cab||OR;g.beginPath();g.roundRect(-w/2,-h/2,w,h*.27,[34,34,0,0]);g.fill();g.textAlign='center';g.textBaseline='middle';g.fillStyle=o.tin||NK;let fs=h*.2;g.font=`${fs}px Anton`;const m=g.measureText(a).width;if(m>w*.8){fs*=w*.8/m;g.font=`${fs}px Anton`}g.fillText(a,0,-h/2+h*.145);g.fillStyle=NK;g.font=`${h*.56}px Anton`;g.fillText(b_,0,h*.15);[-.4,.4].forEach(k=>{rr(w*k-13,-h/2-40,26,72,13);g.fill()});g.restore();g.globalAlpha=1}
// hoja que se rompe en dos por una línea en zigzag
function rota(x,y,w,h,a,b_,k,o={}){[-1,1].forEach(s=>{g.save();g.translate(x+s*(30+760*k),y-120*k+900*k*k);g.rotate(s*k*.9);g.beginPath();const n=9;g.moveTo(s*(w/2+60),-h/2-80);for(let i=0;i<=n;i++)g.lineTo((i%2?34:-34)+(R(i+3)-.5)*40,mix(-h/2-80,h/2+80,i/n));g.lineTo(s*(w/2+60),h/2+80);g.closePath();g.clip();sheet(0,0,w,h,a,b_,0,1,1,{...o,plana:1});g.restore()})}
function zapa(){g.fillStyle='#fff3e4';rr(-10,232,910,84,42);g.fill();g.fillStyle=OR2;g.fillRect(40,282,800,14);g.fillStyle=NV;g.beginPath();g.moveTo(16,-150);g.quadraticCurveTo(-40,60,4,244);g.lineTo(880,244);g.quadraticCurveTo(900,120,740,84);g.quadraticCurveTo(560,40,350,-150);g.quadraticCurveTo(180,-90,16,-150);g.fill();g.fillStyle='#16233f';g.beginPath();g.moveTo(700,244);g.quadraticCurveTo(690,120,740,84);g.quadraticCurveTo(900,120,880,244);g.fill();g.fillStyle=OR;g.beginPath();g.moveTo(120,200);g.lineTo(420,60);g.lineTo(470,110);g.lineTo(190,220);g.fill();g.strokeStyle=CR;g.lineWidth=22;g.lineCap='round';for(let i=0;i<5;i++){g.beginPath();g.moveTo(372+i*68,-104+i*46);g.lineTo(300+i*66,-20+i*42);g.stroke()}}
function losa(c,t,mid,col=['#3a3f52','#565c74','#2b2f3f']){g.fillStyle='rgba(0,0,0,.4)';g.fillRect(-300,c,W+600,34);g.fillStyle=col[0];g.fillRect(-300,-900,W+600,c+900);g.fillStyle=col[1];g.fillRect(-300,c-26,W+600,26);g.fillStyle=col[2];for(let i=0;i<9;i++)g.fillRect(-60+i*150,c-26,6,26);if(mid)mid();
  txt(t,dice('D',0,2,[2]),c-392,150,{max:900});txt(t,dice('D',3,6),c-282,104);txt(t,dice('D',7,7,[7]),c-52,225)}
function polvo(b,h,c,n=16){const t=(b-h)*B;if(t>0&&t<.8)for(let j=0;j<n;j++){g.fillStyle=`rgba(214,200,184,${.65*(1-t/.8)})`;g.beginPath();g.arc(R(j+h*20)*W,c+16+t*620*R(j+h*7+3),6+16*R(j),0,7);g.fill()}}
const LUN=[1,8,15,22,29,5,12,19,26,3,10,17,24,31,7,14,21,28];
// ---------- escenas ----------
const SC=[
[0,6,(b,t)=>{ // 1 · NEOX: "Tres años diciendo: el lunes empiezo."
  bg('#20263c','#0a0c14');g.save();g.globalAlpha=.075;g.font='420px Anton';g.fillStyle=CR;g.textAlign='center';g.textBaseline='middle';for(let i=-1;i<6;i++)g.fillText('LUNES LUNES',W/2+(i%2?-1:1)*((b*120)%400-200),i*430+120);g.restore();
  const z=1.0+.022*b/6+.09*eo(p(t,tw('A',3)-.04,tw('A',3)+.14))+.10*ei(p(b,5.5,6)),n=Math.floor(b/.5);
  cam(z,.012*Math.sin(b*.9)-.018*p(t,tw('A',3),tw('A',3)+.2),beat(b)*.16+hit(b,5.4,.7)*.8,b,()=>{
    for(let k=Math.max(1,n-3);k<=n;k++){const q=(b-k*.5)*B,s=k%2?1:-1;if(q<.95&&k%3!==0)sheet(W/2+s*(330+760*q),1500-1750*q+1300*q*q,330,370,'LUNES',String(LUN[(k-1)%18]),s*q*3,1,1)}
    neox(t,{x:540,y:1205,s:3.95,borde:3.2,sombra:[16,22,.45]});
    g.fillStyle='#0a0c14';g.fillRect(-300,1700,W+600,700);g.fillStyle=OR;g.fillRect(-300,1700,W+600,9);
    sheet(430,1690,470,520,'LUNES',String(LUN[n%18]),-.04,1,1+.05*hit(b,n*.5,.5));
    for(let k=Math.max(1,n-3);k<=n;k++){const q=(b-k*.5)*B,s=k%2?1:-1;if(q<.95&&k%3===0)sheet(W/2+s*(120+1150*q),1690-1500*q+1500*q*q,470,520,'LUNES',String(LUN[(k-1)%18]),s*q*3.2,1,1+.6*q)}},540,820);
  txt(t,dice('A',0,2),305,140);const L=txt(t,dice('A',3,5,[4]),462,150);
  const k=eo(p(b,5.38,5.8));if(k>0){g.strokeStyle='#ff2e2e';g.lineWidth=22;g.lineCap='round';g.beginPath();g.moveTo(L.x0-16,424);g.lineTo(L.x0-16+(L.tot+32)*k,400);g.stroke()}
}],
[6,8,b=>{ // 2 · despertador que revienta
  const at=7.35,x=b>=at;bg(x?'#ff8a3d':'#c8451b',x?OR:'#5e1608');rayos(W/2,960,b,18,`rgba(255,220,180,${.07+.09*beat(b)})`,.3);
  if(!x)cam(1.02+.24*p(b,6,at)+.05*beat(b*2),0,.7+p(b,6,at),b,()=>{g.save();g.translate(W/2,960);g.rotate(Math.sin(b*46)*.1);[-1,1].forEach(s=>{g.save();g.rotate(s*.55);g.fillStyle=NK;g.fillRect(-12,-400,24,70);g.beginPath();g.arc(0,-385,104,Math.PI,0);g.fill();g.fillStyle=OR2;g.beginPath();g.arc(0,-390,84,Math.PI,0);g.fill();g.restore();seg([s*180,240],[s*260,380],44,NK)});g.fillStyle=NK;g.beginPath();g.arc(0,0,330,0,7);g.fill();g.fillStyle=CR;g.beginPath();g.arc(0,0,276,0,7);g.fill();for(let i=0;i<12;i++){g.save();g.rotate(i*Math.PI/6);g.fillStyle=NK;g.fillRect(-9,-256,18,i%3?34:62);g.restore()}g.save();g.rotate(b*7);g.fillStyle=NK;rr(-13,-206,26,230,13);g.fill();g.restore();g.save();g.rotate(b*1.3);g.fillStyle=OR;rr(-16,-140,32,160,16);g.fill();g.restore();g.fillStyle=NK;g.beginPath();g.arc(0,0,28,0,7);g.fill();g.restore()});
  else shards(b,at,54,W/2,960,2500,[NK,CR,OR2,'#5e1608'],7,900);
}],
[8,14,(b,t)=>{ // 3 · NEOX: "Hoy es sábado. Y no espero al lunes."
  const c2=t>=tw('C',0)-.12,ts=bw('B',2),tl=bw('C',4),br=bw('C',4,1)-.62;bg(c2?'#3a1410':'#ff9a4d',c2?'#120a10':'#e2560f');rayos(540,820,b,18,c2?`rgba(255,120,50,${.07+.06*beat(b)})`:`rgba(255,240,214,${.13+.12*beat(b)})`,.12);
  const z=1+.03*(b-8)/6+(c2?.09*eo(p(t,tw('C',0)-.12,tw('C',0)+.08)):0)+.05*hit(b,ts,1)+.05*hit(b,tl,1);
  cam(z,c2?.022:-.014,beat(b)*.15+hit(b,ts,1)*.9+hit(b,tl,1)*.8+hit(b,br,1.2)*1.4,b,()=>{
    if(!c2){const k=back(p(b,ts-.22,ts+.15));if(b>ts-.22)sheet(540,mix(-700,850,k),900,1100,'SÁBADO','19',mix(.3,-.03,k),1,1,{cab:NK,tin:OR})}
    else{const k=back(p(b,tl-.22,tl+.15));if(b>=br)rota(540,850,900,1100,'LUNES','21',ei(p(b,br,br+1.7))*.9+.12*eo(p(b,br,br+.5)));else if(b>tl-.22)sheet(540,mix(-700,850,k),900,1100,'LUNES','21',mix(-.3,.03,k))}
    neox(t,{x:540,y:1368,s:4.25,borde:3.2,sombra:[18,24,.42]});if(c2)shards(b,br,34,540,620,2100,[CR,OR,'#fff'],17,1500)},540,900);
  if(!c2)txt(t,dice('B',0,1),252,150,{col:NK,sh:0});else txt(t,dice('C',0,3),252,140);
}],
[14,19,(b,t)=>{ // 4 · NEOX: "Lo que toleras de ti es tu techo." El techo baja y lo aplasta
  bg('#3a1d16','#0c0808');const h=[bw('D',0),bw('D',4)+.12,bw('D',7)+.1],c=mix(-420,690,eo(p(b,h[0]-.25,h[0]+.12)))+85*eo(p(b,h[1],h[1]+.22))+165*eo(p(b,h[2],h[2]+.25)),s=3.8,top=716,push=Math.max(0,c+8-top),hy=Math.min(10,push/s*.3);
  g.fillStyle='rgba(255,140,60,.11)';g.beginPath();g.moveTo(300,c);g.lineTo(780,c);g.lineTo(1150,H);g.lineTo(-70,H);g.fill();
  cam(1.02+.05*p(b,14,19),.008*Math.sin(b*2),h.reduce((q,x,i)=>q+hit(b,x,.9)*(1+i*.5),0)*.95+.12*p(b,18,19),b,()=>{
    neox(t,{x:540+3*Math.sin(b*30)*p(b,h[2],19),y:top+179*s+push-hy*s,s,borde:3.2,sombra:[14,18,.4],rot:.02*push/250},{...(o=>({hy:o.hy+hy,pitch:o.pitch+.05*push/250,roll:o.roll+.05*push/250}))(estado(t)),PARP_I:Math.max(estado(t).PARP_I,.34*p(b,h[2],h[2]+.3)),PARP_D:Math.max(estado(t).PARP_D,.34*p(b,h[2],h[2]+.3))});
    losa(c,t);h.forEach(x=>polvo(b,x,c,22))},540,900);
}],
[19,24,(b,t)=>{ // 5 · lo empuja y lo rompe
  const br=22,F=1610,pu=p(b,19,br),free=b>=br;let c=930-Math.sin(b*34)*(3+7*pu)-90*ei(pu);if(!free)bg('#33191a','#0c0808');else{bg('#ffd9a0','#ff7a2f');rayos(540,700,b,20,`rgba(255,250,230,${.16+.16*beat(b)})`,.1);sun(W/2,700,230+50*beat(b))}
  cam(1.02+(free?.13*hit(b,br,2):.1*pu),free?0:Math.sin(b*40)*.007*pu,.15+pu*.75*(free?0:1)+hit(b,br,1.6)*2,b,()=>{g.fillStyle=free?'#5a1d08':'#1d1210';g.fillRect(-300,F,W+600,900);
    const S=1.42,alto=q=>F-44-S*224*Math.cos(1.15*q)-S*150-S*KH*(213-29);let lo=0,hh=1;for(let i=0;i<14;i++){const m=(lo+hh)/2;alto(m)<c+6?lo=m:hh=m}const q=free?mix(hh,0,back(p(b,br,br+.7))):hh,th=1.15*q,hy=F-44-S*224*Math.cos(th),k=free?back(p(b,br,br+.6)):0,BR=1.42,ar=free?[mix(2.5,2.62,k)+.06*Math.sin(b*6),-.1]:ik(59.4,-134,112+3*Math.sin(b*31),(c+26-hy)/S+12,80*BR,74*BR,-1);
    guy(W/2,hy,S,{lean:0,head:0,ll:[-th*.9,-2*th*.9],lr:[th*.9,2*th*.9],al:[-ar[0],-ar[1]],ar},{front:true,br:BR,foto:cabeza(t,free?{boca:{A:.62,E:.3},CEJAS:1,CENO:0,SERIO:0,MIRADA:.8,PARP_I:0,PARP_D:0,yaw:0,pitch:-.05,roll:.04*Math.sin(b*3),hx:0,hy:0,lengua:0}:{boca:{S:.75,I:.25},CENO:1.1,SERIO:.5,PARP_I:.3+.25*pu,PARP_D:.3+.25*pu,yaw:.02*Math.sin(b*21),pitch:.04,roll:.03*Math.sin(b*17),hx:0,hy:0,lengua:0})});
    if(!free){losa(c,99,()=>{if(pu>.1){for(let v=0;v<2;v++){g.strokeStyle=v?'#ffb866':'rgba(20,14,16,.75)';g.lineWidth=(v?3:13)+7*pu;g.lineJoin='miter';g.beginPath();for(let r=0;r<7;r++){let x=W/2+(r-3)*125+(R(r)-.5)*70,y=c;g.moveTo(x,y);for(let j=0;j<11*pu;j++){x+=(R(r*9+j)-.5)*150;y-=50+70*R(r*5+j);g.lineTo(x,y)}}g.stroke()}}});[19.5,20.25,21,21.5].forEach(x=>polvo(b,x,c,12))}
    else shards(b,br,80,W/2,700,2700,['#3a3f52','#565c74','#2b2f3f',CR],3,1100)});
}],
[24,28,(b,t)=>{ // 6 · zapatillas
  bg('#ff8a3d','#d4500f');g.save();g.globalAlpha=.13;g.fillStyle=NK;for(let i=-4;i<16;i++){g.save();g.translate(i*170-(b*160)%170,0);g.transform(1,0,-.4,1,0,0);g.fillRect(300,-100,70,2200);g.restore()}g.restore();
  const hs=[bw('E',3)+.1,bw('E',5)+.1,bw('E',5)+.75],pl=hs.reduce((s,h)=>s+hit(b,h,.7),0),q=eo(p(b,24,24.5));cam(mix(1.5,1.04,q)+.07*pl,mix(-.3,-.05,q)+.02*pl,pl*.6,b,()=>{g.save();g.translate(120,1180);g.scale(.93,.93);g.fillStyle='rgba(0,0,0,.3)';g.beginPath();g.ellipse(430,330,520,44,0,0,7);g.fill();g.fillStyle=TI;g.beginPath();g.moveTo(60,-560);g.lineTo(330,-560);g.lineTo(318,-120);g.lineTo(48,-110);g.fill();zapa();
    const u=70*pl+90*p(b,24.5,27.2);g.strokeStyle=CR;[-1,1].forEach(s=>{g.lineWidth=20;g.beginPath();g.moveTo(350,-120);g.bezierCurveTo(350+s*(150+u),-330-u*.4,350+s*(280+u),-160,350+s*20,-116);g.stroke();g.beginPath();g.moveTo(350,-120);g.quadraticCurveTo(350+s*(130+u*.6),-90,350+s*(210+u*1.5),-250-u);g.stroke()});g.fillStyle=CR;rr(316,-150,70,60,24);g.fill();g.restore()});
  txt(t,dice('E',0,3),340,170,{col:NK,sh:0});txt(t,dice('E',4,5,[5]),560,210,{col:NK,sh:0,hi:'#fff3e4'});
}],
[28,32,(b,t)=>{ // 7 · portal
  const o=io(p(b,28.2,29.5)),z=1+2.6*ei(p(b,30,32));bg('#05060b','#0b0d15');cam(z,0,hit(b,28.4,1)*1.1+.3*beat(b),b,()=>{
    const X=W/2,Y0=620,Y1=1560,w=270;g.fillStyle='#12172a';g.fillRect(-400,-400,W+800,Y1+400);g.fillStyle='#080a12';for(let i=0;i<9;i++)g.fillRect(-100+i*160,-200,5,Y1+200);const G=g.createLinearGradient(0,Y0,0,Y1);G.addColorStop(0,'#fff1cf');G.addColorStop(1,'#ffb45e');g.fillStyle='#05060a';g.fillRect(X-w-34,Y0-34,2*w+68,Y1-Y0+34);g.fillStyle=G;g.fillRect(X-w,Y0,2*w,Y1-Y0);
    if(o>.02){g.fillStyle=`rgba(255,200,120,${.35*o})`;g.beginPath();g.moveTo(X-w*o,Y1);g.lineTo(X+w*o,Y1);g.lineTo(X+w*o+520,H+300);g.lineTo(X-w*o-520,H+300);g.fill()}
    [-1,1].forEach(s=>{g.save();g.translate(X+s*w,0);g.transform(1-o*.86,s*o*.22,0,1,0,0);g.fillStyle='#1b2136';g.fillRect(s<0?0:-w,Y0,w,Y1-Y0);g.fillStyle='#2b3350';g.fillRect((s<0?0:-w)+36,Y0+50,w-72,380);g.fillRect((s<0?0:-w)+36,Y0+480,w-72,390);g.fillStyle=OR2;g.beginPath();g.arc(s<0?w-26:-w+26,1120,13,0,7);g.fill();g.restore()});
    const k=p(b,29.6,32),bob=-Math.abs(Math.sin(b*4.2))*13;guy(X,1390-60*k+bob,mix(1.25,.95,k),{lean:0,head:0,ll:[-.08,.22*Math.max(0,Math.sin(b*8))],lr:[.08,-.22*Math.max(0,-Math.sin(b*8))],al:[-.35,-.9],ar:[.35,.9]},{front:'back',rim:'#fff1cf',sil:o>.35?'#0a0c14':null})});
  txt(t,dice('E2',0,1,[1]),430,310);g.fillStyle=`rgba(255,240,215,${ei(p(b,31,32))})`;g.fillRect(0,0,W,H);
}],
[32,39,(b,t)=>{ // 8 · corre y habla: "Diez minutos." / "No hace falta más."
  const z2=b>=36,q=(b-32)*B;bg('#3a1f4f','#ff9a4d');sun(820,z2?720:800,170+20*beat(b));
  const f=()=>{city(q*240,1250,620,'#7a3550',null,4);city(q*620,1360,560,'#43203f','rgba(255,190,110,.55)',9);city(q*1150,1480,420,'#1e1428','rgba(255,170,80,.8)',17);g.fillStyle='#120e1a';g.fillRect(-900,1560,W+1800,900);g.fillStyle=OR2;for(let i=-3;i<9;i++)g.fillRect(i*340-(q*2500)%340,1700,190,16);
    for(let i=0;i<3;i++){const x=((i*900-q*2500)%2700+2700)%2700-700;g.fillStyle='#0a0810';g.fillRect(x,720,20,850);g.fillRect(x,720,130,16);g.fillStyle='#ffd796';g.beginPath();g.arc(x+126,744,24,0,7);g.fill()}
    speed(b,26,'#fff0d8',250,1600);const ph=b*Math.PI,P=run(ph);for(let k=3;k>0;k--){g.globalAlpha=.11*(4-k);const P2=run(ph-k*.22);guy(500-k*62,1322+P2.bob,1.36,P2,{sil:OR})}g.globalAlpha=1;guy(500,1322+P.bob,1.36,P,{foto:cabeza(t,null,.03*Math.sin(ph*2))});
    for(let i=0;i<10;i++){const u=(b*2+i*.1)%1;g.fillStyle=`rgba(255,200,140,${.5*(1-u)})`;g.beginPath();g.arc(470-u*420-R(i)*80,1620-R(i+4)*90*u,10+26*u*R(i+8),0,7);g.fill()}};
  if(!z2)cam(1.06+.05*beat(b),-.04+.015*Math.sin(b),beat(b)*.35+hit(b,32,2)*1.6,b,f,540,1150);else cam(2.02+.04*beat(b)+.12*p(b,36,39),.05,beat(b)*.22+hit(b,36)*.9,b,f,600,960);
  speed(b+7,7,'#fff0d8',z2?1450:1500,1800);
  if(!z2){txt(t,dice('F',0,1,[1]),400,240);const m=cl(p(b,32.6,36)),sec=Math.floor(m*600);g.save();g.translate(W/2,545);g.scale(1+.06*beat(b),1+.06*beat(b));g.fillStyle=NK;rr(-190,-76,380,136,68);g.fill();g.strokeStyle=OR;g.lineWidth=8;g.stroke();g.fillStyle=CR;g.font='100px Anton';g.textAlign='center';g.textBaseline='middle';g.fillText(String(Math.floor(sec/60)).padStart(2,'0')+':'+String(sec%60).padStart(2,'0'),0,-4);g.restore()}
  else txt(t,dice('F2',0,3,[3]),360,200);
}],
[39,41,b=>{ // 9 · charco
  bg('#ff9a4d','#2a1430');sun(540,760,260);g.fillStyle='#1c1024';g.fillRect(-300,1400,W+600,900);const G=g.createLinearGradient(0,1400,0,1800);G.addColorStop(0,'#ffb870');G.addColorStop(1,'#8a3a3a');g.fillStyle=G;g.beginPath();g.ellipse(540,1520,620,120,0,0,7);g.fill();
  const at=39.45,d=eo(p(b,39,at)),t=Math.max(0,(b-at)*B)*.8;cam(1.05+.14*p(b,at,41),-.04,hit(b,at,1.4)*1.6,b,()=>{for(let r=0;r<4;r++){const q=t*900-r*110;if(q>0){g.strokeStyle=`rgba(255,240,215,${cl(1-q/900)})`;g.lineWidth=12;g.beginPath();g.ellipse(560,1510,q,q*.2,0,0,7);g.stroke()}}
    g.save();g.translate(250,mix(640,1270,d));g.rotate(mix(-.35,.04,d));g.scale(.72,.72);g.fillStyle=TI;g.beginPath();g.moveTo(-10,-1700);g.lineTo(480,-1700);g.lineTo(318,-120);g.lineTo(48,-110);g.fill();g.strokeStyle=OR2;g.lineWidth=10;g.beginPath();g.moveTo(480,-1700);g.lineTo(318,-120);g.stroke();zapa();g.restore();
    if(b>at)for(let i=0;i<100;i++){const s=R(i)>.5?1:-1,a=.25+1.15*R(i+30),v=600+1500*R(i+60),x=560+s*(220+Math.cos(a)*v*t),y=1500-Math.sin(a)*v*1.25*t+1500*t*t,r=5+24*R(i+90);if(y<1540){g.fillStyle=['#fff3e4','#ffd796',OR2][i%3];g.beginPath();g.ellipse(x,y,r*.7,r*1.25,-s*a,0,7);g.fill()}}});
}],
[41,47.5,(b,t)=>{ // 10 · escaleras: "El cambio no empieza el lunes ni el día uno."
  bg('#161b33','#c9502a');sun(850,600,150);const q=(b-41)*B,a1=bw('G',5,1)-.12,a2=bw('G',9,1)-.25,sw=300,shh=170,v=1000*q;cam(1.3+.04*beat(b),.03,beat(b)*.22+hit(b,a1,1.3)*1.5+hit(b,a2,1.6)*1.9,b,()=>{
    city(v*.25,1500,700,'#3b2440','rgba(255,180,100,.5)',22);const ox=v%sw,oy=ox*shh/sw;g.save();g.translate(-ox,oy);for(let i=-3;i<8;i++){const x=i*sw,y=1700-i*shh;g.fillStyle='#0e1020';g.fillRect(x,y,sw+3,1800);g.fillStyle=OR;g.fillRect(x,y,sw+3,14);g.fillStyle='#1b2038';g.fillRect(x,y+14,16,shh)}g.restore();
    const ph=b*Math.PI,P=run(ph,.3),gx=430,gy=1700-(gx/sw)*shh-240,hoja=(at,A,N_,o)=>{const cx=gx+(at-b)*B*1000+150,cy=1700-(cx/sw)*shh-260;if(b<at&&cx<1500)sheet(cx,cy,430,500,A,N_,.04*Math.sin(b*6),1,1,o)};
    hoja(a2,'ENERO','1');hoja(a1,'LUNES','4');guy(gx,gy+P.bob,1.24,P,{foto:cabeza(t,null,.03*Math.sin(ph*2)-.05)});
    [[a1,31],[a2,77]].forEach(([at,sd])=>{if(b>=at)shards(b,at,56,gx+150,gy-200,2200,[CR,OR,'#fff'],sd,1000)})},470,1080);
  const s2=t>=tw('G',6)-.03;if(!s2){txt(t,dice('G',0,3),300,150);txt(t,dice('G',4,5,[5]),485,200)}else txt(t,dice('G',6,9,[8,9]),330,180);
}],
[47.5,53.5,(b,t)=>{ // 11 · NEOX: "Empieza en los próximos cinco minutos." El sol es un reloj
  bg('#ff7a2f','#ffd08a');rayos(540,900,b,20,`rgba(255,246,220,${.17+.14*beat(b)})`,.07);const r=455+10*beat(b),k=io(p(t,tw('G2',4)-.05,tw('G2',5,1)+.1));
  cam(1+.04*p(b,47.5,53.5)+.06*hit(b,bw('G2',4),1),-.012,beat(b)*.15+hit(b,bw('G2',4),1)*.9,b,()=>{
    g.fillStyle='#ffe9c4';g.beginPath();g.arc(540,900,r,0,7);g.fill();g.fillStyle='rgba(255,122,47,.55)';g.beginPath();g.moveTo(540,900);g.arc(540,900,r,-Math.PI/2,-Math.PI/2+k*Math.PI/6*5+.001);g.fill();for(let i=0;i<60;i++){g.save();g.translate(540,900);g.rotate(i*Math.PI/30);g.fillStyle=NK;g.fillRect(i%5?-3:-7,-r+14,i%5?6:14,i%5?22:46);g.restore()}
    g.save();g.translate(540,900);g.rotate(k*Math.PI/6*5);g.fillStyle=NK;rr(-9,-r+30,18,r-30,9);g.fill();g.restore();
    neox(t,{x:540,y:1362,s:4.25,borde:3.2,sombra:[16,22,.3]})},540,900);
  txt(t,dice('G2',0,0),268,205,{col:NK,sh:0});txt(t,dice('G2',1,3),392,112,{col:NK,sh:0,max:760});txt(t,dice('G2',4,5,[5]),1500,205,{col:'#fff8ea',hi:OR,shc:'rgba(0,0,0,.75)'});
}],
[53.5,64,(b,t)=>{ // 12 · cierre: "¿Empiezas hoy? Escribe HOY."
  const f2=b>=56.5,at=bw('H3',0),h=b>=at;if(!f2){bg('#1c2238',NK);rayos(540,900,b,16,`rgba(255,122,47,${.07+.07*beat(b)})`,.06);
    cam(1.02+.05*p(b,53.5,56.5)+.05*hit(b,bw('H',1),1),.015,beat(b)*.12+hit(b,bw('H',1),1)*.6,b,()=>{g.save();g.globalAlpha=.9;g.font='1150px Anton';g.textAlign='center';g.textBaseline='middle';g.fillStyle='rgba(255,122,47,.20)';g.translate(860,900);g.rotate(.12+.03*Math.sin(b*2));g.fillText('?',0,0);g.restore();neox(t,{x:520,y:1450,s:4.9,borde:3.2,sombra:[18,24,.45]})},540,1000);
    txt(t,dice('H',0,0),300,190);txt(t,dice('H',1,1,[1]),510,235);return}
  bg(h?OR:'#1c2238',h?'#e8590f':NK);if(h){g.save();g.translate(540,850);for(let i=0;i<4;i++){const q=((b-at)*.5+i*.25)%1;g.strokeStyle=`rgba(255,240,215,${.5*(1-q)})`;g.lineWidth=26*(1-q);g.beginPath();g.arc(0,0,300+q*1100,0,7);g.stroke()}g.restore()}
  const pu=h?1+.022*beat(b):1;cam((1+.03*p(b,56.5,59))*pu,0,(h?hit(b,at,1.6)*2:0)+.12*beat(b),b,()=>{
    const cy=842,alt=606,k=h?back(p(b,at,at+.45)):0;
    if(h){g.font='706px Anton';g.textAlign='center';g.textBaseline='alphabetic';[['H',190,-1],['Y',898,1]].forEach(([c,x,s])=>{g.save();g.translate(mix(x+s*700,x,k),cy+alt/2);g.fillStyle='rgba(0,0,0,.28)';g.fillText(c,14,18);g.fillStyle='#fff8ea';g.fillText(c,0,0);g.restore()});
      g.save();g.translate(540,cy);g.scale(mix(1.9,1,k),mix(1.9,1,k));g.strokeStyle='rgba(0,0,0,.28)';g.lineWidth=88;g.beginPath();g.ellipse(14,18,196,alt/2-44,0,0,7);g.stroke();g.fillStyle='#ffb066';g.beginPath();g.ellipse(0,0,196,alt/2-44,0,0,7);g.fill();g.strokeStyle='#fff8ea';g.beginPath();g.ellipse(0,0,196,alt/2-44,0,0,7);g.stroke();g.restore()}
    neox(t,{x:540,y:1150,s:3.05,borde:3.4,sombra:[12,16,.35]},b>at+1.5?(e=>{const k=io(p(b,at+1.5,at+2.3)),o={};for(const c in e.boca)o[c]=e.boca[c]*(1-k);o.I=(o.I||0)+.55*k;o.E=(o.E||0)+.2*k;return{boca:o,CEJAS:mix(e.CEJAS,.35,k)}})(estado(t)):null);
    g.fillStyle=h?NK:'#0a0c14';g.beginPath();g.moveTo(-300,1530);g.lineTo(W+300,1530);g.lineTo(W+300,H+300);g.lineTo(-300,H+300);g.fill();g.fillStyle=h?'#fff8ea':OR;g.fillRect(-300,1530,W+600,10);
    if(h)for(let i=0;i<9;i++){const b0=at+.7+i*.45,q=(b-b0)*B;if(q>0&&q<2.4){const x=i%2?170+90*R(i):880-110*R(i+4),y=1560-430*q-60*R(i),s=back(cl(q/.18))*(1-p(q,1.9,2.4))*(.8+.35*R(i+9));g.save();g.translate(x+18*Math.sin(q*4+i),y);g.scale(s,s);g.fillStyle='rgba(0,0,0,.22)';rr(-88,-44,190,104,40);g.fill();g.fillStyle='#fff8ea';rr(-95,-54,190,104,40);g.fill();g.beginPath();g.moveTo(-40,44);g.lineTo(-62,82);g.lineTo(2,46);g.fill();g.fillStyle=NK;g.font='64px Anton';g.textAlign='center';g.textBaseline='middle';g.fillText('HOY',0,0);g.restore()}}},540,900);
  txt(t,dice('H2',0,0),400,215,h?{col:NK,sh:0}:{});
}]];
// grano y viñeta
const N=document.createElement('canvas');N.width=N.height=256;{const n=N.getContext('2d'),d=n.createImageData(256,256);for(let i=0;i<d.data.length;i+=4){const v=R(i)*255;d.data[i]=d.data[i+1]=d.data[i+2]=v;d.data[i+3]=11}n.putImageData(d,0,0)}
const SINF=new Set([32]);
function draw(t){const b=Math.min(63.999,t/B),s=SC.find(s=>b>=s[0]&&b<s[1]);g.save();g.globalAlpha=1;s[2](b,t);g.restore();const e=s[0]&&!SINF.has(s[0])?hit(b,s[0],.35):0;if(e>.03){g.fillStyle=`rgba(255,244,225,${.6*e})`;g.fillRect(0,0,W,H)}}
const A=document.createElement('canvas');A.width=W;A.height=H;const ag=A.getContext('2d');const VI=ag.createRadialGradient(540,960,640,540,960,1280);VI.addColorStop(0,'rgba(0,0,0,0)');VI.addColorStop(1,'rgba(0,0,0,.36)');
window.frame=(i,q=4,z=.94)=>{for(let k=0;k<q;k++){draw(Math.max(0,(i+k/q*.5)/30));ag.globalAlpha=1/(k+1);ag.drawImage(cv,0,0)}ag.globalAlpha=1;ag.fillStyle=VI;ag.fillRect(0,0,W,H);const ox=Math.floor(R(i)*256),oy=Math.floor(R(i+5)*256);for(let x=-ox;x<W;x+=256)for(let y=-oy;y<H;y+=256)ag.drawImage(N,x,y);return A.toDataURL('image/jpeg',z)};
window.ready=Promise.all([document.fonts.load('100px Anton'),Neox.crea().then(n=>nx=n)]).then(()=>1);
