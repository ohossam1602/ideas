import json,re,sys
h,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
t=open("counts.md").read(); S={}
for m in re.finditer(r"^## ([DL]\d+): .*?\n(.*?)\n",t,re.M):
    for n in m[2].split(): S.setdefault(n,[]).append(m[1][1:])
for l in open("reviews/raw.jsonl"):
    r=json.loads(l); n=r.get("n") or ""
    if n.startswith(h) and a<=int(n[1:])<=b:
        x=re.sub(r"\s+"," ",r["text"]); g=S.get(n,[]); c=650 if len(g)>=4 else 1000
        print(f"{n[1:]} {r['date'][2:7]} [{' '.join(g)}] {x[:c]}{'…' if len(x)>c else ''}")
