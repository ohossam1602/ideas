# usage: rv.py show N7,P12,PQ5 [max]   |   rv.py grep "regex" [before after limit]   |  add "pro" as env PRO=1 for the prologue file
import sys, json, re, io, os
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
base = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'reviews')
f = 'prologue.jsonl' if os.environ.get('PRO') else 'raw.jsonl'
rows = [json.loads(l) for l in open(os.path.join(base, f), encoding='utf-8') if l.strip()]
def head(r):
    return f"[{r.get('n')}] {r.get('kind')} {r.get('date')} then {r.get('hours_then')}h total {r.get('hours_total')}h {r.get('language')} helpful {r.get('helpful')} refunded {r.get('refunded')} free {r.get('free')}"
if sys.argv[1] == 'show':
    want = sys.argv[2].split(',')
    mx = int(sys.argv[3]) if len(sys.argv) > 3 else 6000
    for w in want:
        for r in rows:
            if r.get('n') == w:
                print(head(r)); print(r.get('text', '')[:mx]); print('---')
else:
    rx = re.compile(sys.argv[2], re.I)
    b = int(sys.argv[3]) if len(sys.argv) > 3 else 80
    a = int(sys.argv[4]) if len(sys.argv) > 4 else 160
    lim = int(sys.argv[5]) if len(sys.argv) > 5 else 40
    c = 0; hits = 0
    for r in rows:
        t = r.get('text') or ''
        ms = list(rx.finditer(t))
        if ms:
            hits += 1
            if c < lim:
                m = ms[0]
                print(f"[{r['n']}] {r['language']} {r['date']} {r['hours_then']}h: ..." + t[max(0, m.start()-b):m.end()+a].replace('\n', ' ') + '...')
                c += 1
    print('REVIEWS WITH HIT:', hits)
