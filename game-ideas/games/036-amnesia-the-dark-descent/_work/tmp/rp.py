# all hits of a regex in positive (or negative) reviews, context w, from..to
import json,re,sys,pathlib
B=pathlib.Path("/home/user/gmwork/games/036-amnesia-the-dark-descent/_work/reviews/raw.jsonl")
R=[json.loads(l) for l in B.read_text("utf-8").splitlines()]
R=[r for r in R if r.get("n")]
side=sys.argv[1]; w=int(sys.argv[2]); a=int(sys.argv[3]); b=int(sys.argv[4]); rx=sys.argv[5]
h=[]
for r in R:
    if r["n"][0]!=side: continue
    t=re.sub(r"\s+"," ",r["text"])
    m=re.search(rx,t,re.I)
    if m: h.append((r["n"],r["language"][:3],t[max(0,m.start()-w):m.end()+w]))
print(len(h),"hits")
for x in h[a:b]: print(*x)
