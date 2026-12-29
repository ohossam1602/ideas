import json,sys
R={}
for l in open('/home/user/gmwork/games/091-grounded/_work/reviews/raw.jsonl'):
    r=json.loads(l); R[r['n']]=r
for n in sys.argv[1:]:
    r=R[n]
    print(f"{n} ({r['hours_then']}/{r['hours_total']}h {r['date']} {r['language']} EA{int(r['early_access'])} h{r['helpful']}): "+' '.join(r['text'].split())+"\n")
