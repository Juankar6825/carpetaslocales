// node render.js salida [frame,frame,...]  (sin lista: los 900)
const{chromium}=require('playwright'),fs=require('fs'),path=require('path');
(async()=>{const out=process.argv[2],only=process.argv[3];fs.mkdirSync(out,{recursive:true});const L=only?only.split(',').map(Number):[...Array(900).keys()],b=await chromium.launch(),n=only?1:4;
await Promise.all([...Array(n).keys()].map(async w=>{const p=await b.newPage();p.on('pageerror',e=>console.log('ERR',e.message));await p.goto('file://'+path.join(__dirname,'escena.html'));await p.evaluate(()=>window.ready);
for(let j=w;j<L.length;j+=n){const d=await p.evaluate(i=>window.frame(i),L[j]);fs.writeFileSync(`${out}/f${String(L[j]).padStart(4,'0')}.jpg`,Buffer.from(d.split(',')[1],'base64'))}}));await b.close()})()
