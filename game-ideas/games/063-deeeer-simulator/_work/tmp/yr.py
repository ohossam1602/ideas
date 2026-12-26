import json,re,sys
d={}
for l in open('../reviews/raw.jsonl',encoding='utf-8'):
    x=json.loads(l); d[x['n']]=x
rx=re.compile(sys.argv[1],re.I)
hits=[x for x in d.values() if x['date'].startswith('2020') and rx.search(x['text'])]
hits.sort(key=lambda x:(x['n'][0],int(x['n'][1:])))
print(len(hits))
for x in hits:
    t=x['text'].replace('\n',' '); m=rx.search(t)
    print(x['n'], t[max(0,m.start()-30):m.end()+30])
