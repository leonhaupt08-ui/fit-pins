import json,sys,subprocess,numpy as np,wave
k,vo,res=sys.argv[1],sys.argv[2],json.loads(open(sys.argv[3]).read())
st=json.load(open('stories.json'));s=st[k];idx=json.load(open(k+'_idx.json'))
turns=res['turns'];R=44100
raw=subprocess.run(['ffmpeg','-v','error','-i',vo,'-f','s16le','-ac','1','-ar',str(R),'-'],capture_output=True).stdout
V=np.frombuffer(raw,'<i2').astype(np.float32)/32768
ev2turn={e[1]:i for i,e in enumerate(idx) if e[0]=='ev'}
place=[];t=0.3
d0=turns[0]['durationSeconds'];place.append((0,t));t+=d0+0.35
times={};cardDur={}
for i,(kind,v) in enumerate(s['ev']):
    ti=ev2turn.get(i);dur=turns[ti]['durationSeconds'] if ti is not None else 0
    if kind=='card':
        times[i]=t;place.append((ti,t+0.25));cardDur[i]=dur+0.7;t+=dur+0.9;continue
    if kind in('them','img'):t+=0.6
    times[i]=t
    if ti is not None and dur>0: place.append((ti,t))
    if kind=='img': t+=2.0
    elif ti is None: t+=1.0
    elif dur==0: t+=0.55
    else: t+=dur+0.3
tEnd=t+0.3;te=len(turns)-1;place.append((te,tEnd+0.35));total=tEnd+0.35+turns[te]['durationSeconds']+1.2
s2=dict(s,times=[times.get(i,0) for i in range(len(s['ev']))],cardDur=[cardDur.get(i,0) for i in range(len(s['ev']))],tEnd=tEnd,total=total)
st[k+'v']=s2;json.dump(st,open('stories.json','w'),ensure_ascii=False,indent=1)
A=np.zeros(int((total+1)*R),np.float32)
for ti,dst in place:
    a=int(turns[ti]['startSeconds']*R);b=a+int(turns[ti]['durationSeconds']*R);seg=V[a:b];i=int(dst*R);A[i:i+len(seg)]+=seg
np.save(k+'_voice.npy',A);print(k,'total',round(total,1))
