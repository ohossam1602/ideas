import json,sys,re
sys.stdout.reconfigure(encoding="utf-8")
P="D:/Omar Games/games/007-fast-food-simulator/_work/reviews/raw.jsonl"
rows={}
for l in open(P,encoding="utf-8"):
    r=json.loads(l)
    if r.get("n"): rows[r["n"]]=r
W=int(sys.argv[1])
for a in sys.argv[2:]:
    n,_,pat=a.partition(":")
    r=rows[n]; t=re.sub(r"\s+"," ",r["text"])
    m=re.search(pat,t,re.I)
    if not m: print("!!",n,"NOT FOUND",pat); continue
    s=max(0,m.start()-W); e=min(len(t),m.end()+W)
    print("==",n,r["date"],r["hours_then"],"h",r["language"],"helpful",r["helpful"],"|",t[s:e])
