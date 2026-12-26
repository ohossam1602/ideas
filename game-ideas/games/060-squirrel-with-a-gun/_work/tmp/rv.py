import json,re,sys,pathlib
W=pathlib.Path(r"D:/Omar Games/games/060-squirrel-with-a-gun/_work")
R=[json.loads(l) for l in open(W/"reviews"/"raw.jsonl",encoding="utf-8") if l.strip()]
by={str(r.get("n")):r for r in R}
for n in sys.argv[1].split(","):
    r=by.get(n)
    print("=====",n,(r or {}).get("text","<none>")[:1200])
pat=re.compile(sys.argv[2],re.I)
hits=0
for r in R:
    t=r.get("text","")
    m=pat.search(t)
    if m:
        hits+=1
        s=max(0,m.start()-70); print("REVIEW",r.get("n"),"|",t[s:m.end()+90].replace("\n"," "))
for p in (W/"pages").glob("*.txt"):
    t=p.read_text("utf-8","replace")
    for m in list(pat.finditer(t))[:3]:
        s=max(0,m.start()-70); print("PAGE",p.name[:50],"|",t[s:m.end()+90].replace("\n"," "))
print(hits,"review hits")
