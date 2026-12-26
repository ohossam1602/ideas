import json,sys,re
sys.stdout.reconfigure(encoding="utf-8")
pat=re.compile(sys.argv[1],re.I); w=int(sys.argv[2]); want=set(sys.argv[3:])
for line in open("reviews/raw.jsonl",encoding="utf-8"):
    r=json.loads(line)
    if r["n"] not in want: continue
    t=r["text"] or ""; last=-1; out=[]
    for m in pat.finditer(t):
        if m.start()<last: continue
        a=max(0,m.start()-w); b=min(len(t),m.end()+w); last=b
        out.append(t[a:b].replace("\n"," "))
    print("==",r["n"],r["language"],"helpful",r["helpful"],"h",r["hours_then"],"\n   "+"\n   ".join(out))
