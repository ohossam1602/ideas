import json,sys,re
w=int(sys.argv[1]); pat=re.compile(sys.argv[2],re.I)
c=0
for l in open("_work/reviews/raw.jsonl",encoding="utf-8"):
    r=json.loads(l); t=r["text"].replace("\n"," / ")
    ms=list(pat.finditer(t))
    if not ms: continue
    c+=1
    out=[];last=-1
    for m in ms:
        if m.start()<last: continue
        out.append(t[max(0,m.start()-w):m.end()+w]); last=m.end()+w
        if len(out)>=3: break
    print(r["n"],r["date"],r["language"][:5],"|"," || ".join(out))
print(c)
