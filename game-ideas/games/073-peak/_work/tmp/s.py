import json,re,sys
R=[json.loads(l) for l in open('/home/claude/gmwork/games/073-peak/_work/reviews/raw.jsonl')]
R=[r for r in R if r.get('text')]
def go(name,pat,n=8,w=90):
    rx=re.compile(pat,re.I); hits=[]
    for r in R:
        m=rx.search(r['text'])
        if m: hits.append((r,m))
    neg=sum(1 for r,_ in hits if r['kind'].startswith('n')); 
    print(f"\n== {name}: {len(hits)} (neg {neg}, pos {len(hits)-neg})")
    step=max(1,len(hits)//n)
    for r,m in hits[::step][:n]:
        t=re.sub(r'\s+',' ',r['text']); m2=rx.search(t)
        if not m2: continue
        a=max(0,m2.start()-w); print(f"  {tag(r)} {str(r['date'])[:7]} ..{t[a:m2.end()+w]}")
def tag(r):
    return ('N' if r['kind'].startswith('n') else 'P')+str(r['n']) if not str(r['n'])[0].isalpha() else str(r['n'])
if __name__=='__main__':
    n=int(sys.argv[2]) if len(sys.argv)>2 else 8; w=int(sys.argv[3]) if len(sys.argv)>3 else 90
    for l in open(sys.argv[1]):
        l=l.rstrip('\n')
        if '\t' in l:
            a,b=l.split('\t',1); go(a,b,n,w)
