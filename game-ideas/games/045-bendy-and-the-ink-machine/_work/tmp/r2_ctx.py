import json,re,sys
pat=re.compile(sys.argv[1],re.I); kind=sys.argv[2]; w=int(sys.argv[3]); skip=set(sys.argv[4].split(',')) if len(sys.argv)>4 else set()
n={'N':0,'P':0}
for l in open('../reviews/raw.jsonl',encoding='utf8'):
    d=json.loads(l)
    t=re.sub(r'\s+',' ',d['text'])
    ms=list(pat.finditer(t))
    if not ms: continue
    n[d['n'][0]]+=1
    if kind!='A' and d['n'][0]!=kind: continue
    if d['n'] in skip: continue
    print(d['n'],d['date'][:7],d['language'][:4],'v%s'%d['helpful'],'|',' // '.join(t[max(0,m.start()-w):m.end()+w] for m in ms[:3]))
print(n)
