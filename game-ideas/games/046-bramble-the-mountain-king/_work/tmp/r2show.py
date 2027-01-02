import json,sys,re
rows={r['n']:r for r in (json.loads(l) for l in open('/home/user/gmwork/games/046-bramble-the-mountain-king/_work/reviews/raw.jsonl',encoding='utf8'))}
for a in sys.argv[1:]:
    n,_,rng=a.partition(':')
    s=int(rng or 0)
    r=rows[n]
    print('##',n,r['hours_then'],r['date'],r['language'],len(r['text'])); print(r['text'][s:s+6000]); print()
