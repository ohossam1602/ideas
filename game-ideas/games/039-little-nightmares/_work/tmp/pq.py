import sys,glob,re,os
sys.stdout.reconfigure(encoding="utf-8")
d=sys.argv[1]
def norm(s): return re.sub(r"\s+"," ",s.replace("\u2019","'").replace("\u2018","'").replace("\u201c",'"').replace("\u201d",'"'))
for l in open(sys.argv[2],encoding="utf-8"):
    l=l.strip()
    if "|" not in l: continue
    f,q=l.split("|",1); hit=False
    for p in glob.glob(os.path.join(d,f+"*")):
        t=norm(open(p,encoding="utf-8").read())
        i=t.lower().find(q.lower())
        if i>=0:
            hit=True; print("OK",os.path.basename(p)[:38],"|",t[max(0,i-170):i+len(q)+190]); print(); break
    if not hit: print("MISS",l); print()
