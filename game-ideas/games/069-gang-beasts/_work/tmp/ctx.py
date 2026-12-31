import json,sys,re
pat=re.compile(sys.argv[1],re.I); w=int(sys.argv[2]) if len(sys.argv)>2 else 160; mx=int(sys.argv[3]) if len(sys.argv)>3 else 60
k=0;ids=[]
for l in open("/home/claude/gmwork/games/069-gang-beasts/_work/reviews/raw.jsonl"):
    r=json.loads(l)
    if not r.get("n"): continue
    t=re.sub(r"\s+"," ",r["text"]); m=pat.search(t)
    if not m: continue
    ids.append(r["n"]); k+=1
    if k<=mx: print(f"[{r['n']}|{r['date'][:7]}] …{t[max(0,m.start()-w):m.end()+w]}…")
N=[i for i in ids if i[0]=="N"];print("TOTAL",len(ids),"N",len(N),"P",len(ids)-len(N))
