# repair: every positive review that names Visage or P.T., with context
import json,re,sys
sys.stdout.reconfigure(encoding='utf-8')
R=[json.loads(l) for l in open('D:/Omar Games/games/044-madison/_work/reviews/raw.jsonl',encoding='utf-8')]
v=re.compile(r'visage|visaje|визаж|비사지|ヴィサージュ|面容|面貌',re.I)
p=re.compile(r'(?<![A-Za-z0-9])(P\.T\.?|PT|p\.t\.?)(?![A-Za-z0-9])|(?i:silent ?hills|playable teaser)')
lo,hi=int(sys.argv[1]),int(sys.argv[2])
hits=[]
for r in R:
    n=r.get('n','')
    if not n.startswith('P'): continue
    t=r['text'].replace('\n',' ')
    m=v.search(t) or p.search(t)
    if m: hits.append((n,r['language'][:3],t,m))
print('total',len(hits))
for n,l,t,m in hits[lo:hi]:
    a=max(0,m.start()-130); b=m.end()+110
    print(n,l,'|',t[a:b])
