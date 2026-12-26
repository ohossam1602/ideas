import json,re,sys
rows=[json.loads(l) for l in open('D:/Omar Games/games/025-espresso-tycoon/_work/reviews/raw.jsonl',encoding='utf-8')]
d={r.get('n'):r for r in rows}
w=int(sys.argv[1])
for a in sys.argv[2:]:
    n,p=a.split(':',1)
    t=re.sub(r'\s+',' ',d[n]['text'])
    m=re.search(p,t,re.I) if p else None
    if p and m: print(n,d[n].get('helpful'),'|',t[max(0,m.start()-w):m.end()+w])
    else: print(n,d[n].get('helpful'),'|',t[:2*w], '' if p=='' else '(pattern not found)')
