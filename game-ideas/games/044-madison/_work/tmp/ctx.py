# show the words round a match in the reviews: ctx.py REGEX [width] [kind]
import json,re,sys
sys.stdout.reconfigure(encoding='utf-8')
rx=re.compile(sys.argv[1],re.I); w=int(sys.argv[2]) if len(sys.argv)>2 else 90; k=sys.argv[3] if len(sys.argv)>3 else ''
R=[json.loads(l) for l in open('D:/Omar Games/games/044-madison/_work/reviews/raw.jsonl',encoding='utf-8')]
c=0
for r in R:
    n=r.get('n') or '--'
    if k and not n.startswith(k): continue
    m=rx.search(r['text'])
    if m:
        c+=1
        s=max(0,m.start()-w); print(n,r['language'][:4],'|',r['text'][s:m.end()+w].replace('\n',' '))
print(c,'reviews')
