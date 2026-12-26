# ctx.py N345:regex N489:regex ... : text around the match
import json,sys,io,re
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8')
d={}
for l in open('D:/Omar Games/games/001-supermarket-simulator/_work/reviews/raw.jsonl',encoding='utf-8'):
    j=json.loads(l); d[j['n']]=j
W=int(__import__('os').environ.get('W','300'))
for a in sys.argv[1:]:
    n,_,p=a.partition(':')
    t=d[n]['text'].replace('\n',' / ')
    m=re.search(p,t,re.I) if p else None
    i=max(0,(m.start() if m else 0)-W//2)
    print(f"[{n}] ...{t[i:i+W]}")
