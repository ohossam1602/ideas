import json,re,sys
R={}
for l in open('/home/claude/gmwork/games/073-peak/_work/reviews/raw.jsonl'):
    r=json.loads(l); R[r['n']]=r
# lines: ID w regex
for l in sys.stdin:
    l=l.rstrip('\n')
    if not l: continue
    p=l.split(' ',2); i,w,rx=p[0],int(p[1]),p[2]
    t=re.sub(r'\s+',' ',R[i]['text']); out=[];last=-1
    for m in re.finditer(rx,t,re.I):
        if m.start()<last: continue
        a,b=max(0,m.start()-w),min(len(t),m.end()+w); out.append(t[a:b]); last=b
        if len(out)>=4: break
    print(f'## {i} len{len(t)} /{rx}/', *(out or ['-- none --']), sep='\n   ')
