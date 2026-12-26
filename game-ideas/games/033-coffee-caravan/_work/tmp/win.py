import re,json,sys,io
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8')
R={}
for l in open('../reviews/raw.jsonl',encoding='utf-8'):
    d=json.loads(l)
    if d.get('n'): R[d['n']]=d
spec=sys.stdin.read().strip().split('\n')
for line in spec:
    n,pat=line.split(' ',1)
    t=re.sub(r'\s+',' ',R[n]['text']).strip()
    ms=list(re.finditer(pat,t,re.I))[:2]
    if not ms: print(n,'NO MATCH |',t[:200]); continue
    print(n,'|',' ~ '.join(t[max(0,m.start()-90):m.end()+110] for m in ms))
