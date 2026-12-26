import json,sys,re
sys.stdout.reconfigure(encoding='utf-8')
L=[json.loads(x) for x in open('D:/Omar Games/games/039-little-nightmares/_work/reviews/raw.jsonl',encoding='utf-8')]
d={r['n']:r for r in L}
W=int(sys.argv[1])
for spec in sys.argv[2:]:
    n,_,kw=spec.partition('=')
    r=d.get(n)
    if not r: print(n,'MISSING'); continue
    t=r['text'].replace('\n',' ')
    m=re.search(kw,t,re.I) if kw else None
    s=max(0,m.start()-W//2) if m else 0
    print(n,r['language'][:4],('' if m or not kw else '[NOKW] ')+t[s:s+W])
