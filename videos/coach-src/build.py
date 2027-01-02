import json,sys,subprocess,numpy as np,wave,re,math
vo,res=sys.argv[1],json.load(open(sys.argv[2]));R=44100
turns=res['turns']
raw=subprocess.run(['ffmpeg','-v','error','-i',vo,'-f','s16le','-ac','1','-ar',str(R),'-'],capture_output=True).stdout
V=np.frombuffer(raw,'<i2').astype(np.float32)/32768
spk=['Coach','Guy','Girl','Dude'];who=['C','A','C','B','C','D','C','C']
texts=["I'm reading your worst gym excuses!","I don't go to the gym because I don't know what to do there.","So you just stand next to the water fountain for an hour? Get a plan, champ!","I don't lift weights. I don't want to get bulky.","Bulky? I've been trying to get bulky for thirty years!","I'll start on Monday.","Which Monday?! You said that fifty-two times last year!","No more excuses. My 12-week gym plan tells you exactly what to do. Link on my channel!"]
cards={1:dict(user='@lost_in_the_gym',ini='L',col='#3b82f6',lb='EXCUSE #1',text='"I don\'t go to the gym because I don\'t know what to do there." 😩'),
 3:dict(user='@not_tryna_be_bulky',ini='N',col='#e0367a',lb='EXCUSE #2',text='"I don\'t lift weights. I don\'t want to get bulky." 🙅‍♀️'),
 5:dict(user='@monday_motivation',ini='M',col='#22a35a',lb='EXCUSE #3',text='"I\'ll start on Monday." 📅')}
gest={0:[(0,'wave')],2:[(0,'shrug'),(0.55,'point')],4:[(0,'self'),(0.45,'shrug')],6:[(0,'facepalm'),(0.6,'point')],7:[(0,'point'),(0.55,'thumbs')]}
place=[];t=0.25;poses=[{'t':0,'p':'idle'}];phone=[];listen=[];brow=[];shots=[];C=[];words=[];g=0
for i,tu in enumerate(turns):
    d=tu['durationSeconds'];w=who[i]
    if w!='C':
        if i in cards: C.append(dict(cards[i],t0=t-0.1,t1=None))
        poses.append({'t':t-0.05,'p':'phone'});phone.append([t-0.05,t+d+0.15]);listen.append([t-0.1,t+d+0.1]);brow.append([t,t+d+0.3,0.9])
        shots.append({'t':t-0.1,'s':'med'})
    else:
        if i>0 and who[i-1]!='C' and C: C[-1]['t1']=t+0.05
        shots.append({'t':t,'s':'close' if i in(2,4,6) else 'med'})
        for f,p in gest.get(i,[]): poses.append({'t':t+f*d,'p':p})
        if i in(4,6): brow.append([t,t+d*0.5,-0.6])
    place.append((i,t))
    ws=texts[i].split();L=[len(x)+2 for x in ws];tot=sum(L);acc=t
    for k,(x,l) in enumerate(zip(ws,L)):
        if k%3==0: g+=1
        dd=d*l/tot;words.append(dict(w=x,t0=acc,t1=acc+dd,g=g));acc+=dd
    t+=d+(0.35 if w=='C' else 0.3)
endT=place[7][1]+turns[7]['durationSeconds']*0.35
shots.append({'t':place[7][1],'s':'med'})
poses.append({'t':t,'p':'thumbs'})
total=t+2.2
A=np.zeros(int((total+1)*R),np.float32);env=np.zeros(int(total*30)+2)
for i,dst in place:
    a=int(turns[i]['startSeconds']*R);b=a+int(turns[i]['durationSeconds']*R);seg=V[a:b];j=int(dst*R);A[j:j+len(seg)]+=seg
    if who[i]=='C':
        for f in range(int(len(seg)/R*30)):
            s=seg[int(f*R/30):int((f+1)*R/30)];env[int(dst*30)+f]=min(1,np.sqrt(np.mean(s**2))*7)
env=np.convolve(env,[0.25,0.5,0.25],'same')
# music: simple bouncy loop
bpm=104;beat=60/bpm;tt=np.arange(len(A))/R;M=np.zeros_like(A)
chords=[[261.6,329.6,392.0],[220.0,261.6,329.6],[174.6,220.0,261.6],[196.0,246.9,293.7]]
nb=int(total/beat)+2
for b in range(nb):
    t0=b*beat;j=int(t0*R);ch=chords[(b//4)%4]
    n=int(0.18*R);x=np.arange(n)/R
    kick=np.sin(2*np.pi*(55+90*np.exp(-x*30))*x)*np.exp(-x*18)*(0.5 if b%2==0 else 0)
    M[j:j+n]+=kick[:len(M[j:j+n])]
    for h in range(2):
        jj=int((t0+h*beat/2)*R);n2=int(0.22*R);x2=np.arange(n2)/R;f=ch[(b*2+h)%3]*2
        pl=np.sin(2*np.pi*f*x2)*np.exp(-x2*14)*0.18+np.sin(2*np.pi*f*2*x2)*np.exp(-x2*20)*0.05
        M[jj:jj+n2]+=pl[:len(M[jj:jj+n2])]
    bn=int(beat*R*0.9);xb=np.arange(bn)/R;bass=np.sin(2*np.pi*ch[0]/2*xb)*np.exp(-xb*4)*0.25
    M[j:j+bn]+=bass[:len(M[j:j+bn])]
    if b%2==1:
        n3=int(0.08*R);sn=np.random.randn(n3)*np.exp(-np.arange(n3)/R*40)*0.12;M[j:j+n3]+=sn[:len(M[j:j+n3])]
M=M/ (np.abs(M).max()+1e-6)*0.11
fade=np.clip((total+0.5-tt)/1.5,0,1);A=A*0.95+M*fade
A=np.clip(A,-1,1);wv=wave.open('coach.wav','wb');wv.setnchannels(1);wv.setsampwidth(2);wv.setframerate(R);wv.writeframes((A*32000).astype('<i2').tobytes());wv.close()
json.dump(dict(poses=sorted(poses,key=lambda p:p['t']),phone=phone,listen=listen,brow=brow,shots=shots,cards=C,words=words,endT=endT,env=env.round(3).tolist(),total=total),open('tl.json','w'))
print('total',round(total,1))
