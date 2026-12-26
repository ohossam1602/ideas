import json,sys,re
sys.stdout.reconfigure(encoding="utf-8")
pat=re.compile(sys.argv[1],re.I); w=int(sys.argv[2]); kind=sys.argv[3]; mx=int(sys.argv[4]); 
n=0
for line in open("reviews/raw.jsonl",encoding="utf-8"):
    r=json.loads(line)
    if kind!="all" and r["kind"]!=kind: continue
    t=r["text"] or ""
    hits=[];last=-10**9
    for m in pat.finditer(t):
        if m.start()<last: continue
        a=max(0,m.start()-w); b=min(len(t),m.end()+w); last=b
        hits.append(t[a:b].replace("\n"," "))
        if len(hits)>=2: break
    if hits:
        n+=1
        if n<=mx: print(r["n"],r["language"][:4],"h%s"%r["helpful"],"|"," || ".join(hits))
print("REVIEWS:",n)
