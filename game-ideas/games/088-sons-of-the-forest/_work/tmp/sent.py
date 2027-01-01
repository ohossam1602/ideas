import json,re,sys
kind=sys.argv[1]; pat=re.compile(sys.argv[2],re.I); mx=int(sys.argv[3])
out=[]
for l in open('reviews/raw.jsonl',encoding='utf-8'):
    d=json.loads(l)
    if d['language']!='english' or d['kind']!=kind: continue
    for s in re.split(r'(?<=[.!?])\s+|\n+',d['text']):
        n=len(s.split())
        if 7<=n<=30 and pat.search(s): out.append((d['helpful'],d['n'],d['date'][:7],s.strip()))
out.sort(key=lambda x:-x[0]); seen=set(); c=0
for h,n,dt,s in out:
    if n in seen: continue
    seen.add(n); print(n,dt,'+%d'%h,s); c+=1
    if c>=mx: break
