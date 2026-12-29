import json,re,sys
base='/home/user/gmwork/games/091-grounded/_work/'
R=[]
for l in open(base+'reviews/raw.jsonl',encoding='utf8'):
    d=json.loads(l); t=re.sub(r'\s+',' ',d.get('text') or d.get('review') or '')
    R.append((d['n'],t))
w=int(sys.argv[1]); mx=int(sys.argv[2])
for pat in sys.argv[3:]:
    rx=re.compile(pat,re.I); hits=[];c=0
    for n,t in R:
        m=list(rx.finditer(t))
        if m:
            c+=1
            x=m[0]; hits.append(f'{n}: …{t[max(0,x.start()-w):x.end()+w]}…')
    print(f'## {pat}: {c} reviews')
    step=max(1,len(hits)//mx) if mx else 1
    for h in hits[::step][:mx]: print('  ',h)
