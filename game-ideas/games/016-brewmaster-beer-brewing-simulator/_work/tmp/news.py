import re,sys
t=open(sys.argv[1],encoding="utf-8").read()
# split into posts at level-2 headings
parts=re.split(r"(?m)^### (?=20)",t)
posts=[]
for p in parts[1:]:
    head=p.split("\n",1)[0]
    m=re.search(r"20\d\d-\d\d-\d\d",p[:400])
    posts.append((m.group(0) if m else "?",head[:70],p))
w=int(sys.argv[2])
for pat in sys.argv[3:]:
    print("###",pat)
    r=re.compile(pat,re.I)
    n=0
    for d,h,p in posts:
        for m in r.finditer(p):
            n+=1
            if n>5: break
            a=max(0,m.start()-w); b=min(len(p),m.end()+w)
            print("  [%s | %s] ...%s..."%(d,h,p[a:b].replace("\n"," / ")))
    if n==0: print("  NOTHING")
