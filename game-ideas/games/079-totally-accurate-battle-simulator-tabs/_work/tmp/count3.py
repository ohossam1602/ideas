import json,re,sys,random
R=[json.loads(l) for l in open('_work/reviews/raw.jsonl')]
def side(r): return 'N' if (str(r['n']).startswith('N') or 'neg' in str(r['kind'])) else 'P'
show=sys.argv[1:] 
N=[r for r in R if side(r)=='N'];P=[r for r in R if side(r)=='P']
print(len(N),len(P))
for l in open('_work/tmp/topics3.txt'):
    l=l.rstrip('\n')
    if not l: continue
    name,s,rx=l.split('|',2)
    c=re.compile(rx,re.I)
    n=[r for r in N if c.search(r['text'])];p=[r for r in P if c.search(r['text'])]
    print(f"{name}: N {len(n)}  P {len(p)}")
    if name.split()[0] in show:
        random.seed(5)
        S=n if s=='N' else p
        for r in random.sample(S,min(14,len(S))):
            m=c.search(r['text']);t=r['text'].replace('\n',' ')
            print('   ',r['n'],t[max(0,m.start()-60):m.end()+80])
