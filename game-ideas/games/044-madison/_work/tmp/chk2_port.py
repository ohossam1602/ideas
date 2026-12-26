import json,re
import sys; sys.stdout.reconfigure(encoding="utf-8")
R={r['n']:r for r in (json.loads(l) for l in open('D:/Omar Games/games/044-madison/_work/reviews/raw.jsonl',encoding='utf-8')) if r['n']}
rx=re.compile(r'\bclocks?\b|\bчас(ы|ов|ами|ах)\b|时钟|時鐘|钟表|钟|reloj|relógio|시계|\buhr(en)?\b|\bsaat\b|zegar|horloge',re.I)
for f in ['positive-02.txt']:
    t=open('D:/Omar Games/games/044-madison/_work/reviews/'+f,encoding='utf-8').read()
    ns=re.findall(r'(?m)^\W*(P[0-9]+)\b',t)
    ns=list(dict.fromkeys(ns))
    hit=[n for n in ns if n in R and rx.search(R[n]['text'])]
    print(f,len(ns),ns[:3],ns[-3:],len(hit),hit)
    for n in hit:
        s=R[n]['text']; m=rx.search(s); print(n, s[max(0,m.start()-60):m.end()+80].replace('\n',' '))
