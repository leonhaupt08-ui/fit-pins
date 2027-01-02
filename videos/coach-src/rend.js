const {chromium}=require('playwright');const fs=require('fs');
const D=JSON.parse(fs.readFileSync('tl.json'));
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:540,height:960},deviceScaleFactor:2});
p.on('pageerror',e=>console.log('E:',e.message));
await p.goto('http://localhost:8765/scene.html');await p.waitForFunction('window.ready');
await p.evaluate(d=>setupData(d),D);await p.waitForTimeout(300);
fs.rmSync('fr',{recursive:true,force:true});fs.mkdirSync('fr');
const n=Math.ceil(D.total*30),only=process.argv[2]?process.argv[2].split(',').map(Number):null;
for(let i=0;i<n;i++){if(only&&!only.includes(i))continue;await p.evaluate(t=>renderAt(t),i/30);await p.screenshot({path:`fr/${String(i).padStart(5,'0')}.jpg`,type:'jpeg',quality:90});}
console.log('frames',n);await b.close();})();
