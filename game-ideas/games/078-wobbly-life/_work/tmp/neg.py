import re,sys
sys.path.insert(0,'/home/user/gmwork/games/078-wobbly-life/_work/tmp')
import json,themes
R=[json.loads(l) for l in open('/home/user/gmwork/games/078-wobbly-life/_work/reviews/raw.jsonl',encoding='utf8')]
D={d['n']:d for d in R if d['n']}
key,mx,step,off=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4])
v=[v for k,v in themes.T.items() if k.startswith(key)][0]
s=sorted(set(map(int,v.split(','))))
rx=re.compile(sys.argv[5],re.I) if len(sys.argv)>5 else None
for i,x in enumerate(s):
    if i%step!=off: continue
    t=' '.join(D['N%d'%x]['text'].split())
    a=0
    if rx:
        m=rx.search(t); a=max(0,m.start()-mx//2) if m and len(t)>mx else 0
    print(f"N{x}: {t[a:a+mx]}")
print(len(s))
