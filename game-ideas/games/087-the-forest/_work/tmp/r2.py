import json,sys
d={}
for l in open('_work/reviews/raw.jsonl',encoding='utf-8'):
    r=json.loads(l); d[r['n']]=r
import re
for a in sys.argv[2:]:
    r=d[a]; t=r['text']; w=int(sys.argv[1])
    print(f"### {a} {r['kind']} {r['date']} {r['language']} len{len(t)}")
    print(t if len(t)<=w else t[:w]+' ...CUT'); print()
