import sys; sys.path.insert(0,'/home/claude/gmwork/games/073-peak/_work/tmp')
import json,re
R={}
for l in open('/home/claude/gmwork/games/073-peak/_work/reviews/raw.jsonl'):
    r=json.loads(l); R[r['n']]=r
cap=int(sys.argv[1])
for n in sys.argv[2:]:
    r=R[n]; t=re.sub(r'(.)\1{6,}',r'\1\1\1',re.sub(r'\s+',' ',r['text']))
    print(f"[{n} {r['date']} {r['hours_then']}h {r['language'][:4]}] {t[:cap]}{' ...CUT' if len(t)>cap else ''}\n")
