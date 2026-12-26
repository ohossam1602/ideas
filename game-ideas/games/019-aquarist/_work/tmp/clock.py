import json,re
rows=[json.loads(l) for l in open('_work/reviews/raw.jsonl',encoding='utf-8')]
p=re.compile(r'\bclock\b|timer|time (limit|passes|goes|runs|pressure)|2 ?pm|14:00|zeitdruck|uhr|horloge|время|时间|時間|시간|zaman|süre',re.I)
for kind in ('negative','positive'):
    hit=[r for r in rows if r['kind']==kind and p.search(r['text'] or '')]
    print(kind,len(hit))
    for r in hit:
        t=r['text']; m=p.search(t)
        print(('P' if kind=='positive' else 'N')+str(r['n']).lstrip('PN'),t[max(0,m.start()-35):m.end()+35].replace(chr(10),' '))
