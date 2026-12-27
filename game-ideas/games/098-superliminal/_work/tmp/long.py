import json,sys
R=[json.loads(l) for l in open('/home/user/gmwork/games/098-superliminal/_work/reviews/raw.jsonl')]
print(len(R), R[0].keys())
import re
tot=0
for r in R:
    t=r.get('text') or ''
    if len(t)>400: tot+=len(t)-300
print(tot)
