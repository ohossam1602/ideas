import sys,json,re
sys.stdout.reconfigure(encoding="utf-8")
W=r"D:/Omar Games/games/055-neighbours-from-hell/_work/"
D={}
for l in open(W+"reviews/raw.jsonl",encoding="utf-8"):
    e=json.loads(l)
    D[e["n"]]=("%s | %s | %.1f h (total %.1f) | %s | helpful %s"%(e["n"],e["date"],e["hours_then"] or 0,e["hours_total"] or 0,e["language"],e["helpful"]),e["text"])
for f in ["remaster-negative.txt","remaster-negative-2.txt","remaster-negative-3.txt","remaster-positive.txt","remaster-helpful-en.txt"]:
    for l in open(W+f,encoding="utf-8"):
        m=re.match(r"\[(R[A-Z]?\d+)\+? \| ([^\]]*)\] ?(.*)",l)
        if m: D[m.group(1)]=(m.group(1)+" | "+m.group(2),m.group(3))
lim=int(sys.argv[1]); 
if sys.argv[2]=="-g":
    rx=re.compile(sys.argv[3],re.I); sel=sys.argv[4] if len(sys.argv)>4 else ""
    n=0
    for k,(h,t) in D.items():
        if sel and not re.match(sel,k): continue
        for m in rx.finditer(t):
            s=max(0,m.start()-lim//2); print("["+h+"]","..."+t[s:m.end()+lim//2].replace("\n"," / ")+"..."); n+=1; break
    print("HITS",n)
else:
    for k in sys.argv[2:]:
        if k in D:
            h,t=D[k]; print("["+h+"]",t.replace("\n"," / ")[:lim]); print()
        else: print(k,"not found")
