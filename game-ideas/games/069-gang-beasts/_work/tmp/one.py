import sys,re
sys.path.insert(0,"/home/claude/gmwork/games/069-gang-beasts/_work/tmp")
import json
R=[json.loads(l) for l in open("/home/claude/gmwork/games/069-gang-beasts/_work/reviews/raw.jsonl")]
h,rx,w,a,b=sys.argv[1],re.compile(sys.argv[2],re.I),int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5])
c=0
for r in R:
    n=r.get("n") or ""
    if not n.startswith(h): continue
    t=re.sub(r"\s+"," ",r["text"]);m=rx.search(t)
    if m:
        c+=1
        if a<=int(n[1:])<=b: print(n,t[max(0,m.start()-w):m.end()+w])
print("COUNT",c)
