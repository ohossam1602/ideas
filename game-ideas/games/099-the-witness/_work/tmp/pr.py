import json,re,sys
D={}
for l in open('/home/claude/gmwork/games/099-the-witness/_work/reviews/raw.jsonl'):
    d=json.loads(l);D[d['n']]=d
import os
mode=sys.argv[1]
for n in sys.argv[2:]:
    t=re.sub(r'\s+',' ',D[n]['text'])
    if mode=='len':print(n,D[n]['language'],len(t),len(t.encode()))
    else:print(f"[{n} {D[n]['language'][:4]}] {t}\n")
