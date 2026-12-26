import sys, json, re
sys.stdout.reconfigure(encoding="utf-8")
p=re.compile(sys.argv[2],re.I); w=int(sys.argv[3])
for l in open(sys.argv[1],encoding="utf-8"):
    r=json.loads(l); t=re.sub(r"\s+"," ",r.get("text") or "")
    for m in list(p.finditer(t))[:3]:
        print(r["n"],r["date"][:7],"|",t[max(0,m.start()-w):m.end()+w])
