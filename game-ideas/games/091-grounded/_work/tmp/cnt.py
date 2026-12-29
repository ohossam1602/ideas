import json,re,sys
base='/home/user/gmwork/games/091-grounded/_work/'
R=[]
for l in open(base+'reviews/raw.jsonl',encoding='utf8'):
    d=json.loads(l); R.append((d['n'],re.sub(r'\s+',' ',d.get('text') or d.get('review') or '')))
for pat in sys.argv[1:]:
    rx=re.compile(pat,re.I)
    p=[n for n,t in R if n[:1]=='P' and rx.search(t)]; q=[n for n,t in R if n[:1]=='N' and rx.search(t)]
    print(f'P {len(p):4d}  N {len(q):4d}  {pat[:90]}   {" ".join(p[:6])} | {" ".join(q[:6])}')
