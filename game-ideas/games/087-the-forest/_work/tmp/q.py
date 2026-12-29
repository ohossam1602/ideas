import json,sys,re
R={r['n']:r for r in (json.loads(l) for l in open('/home/claude/gmwork/games/087-the-forest/_work/reviews/raw.jsonl'))}
# args: N1:regex:width
for a in sys.argv[1:]:
    n,p,w=(a.split('~')+['', '250'])[:3] if a.count('~')<2 else a.split('~')
    r=R[n]; t=re.sub(r'\s+',' ',r['text']); w=int(w or 250)
    m=re.search(p,t,re.I) if p else None
    s=max(0,m.start()-w//2) if m else 0
    print(f"{n} {r['date']} {r['language'][:4]} h{r['hours_then']} EA{int(bool(r['early_access']))} H{r['helpful']}: {t[s:s+w+80]}\n")
