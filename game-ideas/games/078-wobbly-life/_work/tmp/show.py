import json,sys
R=[json.loads(l) for l in open('/home/user/gmwork/games/078-wobbly-life/_work/reviews/raw.jsonl',encoding='utf8')]
D={d['n']:d for d in R if d['n']}
mx=1200
a=sys.argv[1:]
if a and a[0].startswith('max='): mx=int(a[0][4:]); a=a[1:]
if a and a[0]=='answers':
    for d in R:
        if d['developer_answer']: print(f"[{d['n']}|{d['date']}|{d['language']}] {d['text'][:200]!r}\n   >>> {d['developer_answer']}\n")
else:
    for n in a:
        d=D[n]; t=' '.join(d['text'].split())
        print(f"[{n}|{d['date']}|{d['language']}|{d['hours_then']}h|+{d['helpful']}] {t[:mx]}{' …('+str(len(t))+')' if len(t)>mx else ''}")
