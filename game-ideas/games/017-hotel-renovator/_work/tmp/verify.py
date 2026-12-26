import json,re,sys
sys.stdout.reconfigure(encoding="utf-8")
R={}
for l in open("reviews/raw.jsonl",encoding="utf-8"):
    d=json.loads(l); R[d["n"]]=d
def show(n,rx,ctx=70,maxm=2):
    d=R.get(n)
    if not d: print(n,"MISSING"); return
    t=d["text"].replace("\n"," ")
    ms=list(re.finditer(rx,t,re.I))[:maxm]
    if ms: out=" || ".join(t[max(0,m.start()-ctx):m.end()+ctx] for m in ms)
    else: out="NOMATCH: "+t[:260]
    print(f"[{n} {d['language'][:4]}] {out}")
for line in open(sys.argv[1],encoding="utf-8"):
    if not line.strip(): continue
    n,rx=line.strip().split("\t")
    show(n,rx)
