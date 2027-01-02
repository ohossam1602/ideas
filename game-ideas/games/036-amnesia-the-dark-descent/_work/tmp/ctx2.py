import json,re,sys,pathlib
B=pathlib.Path("/home/user/gmwork/games/036-amnesia-the-dark-descent/_work/reviews/raw.jsonl")
R={}
for l in B.read_text("utf-8").splitlines():
    r=json.loads(l)
    if r.get("n"): R[r["n"]]=r
# args: N1:regex ...
for a in sys.argv[1:]:
    n,_,rx=a.partition(":")
    t=re.sub(r"\s+"," ",R[n]["text"])
    print("##",n,R[n]["date"],R[n]["language"],len(t))
    if not rx: print("  ",t[:1500]); continue
    last=-1
    for m in re.finditer(rx,t,re.I):
        if m.start()<last: continue
        print("   ..",t[max(0,m.start()-220):m.end()+260]); last=m.end()+260
