import json,re,sys,pathlib
B=pathlib.Path("/home/user/gmwork/games/036-amnesia-the-dark-descent/_work/reviews/raw.jsonl")
R=[json.loads(l) for l in B.read_text("utf-8").splitlines()]
R=[r for r in R if r.get("n")]
mx=int(sys.argv[1]); w=int(sys.argv[2])
for rx in sys.argv[3:]:
    h=[]
    for r in R:
        t=re.sub(r"\s+"," ",r["text"])
        m=re.search(rx,t,re.I)
        if m: h.append((r["n"],r["language"][:3],t[max(0,m.start()-w):m.end()+w]))
    print(f"### /{rx}/ neg {sum(x[0][0]=='N' for x in h)} pos {sum(x[0][0]=='P' for x in h)}")
    for x in h[:mx]: print("  ",*x)
