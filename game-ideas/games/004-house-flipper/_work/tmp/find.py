# usage: python -I find.py RAW.jsonl "regex" [context chars] [max per review] [kind]
import sys, json, re
sys.stdout.reconfigure(encoding='utf-8')
raw, rx = sys.argv[1], re.compile(sys.argv[2], re.I)
ctx = int(sys.argv[3]) if len(sys.argv) > 3 else 90
mx = int(sys.argv[4]) if len(sys.argv) > 4 else 2
kind = sys.argv[5] if len(sys.argv) > 5 else ''
n = {'negative': 0, 'positive': 0}
for line in open(raw, encoding='utf-8'):
    r = json.loads(line)
    if kind and r['kind'] != kind: continue
    t = r['text'].replace('\n', ' / ')
    ms = list(rx.finditer(t))
    if not ms: continue
    n[r['kind']] += 1
    out, last = [], -1
    for m in ms:
        if m.start() < last: continue
        a, b = max(0, m.start() - ctx), min(len(t), m.end() + ctx)
        out.append(t[a:b]); last = b
        if len(out) >= mx: break
    print(f"{r['n']} {r['date'][:7]} h{r['hours_total']} v{r['helpful']} {r['language'][:4]}: " + ' ... '.join(out))
print('COUNT', n)
