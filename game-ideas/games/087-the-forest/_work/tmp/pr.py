import json,sys,re
R={r['n']:r for r in (json.loads(l) for l in open('/home/claude/gmwork/games/087-the-forest/_work/reviews/raw.jsonl'))}
for n in sys.argv[1:]:
    r=R[n]; t=re.sub(r'\[/?[a-z0-9*=]+\]','',r['text']); t=re.sub(r'\s*\n\s*',' / ',t)
    print(f"### {n} {r['date']} {r['language']} h{r['hours_then']} EA{int(bool(r['early_access']))} helpful{r['helpful']}\n{t}\n")
