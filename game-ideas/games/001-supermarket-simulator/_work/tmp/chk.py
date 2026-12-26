import sys,io
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding="utf-8")
import json,re,sys
R=[json.loads(l) for l in open('reviews/raw.jsonl',encoding='utf-8')]
def find(rx,kind=None,show=6,w=60):
    p=re.compile(rx,re.I)
    hits=[r for r in R if (kind is None or r['kind']==kind) and p.search(r['text'])]
    print(f"== /{rx}/ {kind or ''}: {len(hits)} reviews; e.g.", ' '.join(r['n'] for r in hits[:14]))
    for r in hits[:show]:
        m=p.search(r['text']); a=max(0,m.start()-w); print('  ',r['n'],r['text'][a:m.end()+w].replace('\n',' '))
N={r['n']:r for r in R}
def show(ids,limit=900):
    for i in ids:
        r=N.get(i)
        if not r: print(i,'MISSING'); continue
        t=r['text'].replace('\n',' ')
        print(f"{i} [{r['date']} h={r['hours_then']} helpful={r['helpful']} {r['language']}] {t[:limit]}")
