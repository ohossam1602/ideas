import sys,json,re
sys.stdin.reconfigure(encoding="utf-8",errors="replace")
sys.stdout.reconfigure(encoding="utf-8",errors="replace")
want = {a.split(":",1)[0]:a.split(":",1)[1] for a in sys.argv[1:]}
for l in sys.stdin:
    d=json.loads(l)
    n=d.get("n")
    if n in want:
        t=(d.get("text") or "").encode("utf-8","replace").decode("utf-8")
        print("=====",n,d.get("date"),d.get("language"),"len",len(t))
        hits=[m.start() for m in re.finditer(want[n],t)]
        if not hits: print("NO HIT"); continue
        last=-1
        for h in hits:
            if h<last: continue
            print("..."+t[max(0,h-250):h+250].replace("\n"," ")+"...")
            last=h+250
