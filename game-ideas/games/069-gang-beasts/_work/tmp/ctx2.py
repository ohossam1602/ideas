# ctx2.py HALF REGEX [WIDTH] [skip=ids file]: every hit with context, all matches merged
import json,sys,re
h,p=sys.argv[1],re.compile(sys.argv[2],re.I); w=int(sys.argv[3]) if len(sys.argv)>3 else 150
skip=set(open(sys.argv[4]).read().split()) if len(sys.argv)>4 else set()
k=0
for l in open("/home/claude/gmwork/games/069-gang-beasts/_work/reviews/raw.jsonl"):
    r=json.loads(l); n=r.get("n") or ""
    if not n.startswith(h) or n in skip: continue
    t=re.sub(r"\s+"," ",r["text"]); sp=[]
    for m in p.finditer(t):
        a,b=max(0,m.start()-w),min(len(t),m.end()+w)
        if sp and a<=sp[-1][1]: sp[-1][1]=b
        else: sp.append([a,b])
    if sp:
        k+=1; print(f"{n}|{r['date'][:7]}: "+" […] ".join(t[a:b] for a,b in sp[:5]))
print("TOTAL",k)
