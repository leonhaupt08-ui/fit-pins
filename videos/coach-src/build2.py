# usage: build2.py ep.json vo.mp3 res.json  -> writes <key>.wav, <key>_tl.json
import json,sys,subprocess,numpy as np,wave
ep=json.load(open(sys.argv[1]));vo=sys.argv[2];turns=json.load(open(sys.argv[3]))['turns'];R=44100;key=ep['key']
raw=subprocess.run(['ffmpeg','-v','error','-i',vo,'-f','s16le','-ac','1','-ar',str(R),'-'],capture_output=True).stdout
V=np.frombuffer(raw,'<i2').astype(np.float32)/32768
cast=ep['cast'];lines=ep['lines'];assert len(lines)==len(turns),(len(lines),len(turns))
ch={k:dict(poses=[{'t':0,'p':c.get('pose','idle')}],act=[],env=[],phone=[],look=[],brow=[]) for k,c in cast.items()}
for k,c in cast.items():
    if c.get('act'):ch[k]['act'].append([0,999,c['act']])
shots=[];cards=[];stamps=[];words=[];g=0;place=[];t=0.25
host=ep.get('host',list(cast)[0])
for i,(ln,tu) in enumerate(zip(lines,turns)):
    d=tu['durationSeconds'];w=ln['who'];pre=ln.get('pre',0)
    t+=pre
    for a in ln.get('acts',[]):ch[a['who']]['act'].append([t-pre,t+d+a.get('extra',0.4),a['act']])
    for p in ln.get('poses',[]):ch[p.get('who',w)]['poses'].append({'t':t+p.get('at',0)*d,'p':p['p']})
    if ln.get('phone'):ch[w]['phone'].append([t-0.05,t+d+0.15]);ch[w]['poses'].append({'t':t-0.05,'p':'phone'})
    if ln.get('brow') is not None:ch[w]['brow'].append([t,t+d,ln['brow']])
    if ln.get('card'):c=dict(ln['card']);c['t0']=t-0.1-pre;c['t1']=t+d+ln['card'].get('hold',0.3);c.pop('hold',None);cards.append(c)
    if ln.get('stamp'):s=dict(ln['stamp']);s['t0']=t+s.get('at',0.5)*d;s['t1']=t+d+0.35;stamps.append(s)
    # others look at speaker
    if w in cast:
        for k,c in cast.items():
            if k!=w and not ln.get('noLook'):
                dx=cast[w].get('x',0)-c.get('x',0);ch[k]['look'].append([t,t+d,max(-0.5,min(0.5,dx*0.35)),0])
    sx=cast[ln.get('focus',w)].get('x',0) if ln.get('focus',w) in cast else 0
    sh=ln.get('shot','med');shots.append({'t':t-pre,'s':sh,'x':0 if sh=='wide' else sx})
    place.append((i,t))
    ws=ln['text'].replace('[laughs]','').replace('[sighs]','').split();L=[len(x)+2 for x in ws];tot=sum(L);acc=t
    for k2,(x,l) in enumerate(zip(ws,L)):
        if k2%3==0:g+=1
        dd=d*l/tot;words.append(dict(w=x,t0=acc,t1=acc+dd,g=g));acc+=dd
    t+=d+ln.get('gap',0.32)
last=place[-1][1];endT=last+turns[-1]['durationSeconds']*0.3
ch[host]['poses'].append({'t':t,'p':'thumbs'})
total=t+2.0
A=np.zeros(int((total+1)*R),np.float32)
for k in ch:ch[k]['env']=np.zeros(int(total*30)+2)
for i,dst in place:
    a=int(turns[i]['startSeconds']*R);b=a+int(turns[i]['durationSeconds']*R);seg=V[a:b];j=int(dst*R);A[j:j+len(seg)]+=seg[:len(A)-j]
    w=lines[i]['who']
    if w in ch:
        e=ch[w]['env']
        for f in range(int(len(seg)/R*30)):
            s=seg[int(f*R/30):int((f+1)*R/30)];e[int(dst*30)+f]=min(1,float(np.sqrt(np.mean(s**2)))*7)
for k in ch:ch[k]['env']=np.convolve(ch[k]['env'],[0.25,0.5,0.25],'same').round(3).tolist()
# music
rng=np.random.default_rng(len(key));bpm=ep.get('bpm',104);beat=60/bpm;M=np.zeros_like(A)
keys={'C':[[261.6,329.6,392.0],[220.0,261.6,329.6],[174.6,220.0,261.6],[196.0,246.9,293.7]],
      'G':[[196.0,246.9,293.7],[164.8,196.0,246.9],[130.8,164.8,196.0],[146.8,185.0,220.0]],
      'F':[[174.6,220.0,261.6],[146.8,174.6,220.0],[233.1,293.7,349.2],[130.8,164.8,196.0]]}
chords=keys[ep.get('key_music','C')]
for b in range(int(total/beat)+2):
    t0=b*beat;j=int(t0*R);c3=chords[(b//4)%4];n=int(0.18*R);x=np.arange(n)/R
    if b%2==0:k_=np.sin(2*np.pi*(55+90*np.exp(-x*30))*x)*np.exp(-x*18)*0.5;M[j:j+n]+=k_[:len(M[j:j+n])]
    for h in range(2):
        jj=int((t0+h*beat/2)*R);n2=int(0.22*R);x2=np.arange(n2)/R;f=c3[(b*2+h)%3]*2
        pl=np.sin(2*np.pi*f*x2)*np.exp(-x2*14)*0.18+np.sin(2*np.pi*f*2*x2)*np.exp(-x2*20)*0.05;M[jj:jj+n2]+=pl[:len(M[jj:jj+n2])]
    bn=int(beat*R*0.9);xb=np.arange(bn)/R;bs=np.sin(2*np.pi*c3[0]/2*xb)*np.exp(-xb*4)*0.25;M[j:j+bn]+=bs[:len(M[j:j+bn])]
    if b%2==1:n3=int(0.08*R);sn=rng.standard_normal(n3)*np.exp(-np.arange(n3)/R*40)*0.12;M[j:j+n3]+=sn[:len(M[j:j+n3])]
M=M/(np.abs(M).max()+1e-6)*0.11;tt=np.arange(len(A))/R;A=A*0.95+M*np.clip((total+0.5-tt)/1.5,0,1)
A=np.clip(A,-1,1);wv=wave.open(key+'.wav','wb');wv.setnchannels(1);wv.setsampwidth(2);wv.setframerate(R);wv.writeframes((A*32000).astype('<i2').tobytes());wv.close()
json.dump(dict(world=dict(set=ep['set'],cast=cast,sign=ep['sign'],signIcons=ep.get('signIcons','❌ ❌ ❌')),tl=dict(ch=ch,shots=shots,cards=cards,stamps=stamps,words=words,endT=endT),total=total),open(key+'_tl.json','w'))
print(key,'total',round(total,1))
