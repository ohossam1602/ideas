import json,re,sys,io
sys.stdout.reconfigure(encoding='utf-8')
rows=[json.loads(l) for l in open('_work/reviews/raw.jsonl',encoding='utf-8')]
print(len(rows)); print(rows[0].keys())
from collections import Counter
print(Counter((r.get('n') or '-')[0] for r in rows))
print(rows[1])
