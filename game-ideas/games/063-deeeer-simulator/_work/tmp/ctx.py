import json,re,sys
d={}
for l in open('../reviews/raw.jsonl',encoding='utf-8'):
    x=json.loads(l); d[x['n']]=x['text'].replace(chr(10),' ')
rx=re.compile(sys.argv[1],re.I); w=int(sys.argv[2])
for f in sys.argv[3:]:
    for l in open(f,encoding='utf-8',errors='ignore'):
        if not l.strip(): continue
        i=l.split()[0]; t=d[i]; m=rx.search(t)
        print(i, t[max(0,m.start()-w//2):m.end()+w//2] if m else '?')
