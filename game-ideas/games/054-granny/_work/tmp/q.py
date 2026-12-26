import json, sys, re, io
sys.stdout.reconfigure(encoding='utf-8')
R = [json.loads(l) for l in open(r'D:/Omar Games/games/054-granny/_work/reviews/raw.jsonl', encoding='utf-8')]
def show(r, n=600):
    t = ' '.join(r['text'].split())
    print(r['n'], r['date'][:7], r['language'], 'h='+str(r.get('helpful')), '|', t[:n])
mode = sys.argv[1]
if mode == 'id':
    ids = sys.argv[2].split(',')
    n = int(sys.argv[3]) if len(sys.argv) > 3 else 600
    for r in R:
        if r['n'] in ids: show(r, n)
else:
    pat = re.compile(sys.argv[2], re.I)
    n = int(sys.argv[3]) if len(sys.argv) > 3 else 160
    c = 0
    for r in R:
        m = pat.search(r['text'])
        if m:
            c += 1
            t = ' '.join(r['text'].split())
            m2 = pat.search(t)
            a = max(0, (m2.start() if m2 else 0) - n//2)
            print(r['n'], r['date'][:7], r['language'][:5], '|', t[a:a+n])
    print('MATCHES', c)
