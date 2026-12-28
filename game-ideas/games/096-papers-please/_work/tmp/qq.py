import re,sys,json,unicodedata
R={}
for l in open("_work/tmp/all.txt",encoding="utf-8"):
    m=re.match(r"\[([NP]\d+) ",l)
    if m: R[m[1]]=l
def pl(s): return re.sub(r"[^\w]+"," ",s.lower().replace("’","'")).strip()
RP={k:pl(v) for k,v in R.items()}
for f in sys.argv[1:]:
    for i,ln in enumerate(open(f,encoding="utf-8"),1):
        for m in re.finditer(r'"([^"]{8,})"',ln):
            q=pl(m[1])
            if len(q.split())<3: continue
            hits=[k for k,v in RP.items() if q in v]
            codes=re.findall(r"\b[NP]\d+\b",ln[m.end():m.end()+60]) or re.findall(r"\b[NP]\d+\b",ln)
            ok=bool(set(hits)&set(codes))
            if not ok: print(f"{f}:{i} {m[1][:110]!r} near {codes[:3]} found in {hits[:4]}")
