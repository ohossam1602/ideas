import json,re,sys
sys.stdout.reconfigure(encoding="utf-8")
R=[json.loads(l) for l in open(r"D:\Omar Games\games\021-planet-zoo\_work\reviews\raw.jsonl",encoding="utf-8")]
G={"ZT2":r"zoo tycoon ?(2|ii)\b|\bzt2\b","JWE":r"jurassic world|\bjwe|侏罗纪","PlanetCoaster":r"planet coaster|过山车之星","Parka":r"parkasaurus","PrehK":r"prehistoric kingdom","LBaZ":r"let'?s build a zoo","Mega":r"megaquarium","TwoPoint":r"two point","RCT":r"rollercoaster tycoon|roller coaster tycoon|\brct\d?\b","ZTUAC":r"ultimate animal collection|zoo tycoon (2013|ua)"}
for k,p in G.items():
    rx=re.compile(p,re.I)
    X=[r for r in R if r.get("n") and rx.search(r["text"] or "")]
    print("=====",k,"pos",sum(1 for r in X if r["kind"]=="positive"),"neg",sum(1 for r in X if r["kind"]=="negative"))
    X=[r for r in X if r["language"] in ("english",) ]
    X.sort(key=lambda r:-r["helpful"])
    for r in X[:int(sys.argv[1])]:
        t=r["text"].replace("\n"," "); m=rx.search(t)
        print(r["n"],r["helpful"],"|",t[max(0,m.start()-160):m.end()+160])
