window.setupData=function(D){
 const card=document.getElementById('card'),cap=document.getElementById('cap'),end=document.getElementById('end');
 const inI=(arr,t)=>arr.find(a=>t>=a[0]&&t<a[1]);
 setupScene({poses:D.poses,
  phoneVis:t=>!!inI(D.phone,t),
  mouth:t=>{const i=Math.floor(t*30);return D.env[i]||0},
  listening:t=>!!inI(D.listen,t),
  brow:t=>{const b=inI(D.brow,t);return b?b[2]:0},
  shot:t=>{let s=D.shots[0];for(const x of D.shots)if(x.t<=t)s=x;return s},
  ui:t=>{
   const c=D.cards.find(c=>t>=c.t0&&t<c.t1);
   if(c){card.style.display='block';document.getElementById('cav').textContent=c.ini;document.getElementById('cav').style.background=c.col;
    document.getElementById('cun').textContent=c.user;document.getElementById('clb').textContent=c.lb;document.getElementById('ctx').textContent=c.text;
    const k=Math.min(1,(t-c.t0)/0.22),o=Math.min(1,(c.t1-t)/0.15);const sc=k<1?0.6+0.4*(1-Math.pow(1-k,3))+0.06*Math.sin(k*Math.PI):1;
    card.style.transform=`translateX(-50%) scale(${sc})`;card.style.opacity=Math.min(k*2,o);}else card.style.display='none';
   if(t>=D.endT){end.style.display='block';const k=Math.min(1,(t-D.endT)/0.35);end.style.transform=`translateX(-50%) translateY(${(1-k)*60}px) scale(${0.85+0.15*k})`;end.style.opacity=k}else end.style.display='none';
   const w=D.words.findIndex(w=>t>=w.t0&&t<w.t1+0.25&&(D.words[D.words.indexOf(w)+1]?t<D.words[D.words.indexOf(w)+1].t0:true));
   if(w>=0){const g=D.words[w].g;const grp=D.words.filter(x=>x.g===g);cap.innerHTML=grp.map(x=>x===D.words[w]?`<b>${x.w}</b>`:x.w).join(' ');cap.style.top=(D.capTop(t))+'px'}else cap.innerHTML='';
  }});
 D.capTop=t=>(t>=D.endT?800:700);
};
