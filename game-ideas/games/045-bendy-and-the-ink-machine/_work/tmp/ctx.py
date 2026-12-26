import json,re,sys,io
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8')
exec(open('tmp/cmp.py',encoding='utf-8').read().split("R=[")[0].split("names=")[1].join(["names=",""])) if False else None
src=open('tmp/cmp.py',encoding='utf-8').read()
s=src[src.index('names={'):src.index('R=[')]
exec(s)
R=[json.loads(l) for l in open('reviews/raw.jsonl',encoding='utf-8')]
want=dict(a.split('=') for a in sys.argv[1:])
for k,n in want.items():
    k=k.replace('_',' ')
    rx=re.compile(names[k],re.I)
    hit=[r for r in R if r.get('text') and rx.search(r['text'])]
    hit.sort(key=lambda r:(-(r['language']=='english'),-r['helpful']))
    print('=====',k,len(hit))
    for r in hit[:int(n)]:
        m=rx.search(r['text']); t=r['text'].replace('\n',' ')
        a=max(0,m.start()-170); b=min(len(t),m.end()+200)
        print(f"[{r['n']} {r['date'][:7]} {r['language'][:3]} +{r['helpful']}] ...{t[a:b]}...")
