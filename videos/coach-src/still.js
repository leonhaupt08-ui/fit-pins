const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:540,height:960},deviceScaleFactor:1});
p.on('console',m=>console.log('C:',m.text()));p.on('pageerror',e=>console.log('E:',e.message));
await p.goto('http://localhost:8765/scene.html');await p.waitForFunction('window.ready');
const pose=process.argv[2]||'idle',shot=process.argv[3]||'med';
await p.evaluate(([pose,shot])=>{setupScene({poses:[{t:0,p:pose}],phoneVis:()=>pose==='phone',mouth:()=>0.5,listening:()=>pose==='phone',brow:()=>pose==='phone'?0.8:0,shot:()=>({s:shot,t:0}),ui:()=>{}});renderAt(1)},[pose,shot]);
await p.waitForTimeout(300);await p.screenshot({path:`still_${pose}_${shot}.png`});await b.close();})();
