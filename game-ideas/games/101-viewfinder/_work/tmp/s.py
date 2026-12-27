# s.py WIDTH PATTERN...: every review with the pattern, one passage each
import json,re,sys
R=[json.loads(l) for l in open("/home/claude/gmwork/games/101-viewfinder/_work/reviews/raw.jsonl",encoding="utf-8")]
w=int(sys.argv[1])
for p in sys.argv[2:]:
    H=[(r,re.search(p,r["text"],re.I)) for r in R]; H=[(r,m) for r,m in H if m]
    print(f"##### {p}: {len(H)} (N {sum(r['n'][0]=='N' for r,_ in H)}, P {sum(r['n'][0]=='P' for r,_ in H)})")
    for r,m in H: print(f"[{r['n']} {r['date'][:7]}]"," ".join(r["text"][max(0,m.start()-w):m.end()+w].split()))
