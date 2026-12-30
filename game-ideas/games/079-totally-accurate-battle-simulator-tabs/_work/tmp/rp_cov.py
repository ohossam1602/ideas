import re,json,sys
sys.path.insert(0,'_work/tmp')
from rp_tags import T
from rp_words import W
R={int(r['n'][1:]):' '.join(r['text'].split()) for r in map(json.loads,open('_work/reviews/raw.jsonl')) if r['n'][:1]=='N'}
want=sys.argv[1:]
for k,rx in W.items():
    c=re.compile(rx,re.I); h={n for n,t in R.items() if c.search(t)}
    tg=set()
    for kk,v in T.items():
        if f'({k})' in kk: tg|=set(v)
    print(k,'hits',len(h),'tagged',len(tg),'uncovered',sorted(tg-h))
    if k in want:
        for n in sorted(h-tg):
            m=c.search(R[n]); print('  N%d %s'%(n,R[n][max(0,m.start()-35):m.end()+45]))
