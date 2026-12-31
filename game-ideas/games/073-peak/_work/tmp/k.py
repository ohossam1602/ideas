# context of every hit: k.py kind width max pattern [known ids to mark]
import json,re,sys
R=[json.loads(l) for l in open('/home/claude/gmwork/games/073-peak/_work/reviews/raw.jsonl')]
kind,w,mx,pat=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
rx=re.compile(pat,re.I); n=0
for r in R:
    if not r.get('text') or not r['n'].startswith(kind if kind!='A' else r['n'][0]): continue
    t=re.sub(r'(.)\1{5,}',r'\1\1\1',re.sub(r'\s+',' ',r['text'])); out=[];last=-1
    for m in rx.finditer(t):
        a,b=max(0,m.start()-w),min(len(t),m.end()+w)
        if a<last and out: 
            if len(out)<=mx: out[-1]+=t[last:b] if b>last else ''; last=max(last,b)
            continue
        if len(out)>=mx: break
        out.append(t[a:b]); last=b
    if out: n+=1; print(r['n'],r['date'][2:7],' // '.join(out))
print('=',n)
