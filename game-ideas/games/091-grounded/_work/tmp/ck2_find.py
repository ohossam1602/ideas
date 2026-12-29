import json,re,sys
R=[json.loads(l) for l in open('/home/user/gmwork/games/091-grounded/_work/reviews/raw.jsonl')]
w=int(sys.argv[1]); mx=int(sys.argv[2])
for pat in sys.argv[3:]:
    hits=[]
    for r in R:
        t=' '.join(r['text'].split())
        m=re.search(pat,t,re.I)
        if m: hits.append(f"{r['n']} {r['date'][:7]} | {t[max(0,m.start()-w):m.end()+w]}")
    print(f'### {pat}  ({len(hits)})')
    for h in hits[:mx]: print('  ',h)
