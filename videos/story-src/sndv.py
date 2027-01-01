import json,sys,wave,numpy as np
k=sys.argv[1];I=json.load(open(k+'v_snd.json'));R=44100
V=np.load(k+'_voice.npy');a=np.zeros(max(len(V),int(I['total']*R)+R));a[:len(V)]+=V*0.95
def pop(f0,f1,d=0.09,v=.18):
    t=np.arange(int(d*R))/R; f=f1+(f0-f1)*np.exp(-t*45); return v*np.sin(2*np.pi*np.cumsum(f)/R)*np.exp(-t*38)
S={}  # no message pops (owner request 02.01.)
for kk,t in I['sounds']:
    if kk in S: s=S[kk];i=int(t*R)-int(.05*R);a[i:i+len(s)]+=s
a=np.clip(a,-1,1);w=wave.open(k+'v.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(R);w.writeframes((a*32000).astype('<i2').tobytes());w.close()
