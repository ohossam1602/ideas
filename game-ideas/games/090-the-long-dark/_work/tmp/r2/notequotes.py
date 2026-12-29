import json,re
R={r['n']:r for r in json.load(open('tmp/r2/all.json'))}
nz=lambda s:re.sub(r'[\W_]+','',s.replace('♥','')).lower()
T={n:nz(r['text'] or '') for n,r in R.items()}
t=open('notes.md').read(); t=t.replace('\\"','”')
allt='|'.join(T.values()); k=b=0
for m in re.finditer(r'"([^"\n]{12,400})"',t):
    q=m[1]; parts=[nz(x) for x in re.split(r'\.\.\.|…|/',q)]; parts=[p for p in parts if len(p)>5]
    prev=re.findall(r'\b([NP]\d+)\b',t[max(0,m.start()-260):m.start()]); k+=1
    if not parts: continue
    if prev and all(p in T.get(prev[-1],'') for p in parts): continue
    w=[n for n in R if all(p in T[n] for p in parts)]
    b+=1; print(prev[-1] if prev else '?','|',q[:110],'| found in',w[:4])
print('quotes',k,'to look at',b)
