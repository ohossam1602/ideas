import json, re, glob, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
exec(open("tmp/themes.py",encoding="utf-8").read().split("T={")[0].split("sys.stdout = ")[0])
keep=set()
for f in glob.glob("reviews/*-*.txt"):
    for line in open(f,encoding="utf-8"):
        m=re.match(r"\[([NP]\d+) \|",line)
        if m: keep.add(m.group(1))
R=[json.loads(l) for l in open("reviews/raw.jsonl",encoding="utf-8")]
R=[r for r in R if r["n"] in keep]
kind=sys.argv[1]; rx=re.compile(sys.argv[2],re.I); w=int(sys.argv[3]); lim=int(sys.argv[4])
c=0
for r in R:
    if kind!="both" and r["kind"]!=kind: continue
    m=rx.search(r["text"])
    if m:
        c+=1
        if c<=lim:
            t=r["text"].replace("\n"," ")
            a=max(0,m.start()-w); print(r["n"], t[a:m.end()+w])
print("matches:",c)
