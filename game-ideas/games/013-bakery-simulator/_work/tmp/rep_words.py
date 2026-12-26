import json,re,io,sys
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8')
R=[json.loads(l) for l in open('D:/Omar Games/games/013-bakery-simulator/_work/reviews/raw.jsonl',encoding='utf-8')]
R=[d for d in R if d.get('n')]
kind,pat=sys.argv[1],open(sys.argv[2],encoding='utf-8').read().strip()
pre,post,cap=int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5])
rx=re.compile(pat,re.I)
hits=[]
for d in R:
    if d['n'][0]!=kind: continue
    t=' '.join(d['text'].split()); m=rx.search(t)
    if m: hits.append((d['n'],t[max(0,m.start()-pre):m.end()+post]))
print(len(hits),'hits')
for n,s in hits[:cap]: print(n,s)
