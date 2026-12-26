import json,sys,re
sys.stdout.reconfigure(encoding="utf-8")
rows={}
for l in open(r"D:\Omar Games\games\021-planet-zoo\_work\reviews\raw.jsonl",encoding="utf-8"):
    r=json.loads(l); rows[r["n"]]=r
w=int(sys.argv[2])
for line in open(sys.argv[1],encoding="utf-8"):
    line=line.rstrip("\n")
    if not line: continue
    n,_,pat=line.partition(" ")
    r=rows.get(n)
    if not r: print(n,"MISSING");continue
    t=(r["text"] or "").replace("\n"," ")
    m=re.search(pat,t,re.I) if pat else None
    if m: s=t[max(0,m.start()-w):m.end()+w]
    else: s="(no match) "+t[:w*2]
    print(f'{n} {r["date"]} h{r.get("hours_then")} v{r["helpful"]} {r["language"][:5]} L{len(t)} | {s}')
