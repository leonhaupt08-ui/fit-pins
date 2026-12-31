import json,sys,wave,numpy as np
key=sys.argv[1];I=json.load(open(key+'_snd.json'));R=44100
a=np.zeros(int(I['total']*R)+R)
def pop(f0,f1,d=0.09,v=.35):
    t=np.arange(int(d*R))/R; f=f1+(f0-f1)*np.exp(-t*45)
    return v*np.sin(2*np.pi*np.cumsum(f)/R)*np.exp(-t*38)
def whoosh(d=.6,v=.25):
    n=int(d*R);x=np.random.randn(n);x=np.convolve(x,np.ones(30)/30,'same');env=np.sin(np.pi*np.arange(n)/n)**2
    return v*x*env/np.abs(x).max()
S={'me':pop(1500,900),'them':pop(1000,600),'card':whoosh(),'end':whoosh(.8,.3)}
for k,t in I['sounds']:
    s=S[k];i=int(t*R);a[i:i+len(s)]+=s
a=np.clip(a,-1,1);w=wave.open(key+'.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(R)
w.writeframes((a*32000).astype('<i2').tobytes());w.close()
