import json,re,sys
sys.stdout.reconfigure(encoding='utf-8')
for l in open('D:/Omar Games/games/044-madison/_work/reviews/raw.jsonl',encoding='utf-8'):
    r=json.loads(l)
    if r.get('n') in ('P577',):
        t=r['text'].replace('\n',' / '); m=re.search('随机',t)
        i=m.start() if m else 0
        print(r['n'],r['date'],len(t),'|',t[max(0,i-200):i+250])
