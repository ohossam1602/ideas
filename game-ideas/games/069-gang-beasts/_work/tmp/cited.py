import re,json,sys
B="/home/claude/gmwork/games/069-gang-beasts/"
R={}
for l in open(B+"_work/reviews/raw.jsonl"):
    r=json.loads(l)
    if r.get("n"):R[r["n"]]=re.sub(r"\s+"," ",r["text"])
import glob
seen={}
for f in sorted(glob.glob(B+"0[1-9]*.md")):
    for ln in open(f):
        for s in re.split(r"(?<=[.!?])\s+(?=[A-Z\"*|-])|\s\|\s",ln):
            for c in re.findall(r"\b([NP]\d{1,4})\b",s):
                seen.setdefault(c,[]).append((f[len(B):len(B)+2],s.strip()[:230]))
order=sorted(seen,key=lambda c:(c[0],int(c[1:])))
a,b=int(sys.argv[1]),int(sys.argv[2]);mx=int(sys.argv[3]);off=int(sys.argv[4]) if len(sys.argv)>4 else 0
print(len(order))
for c in order[a:b]:
    print(f"\n### {c}: "+" || ".join(f"{x}:{s}" for x,s in seen[c][:5]))
    print("   >>",R[c][off:mx])
