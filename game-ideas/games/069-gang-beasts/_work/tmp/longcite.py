import re,json,sys,glob
B="/home/claude/gmwork/games/069-gang-beasts/"
R={}
for l in open(B+"_work/reviews/raw.jsonl"):
    r=json.loads(l)
    if r.get("n"):R[r["n"]]=re.sub(r"\s+"," ",r["text"])
seen={}
for f in sorted(glob.glob(B+"[01]*.md")):
    if "12-" in f: continue
    for ln in open(f):
        for s in re.split(r"(?<=[.!?])\s+(?=[A-Z\"*|-])|\s\|\s",ln):
            for c in re.findall(r"\b([NP]\d{1,4})\b",s): seen.setdefault(c,[]).append((f[len(B):len(B)+2],s.strip()))
done=set("N322 N183 N316 N361 N467 N374 N116 P205 N281 N382 P789 N404 P548 P945 N287 P893 N599 N770 N405 P326 P555 N440 P551 N731 P285 N131 N143 N246 N584 N184 N228 N233 N239 N240 N285 N297 N457 N458 N464 N916".split())
if __name__=="__main__":
    lo,hi=int(sys.argv[1]),int(sys.argv[2]); a,b=int(sys.argv[3]),int(sys.argv[4])
    o=[c for c in sorted(seen,key=lambda c:(c[0],int(c[1:]))) if lo<=len(R[c])<hi and (c not in done or len(sys.argv)>5)]
    print(len(seen),len(o),sum(len(R[c]) for c in o))
    for c in o[a:b]:
        print(f"\n### {c}: "+" || ".join(f"{x}:{s[:200]}" for x,s in seen[c][:9])); print("   >>",R[c])
