# usage: sample.py key [n] [P|N] : count of hits and n hits by chance with their surroundings
import sys,json,re,random
sys.path.insert(0,'_work/tmp')
from themes08 import T
key=sys.argv[1]; n=int(sys.argv[2]) if len(sys.argv)>2 else 12
kind=sys.argv[3] if len(sys.argv)>3 else 'P'
W=int(sys.argv[5]) if len(sys.argv)>5 else 110
rows=[json.loads(l) for l in open('_work/reviews/raw.jsonl',encoding='utf-8')]
rows=[r for r in rows if (r.get('n') or '').startswith(kind)]
rx=re.compile(T[key],re.I)
hits=[r for r in rows if rx.search(r.get('text') or '')]
print('%s: %d of %d %s reviews with words'%(key,len(hits),len(rows),kind))
random.seed(key+(sys.argv[4] if len(sys.argv)>4 else ''))
for r in random.sample(hits,min(n,len(hits))):
    t=re.sub(r'\s+',' ',r['text']); m=rx.search(t)
    if not m: print(r['n'],t[:200]); continue
    print(r['n'],'|',t[max(0,m.start()-W):m.end()+W])
