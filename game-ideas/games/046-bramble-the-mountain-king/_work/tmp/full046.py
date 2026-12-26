import sys
sys.stdout.reconfigure(encoding="utf-8")
import json,sys
rows={}
for l in open('D:/Omar Games/games/046-bramble-the-mountain-king/_work/reviews/raw.jsonl',encoding='utf-8'):
    d=json.loads(l); rows[d['n']]=d
if sys.argv[1]=='keys':
    d=rows['N1']; print(d); sys.exit()
for n in sys.argv[1:]:
    d=rows[n]
    t=d.get('text') or d.get('review') or ''
    print('['+n+']', d.get('month',''), d.get('hours',''), d.get('lang',''), '\n', t, '\n')
