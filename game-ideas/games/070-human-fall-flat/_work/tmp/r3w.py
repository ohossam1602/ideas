import json,re,sys
rx=re.compile(sys.argv[1],re.I)
kind=sys.argv[2]; n=int(sys.argv[3]) if len(sys.argv)>3 else 90
c=0
for l in open('../reviews/raw.jsonl',encoding='utf8'):
    r=json.loads(l)
    if not r['n'] or (kind!='B' and r['n'][0]!=kind): continue
    t=r['text'].replace('\n',' ')
    ms=list(rx.finditer(t))
    if ms:
        c+=1
        print(r['n'],r['date'],len(ms),'|',' … '.join(t[max(0,m.start()-n):m.end()+n] for m in ms[:3]))
print(c)
