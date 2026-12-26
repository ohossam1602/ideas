import json,re,sys
R={}
for l in open("reviews/raw.jsonl",encoding="utf-8"):
    r=json.loads(l); R[r.get("n")]=r
for spec in sys.argv[1:]:
    k,pat=spec.split(":",1)
    t=re.sub(r"\s+"," ",R[k]["text"])
    ms=list(re.finditer(pat,t,re.I))
    out=[]
    last=-1
    for m in ms:
        if m.start()<last: continue
        out.append(t[max(0,m.start()-110):m.end()+150]); last=m.end()+150
        if len(out)>=3: break
    print("##",k,"|"," ||| ".join(out) if out else "NO MATCH (len %d)"%len(t))
