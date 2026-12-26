import sys,json,re
import sys as _s; _s.stdout.reconfigure(encoding="utf-8")
# usage: find.py raw.jsonl "regex" width max
f,rx,w,m=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4])
r=re.compile(rx,re.I); n=0
for line in open(f,encoding="utf-8"):
    try: d=json.loads(line)
    except Exception: continue
    t=(d.get("text") or d.get("review") or "").replace("\n"," ")
    for k in r.finditer(t):
        a=max(0,k.start()-w); b=min(len(t),k.end()+w)
        print(d.get("n"),"|",t[a:b].strip()); n+=1
        break
    if n>=m: break
print("shown",n)
