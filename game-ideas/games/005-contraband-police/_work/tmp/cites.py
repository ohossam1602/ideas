import io,re,json,glob,sys
R={}
for l in io.open("_work/reviews/raw.jsonl",encoding="utf-8"):
    r=json.loads(l)
    if r['n']: R[r['n']]=r
files=sorted(glob.glob("0*.md")+glob.glob("1*.md"))
for f in files:
    for i,line in enumerate(io.open(f,encoding="utf-8"),1):
        ids=re.findall(r"\b([NP]\d{1,4})\b",line)
        bad=[x for x in ids if x not in R]
        if bad: print(f[:2],i,"UNKNOWN",bad)
