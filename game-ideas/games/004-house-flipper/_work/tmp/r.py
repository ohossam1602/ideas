# usage: python -I r.py RAW.jsonl CUT N12 P34 ...
import sys, json
sys.stdout.reconfigure(encoding='utf-8')
raw, cut, want = sys.argv[1], int(sys.argv[2]), sys.argv[3:]
d = {}
for line in open(raw, encoding='utf-8'):
    r = json.loads(line)
    if r['n'] in want: d[r['n']] = r
for w in want:
    r = d.get(w)
    if not r: print(w, 'NOT FOUND'); continue
    t = r['text'].replace('\n', ' / ')
    print(f"[{w}] {r['date']} then {r['hours_then']}h total {r['hours_total']}h {r['language']} helpful {r['helpful']} funny {r['funny']} free {r['free']} refunded {r['refunded']}\n{t[:cut]}{'...' if len(t)>cut else ''}\n")
