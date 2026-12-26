# -*- coding: utf-8 -*-
# full.py CODE[:from[:to]] ... : print reviews (whole or a part)
import re, json, sys, io
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8')
root='D:/Omar Games/games/001-supermarket-simulator/'
revs={}
for l in open(root+'_work/reviews/raw.jsonl',encoding='utf-8'):
    r=json.loads(l); revs[r['n']]=r
for a in sys.argv[1:]:
    p=a.split(':'); r=revs[p[0]]; t=re.sub(r'\s+',' ',r['text'])
    lo=int(p[1]) if len(p)>1 else 0; hi=int(p[2]) if len(p)>2 else len(t)
    print(f"## {p[0]} {r['date']} then {r['hours_then']}h total {r['hours_total']}h {r['language']} h{r['helpful']} len {len(t)}\n{t[lo:hi]}\n")
