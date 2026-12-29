import json,re,collections,os
R=[json.loads(l) for l in open('reviews/raw.jsonl')]
def clean(t):
    t=re.sub(r'\[/?[a-z0-9]+(=[^\]]*)?\]',' ',t)
    t=re.sub(r'https?://\S+','',t)
    t=re.sub(r'[\u2500-\u28ff\ufe0f]+',' ',t)
    t=re.sub(r'([^\w\s])\1{2,}',r'\1\1',t)
    t=re.sub(r'(\w)\1{4,}',r'\1\1\1',t)
    t=re.sub(r'(.{2,30}?)\1{3,}',r'\1\1',t)
    return re.sub(r'\s+',' ',t).strip()
# repeated review bodies
seen={};S=collections.Counter();C=collections.Counter()
out={'N':[],'P':[]}
for r in R:
    c=clean(r['text']);k=c[:200]
    if len(c)>200 and k in seen: c='(same text as '+seen[k]+')'
    else: seen[k]=r['n']
    S[r['language']]+=len(c);C[r['language']]+=1
    out[r['n'][0]].append(f"[{r['n']} {r['date'][:7]} {r['hours_then']:.0f}h {r['language'][:4]}] {c}")
print(sum(S.values()));print(S.most_common(12))
os.makedirs('tmp/full',exist_ok=True)
def w(x):  # rough tokens
    a=sum(ord(ch)>0x2e80 for ch in x);b=sum(0x370<ord(ch)<=0x2e80 for ch in x)
    return a*1.0+b/2.3+(len(x)-a-b)/4.2
tot=0
for kind in 'NP':
    p=[];s=0;i=1
    def fl():
        global tot
        open(f'tmp/full/{kind}{i:02d}.txt','w').write('\n'.join(p))
    for x in out[kind]:
        if s+w(x)>23000 and p: fl();tot+=s;p=[];s=0;i+=1
        p.append('\n'.join(x[j:j+1500] for j in range(0,len(x),1500)));s+=w(x)
    fl();tot+=s
    print(kind,i)
print('tokens',tot)
long=sorted(R,key=lambda r:-len(clean(r['text'])))[:15];print([(r['n'],r['language'],len(clean(r['text']))) for r in long])
