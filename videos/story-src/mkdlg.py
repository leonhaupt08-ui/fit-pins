import json,re,sys
st=json.load(open('stories.json'));k=sys.argv[1];s=st[k]
emo=re.compile('[\U0001F000-\U0001FFFF\u2600-\u27BF\uFE0F\u200d]')
def clean(t):
    t=emo.sub('',t).replace('lbs','pounds').replace('…','...').strip()
    t=re.sub(r'\bi\b','I',t); t=re.sub(r"\bi'",'I\'',t)
    return t[:1].upper()+t[1:]
turns=[("Narrator",clean(s['hook']))]; idx=[('hook',None)]
for i,(t,v) in enumerate(s['ev']):
    if t in('me','them'):
        c=clean(v)
        if re.search('[A-Za-z0-9]',c): turns.append(("Me" if t=='me' else "Friend",c)); idx.append(('ev',i))
    elif t=='card': turns.append(("Narrator",clean(v))); idx.append(('ev',i))
turns.append(("Narrator","The 12-week gym plan for beginners. Link on my channel.")); idx.append(('end',None))
json.dump(idx,open(k+'_idx.json','w'))
print(json.dumps([{"speakerName":a,"text":b} for a,b in turns],ensure_ascii=False))
