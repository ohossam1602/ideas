import json,sys
R={}
for l in open('/home/user/gmwork/games/070-human-fall-flat/_work/reviews/raw.jsonl',encoding='utf-8'):
    try: d=json.loads(l)
    except Exception: continue
    R[d['n']]=d
lim=int(sys.argv[1])
for n in sys.argv[2:]:
    d=R.get(n)
    if not d: print(n,'MISSING'); continue
    t=d['text'].replace('\n',' ')
    print(f"## {n} {d['date']} {d['hours_then']}/{d['hours_total']}h {d['language']} h{d['helpful']}: {t[:lim]}{' [...%d]'%len(t) if len(t)>lim else ''}\n")
