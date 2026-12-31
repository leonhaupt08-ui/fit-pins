const {chromium}=require('playwright');const fs=require('fs');
const key=process.argv[2];const S=JSON.parse(fs.readFileSync('stories.json'))[key];
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:540,height:960},deviceScaleFactor:2});
await p.goto('file://'+process.cwd()+'/chat.html');
const info=await p.evaluate(s=>setup(s),S);await p.waitForTimeout(500);
fs.writeFileSync(key+'_snd.json',JSON.stringify(info));
const dir='fr_'+key;fs.rmSync(dir,{recursive:true,force:true});fs.mkdirSync(dir);
const n=Math.ceil(info.total*30);
for(let i=0;i<n;i++){await p.evaluate(t=>render(t),i/30);
 await p.screenshot({path:`${dir}/${String(i).padStart(5,'0')}.jpg`,type:'jpeg',quality:90});}
console.log(key,n,info.total.toFixed(1));await b.close();})();
