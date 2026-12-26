# context of a word in the raw reviews: ctx.py REGEX before after max
import json,re,sys,io
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding="utf-8",errors="replace")
rx=sys.argv[1]; b=int(sys.argv[2]); a=int(sys.argv[3]); mx=int(sys.argv[4]) if len(sys.argv)>4 else 40
k=0
for l in open(r"D:\Omar Games\games\057-untitled-goose-game\_work\reviews\raw.jsonl",encoding="utf-8",errors="replace"):
    try:r=json.loads(l)
    except ValueError:continue
    if not r.get("n"): continue
    t=re.sub(r"\s+"," ",r.get("text") or "")
    m=re.search(rx,t,re.I)
    if m:
        k+=1
        if k<=mx: print(f"{r['n']} ({r['language']}, {r['date']}, {r['hours_then']}h, helpful {r['helpful']}): ...{t[max(0,m.start()-b):m.end()+a]}...")
print("hits:",k)
