// usage: node rend2.js <key> [frameList]
const {chromium}=require('playwright');const fs=require('fs');const key=process.argv[2];
const D=JSON.parse(fs.readFileSync(key+'_tl.json'));
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:540,height:960},deviceScaleFactor:2});
p.on('pageerror',e=>console.log('E:',e.message));
await p.goto('http://localhost:8765/scene2.html');await p.waitForFunction('window.ready');
await p.evaluate(d=>{setupWorld(d.world);setTL(d.tl)},D);await p.waitForTimeout(300);
const dir='fr_'+key;fs.rmSync(dir,{recursive:true,force:true});fs.mkdirSync(dir);
const n=Math.ceil(D.total*30),only=process.argv[3]?process.argv[3].split(',').map(Number):null;
for(let i=0;i<n;i++){if(only&&!only.includes(i))continue;await p.evaluate(t=>renderAt(t),i/30);await p.screenshot({path:`${dir}/${String(i).padStart(5,'0')}.jpg`,type:'jpeg',quality:90});}
console.log('frames',n);await b.close();})();
