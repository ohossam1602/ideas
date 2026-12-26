import json,re,sys
rows=[json.loads(l) for l in open('../../reviews/raw.jsonl',encoding='utf-8')]
def show(r,w=600):
    print(f"--- {r['n'] or '(no n)'} {r['kind']} {r['date']} h={r['hours_then']} help={r['helpful']} {r['language']} ref={r['refunded']}")
    print(r['text'][:w].replace('\n',' '))
if sys.argv[1]=='top':
    kind=sys.argv[2]; k=int(sys.argv[3])
    for r in sorted([x for x in rows if x['kind']==kind],key=lambda x:-x['helpful'])[:k]: show(r,int(sys.argv[4]) if len(sys.argv)>4 else 300)
elif sys.argv[1]=='grep':
    rx=re.compile(sys.argv[2],re.I); kind=sys.argv[3] if len(sys.argv)>3 else ''; w=int(sys.argv[4]) if len(sys.argv)>4 else 400; lim=int(sys.argv[5]) if len(sys.argv)>5 else 40
    hits=[r for r in rows if r['n'] and (not kind or r['kind'].startswith(kind)) and rx.search(r['text'])]
    print('HITS',len(hits), 'neg',sum(r['kind']=='negative' for r in hits),'pos',sum(r['kind']=='positive' for r in hits))
    for r in hits[:lim]:
        m=rx.search(r['text']); s=max(0,m.start()-w//2)
        print(f"--- {r['n']} {r['date']} h={r['hours_then']} help={r['helpful']} {r['language']}: ...{r['text'][s:s+w]}".replace('\n',' '))
elif sys.argv[1]=='n':
    want=set(sys.argv[2].split(',')); w=int(sys.argv[3]) if len(sys.argv)>3 else 1500
    for r in rows:
        if r['n'] in want: show(r,w)
