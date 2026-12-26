import json,re,sys
man=open(sys.argv[1],encoding="utf-8").read().split("\n")
R={}
for l in open("_work/reviews/raw.jsonl",encoding="utf-8"):
    r=json.loads(l); R[r.get("n")]=r
cites=[]
seen=set()
for i,line in enumerate(man,1):
    for m in re.finditer(r"\b([PN]\d{1,3})\b",line):
        k=m.group(1)
        if k in seen: continue
        seen.add(k); cites.append((k,i,line,m.start()))
lo,hi=int(sys.argv[2]),int(sys.argv[3])
for k,i,line,pos in cites[lo:hi]:
    r=R.get(k)
    ctx=line[max(0,pos-150):pos+20]
    if not r: print(f"## {k} L{i} NOT IN RAW: {ctx}"); continue
    t=re.sub(r"\s+"," ",r["text"])
    print(f"## {k} L{i} [{r.get('language')},{r.get('date')},{r.get('hours_then')}h] MANUAL: {ctx}")
    print("   REV:",t[:int(sys.argv[4])],("..." if len(t)>int(sys.argv[4]) else ""))
