import json,re,sys
sys.stdout.reconfigure(encoding='utf-8')
R=[json.loads(l) for l in open('D:/Omar Games/games/044-madison/_work/reviews/raw.jsonl',encoding='utf-8')]
rx=re.compile(r'bunker|бункер|newest amnesia|벙커|地堡|掩体|バンカー',re.I)
for r in R:
    n=r.get('n','')
    if not n: continue
    m=rx.search(r['text'])
    if m:
        t=r['text'].replace('\n',' ')
        print(n,r['language'][:3],'|',t[max(0,m.start()-250):m.end()+150])
        print()
