import json, sys, re
R = [json.loads(l) for l in open(sys.argv[1], encoding='utf-8')]
D = {r['n']: r for r in R}
mode = sys.argv[2]
if mode == 'get':
    cut = int(sys.argv[3])
    for n in sys.argv[4:]:
        r = D.get(n)
        if not r:
            print(n, 'NOT FOUND'); continue
        print(f"== {n} {r['date']} {r['language']} h={r['hours_then']}/{r['hours_total']} help={r['helpful']} ref={r['refunded']}")
        print(r['text'][:cut].replace('\n', ' / '))
elif mode == 'find':
    kind, rx = sys.argv[3], re.compile(sys.argv[4], re.I)
    ctx = int(sys.argv[5]); mx = int(sys.argv[6])
    hits = [r for r in R if (kind == 'all' or r['kind'].startswith(kind)) and rx.search(r['text'])]
    print('HITS', len(hits))
    for r in hits[:mx]:
        t = r['text']; m = rx.search(t)
        print(r['n'], r['date'], '::', t[max(0, m.start()-ctx):m.end()+ctx].replace('\n', ' '))
