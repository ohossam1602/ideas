import json,re,sys,collections
kind,theme,rx,w=sys.argv[1],sys.argv[2],sys.argv[3],int(sys.argv[4])
t=collections.defaultdict(set)
for l in open('_work/tmp/'+('themes.txt' if kind=='N' else 'themes-pos.txt')):
    p=l.split()
    if p and p[0]!='#': t[p[0]]|=set(p[1:])
S=set()
for th in theme.split(','): S|=t[th]
r=re.compile(rx,re.I); n=0; hit=set()
for l in open('_work/reviews/raw.jsonl',encoding='utf8'):
    d=json.loads(l)
    if d['n'][:1]!=kind: continue
    x=(d.get('review') or d.get('text') or '').replace('\n',' ')
    ms=list(r.finditer(x))
    if ms: hit.add(d['n'])
    if ms and d['n'] not in S:
        n+=1; m=ms[0]; print(d['n'],d['date'][:7],d['language'][:3],len(ms),x[max(0,m.start()-w):m.end()+w])
print('== tally',len(S),'tally without hit:',sorted(S-hit,key=lambda a:int(a[1:])),'missing hits',n)
