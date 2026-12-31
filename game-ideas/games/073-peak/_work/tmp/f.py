import json,re,sys
R={}
for l in open('/home/claude/gmwork/games/073-peak/_work/reviews/raw.jsonl'):
    r=json.loads(l); R[r['n']]=r
for a in sys.argv[1:]:
    p=a.split(':'); r=R[p[0]]; t=re.sub(r'(.)\1{6,}',r'\1\1\1',re.sub(r'\s+',' ',r['text']))
    s=int(p[1]) if len(p)>1 else 0; e=int(p[2]) if len(p)>2 else 99999
    print(f"[{p[0]} {r['date']} {r['hours_then']}h {len(t)}] {t[s:e]}\n")
