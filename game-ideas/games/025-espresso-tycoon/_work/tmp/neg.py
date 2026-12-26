import json,re,sys
rows=[json.loads(l) for l in open('D:/Omar Games/games/025-espresso-tycoon/_work/reviews/raw.jsonl',encoding='utf-8')]
d={r['n']:r for r in rows if (r.get('n') or '').startswith('N')}
a,b=int(sys.argv[1]),int(sys.argv[2])
for i in range(a,b+1):
    r=d.get('N%d'%i)
    if not r: continue
    t=re.sub(r'\s+',' ',r['text'])
    print('[N%d h%s]'%(i,r.get('helpful') or 0), t[:1100]+(' [...]' if len(t)>1100 else ''))
