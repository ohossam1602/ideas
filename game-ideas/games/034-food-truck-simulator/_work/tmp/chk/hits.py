import json,re,sys
pat=re.compile(sys.argv[1],re.I); kind=sys.argv[2]
n=0
for l in open("reviews/raw.jsonl",encoding="utf-8"):
    r=json.loads(l)
    if not r.get("n","").startswith(kind): continue
    t=re.sub(r"\s+"," ",r["text"])
    m=pat.search(t)
    if m:
        n+=1
        print(r["n"],"|",t[max(0,m.start()-70):m.end()+90])
print("TOTAL",n)
