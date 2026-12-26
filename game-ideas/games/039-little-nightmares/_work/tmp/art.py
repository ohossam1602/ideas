import json,sys,re
sys.stdout.reconfigure(encoding="utf-8")
p=re.compile(sys.argv[2],re.I)
for l in open(sys.argv[1],encoding="utf-8"):
    r=json.loads(l)
    for m in p.finditer(r["text"]):
        s=max(0,m.start()-90); e=min(len(r["text"]),m.end()+110)
        print(r["n"],r["language"],"|",r["text"][s:e].replace("\n"," ")); break
