import json,sys,re
sys.stdout.reconfigure(encoding="utf-8")
p="D:/Omar Games/games/017-hotel-renovator/_work/reviews/raw.jsonl"
R=[json.loads(l) for l in open(p,encoding="utf-8")]
w=int(sys.argv[1]); lim=int(sys.argv[2])
for rx in sys.argv[3:]:
    r=re.compile(rx,re.I); c=0; tot=0
    print("#####",rx)
    for d in R:
        t=(d["text"] or "").replace("\n"," / ")
        m=r.search(t)
        if not m: continue
        tot+=1
        if c<lim:
            c+=1
            s=max(0,m.start()-w); print(f'[{d["n"]} {d["date"][:7]} {d["hours_then"]}h] ...{t[s:m.end()+w]}...')
    print("   total",tot)
