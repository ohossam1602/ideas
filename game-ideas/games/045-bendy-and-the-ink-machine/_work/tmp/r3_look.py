import json,re,sys
R=[json.loads(l) for l in open('/home/user/gmwork/games/045-bendy-and-the-ink-machine/_work/reviews/raw.jsonl')]
def key(r):
    n=r['n']; return n if isinstance(n,str) else ('N' if r['kind'].startswith('n') else 'P')+str(n)
mode=sys.argv[1]
if mode=='full':
    for r in R:
        if key(r) in sys.argv[2:]: print(key(r),r['date'],r['hours_then'],r['language'],r['helpful'],r['text'],'\n')
else:
    R=[r for r in R if key(r)]
    rx=re.compile(sys.argv[2],re.I); w=int(sys.argv[3]) if len(sys.argv)>3 else 70; c={}
    for r in R:
        m=list(rx.finditer(r['text']))
        if m:
            k=key(r); c[k[0]]=c.get(k[0],0)+1
            a=m[0]; t=r['text'].replace('\n',' ')
            print(k,r['date'][:7],'|',' // '.join(t[max(0,a.start()-w):a.end()+w] for a in m[:2]))
    print(c)
