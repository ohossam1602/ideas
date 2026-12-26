import json,sys,re
sys.stdout.reconfigure(encoding='utf-8')
L=[json.loads(x) for x in open('D:/Omar Games/games/039-little-nightmares/_work/reviews/raw.jsonl',encoding='utf-8')]
d={str(r['n']):r for r in L}
n=int(sys.argv[1])
for w in sys.argv[2:]:
    r=d.get(w)
    if not r: print(w,'MISSING'); continue
    t=r.get('text','').replace('\n',' / ')
    print(w, r['kind'][:3], r['date'], 'help',r.get('helpful'),'h',r.get('hours_then'),r.get('language'),'|',t[:n])
