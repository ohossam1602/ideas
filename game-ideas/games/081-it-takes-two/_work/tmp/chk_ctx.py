import json,re,sys
R={};D={}
for l in open('_work/reviews/raw.jsonl',encoding='utf-8'):
    r=json.loads(l)
    if r.get('n'): R[r['n']]=re.sub(r'\s+',' ',r['text']); D[r['n']]=r['date']
Q=[l.rstrip('\n').split('\t') for l in open(sys.argv[1],encoding='utf-8') if l.strip()]
for n,p in Q:
    ms=list(re.finditer(p,R[n],re.I)); w=95
    if not ms: print(n,D[n],'## NO HIT ##',R[n][:260]); continue
    print(n,D[n],' // '.join(R[n][max(0,m.start()-w):m.end()+w] for m in ms[:2]))
