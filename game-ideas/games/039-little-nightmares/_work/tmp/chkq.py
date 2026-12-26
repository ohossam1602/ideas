import json, sys, re
sys.stdout.reconfigure(encoding="utf-8")
rows=[json.loads(l) for l in open(sys.argv[1],encoding="utf-8")]
by={}
cn=cp=0
for r in rows:
    pass
    by[str(r["n"])]=r
def norm(s): 
    s=s.replace("\u2019","'").replace("\u2018","'").replace("\u201c",'"').replace("\u201d",'"').replace("\u2026","...")
    return re.sub(r"\s+"," ",s).lower()
for l in open(sys.argv[2],encoding="utf-8"):
    l=l.rstrip("\n")
    if "|" not in l: continue
    i,q=l.split("|",1)
    r=by.get(i)
    if not r: print("NO ID",i); continue
    ok = norm(q) in norm(r["text"])
    if q=="x" or not ok:
        print(("INFO " if q=="x" else "MISS ")+i, r["language"], "helpful", r["helpful"], r["date"], "|", q if q!="x" else r["text"][:160].replace("\n"," "))
    else:
        print("ok", i, r["language"], "helpful", r["helpful"], "h", r["hours_then"])
