import json,sys,re
R=[]
for l in open('/home/user/gmwork/games/070-human-fall-flat/_work/reviews/raw.jsonl',encoding='utf-8'):
    try: d=json.loads(l)
    except Exception: continue
    R.append(d)
kind=sys.argv[1]; w=int(sys.argv[2])
for pat in sys.argv[3:]:
    rx=re.compile(pat,re.I); hits=[]
    for d in R:
        if not d['n'] or (kind!='a' and d['n'][0]!=kind): continue
        t=d['text'].replace('\n',' ')
        m=rx.search(t)
        if m: hits.append((d['n'],d['date'],t[max(0,m.start()-w):m.end()+w]))
    print(f"=== /{pat}/ {len(hits)}")
    for h in hits: print('  ',*h)
