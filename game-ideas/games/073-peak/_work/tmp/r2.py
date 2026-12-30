import sys,json,re
R={}
for l in open('/home/claude/gmwork/games/073-peak/_work/reviews/raw.jsonl'):
    r=json.loads(l); R[r['n']]=r
for a in sys.argv[1:]:
    n,s,e=a.split(':'); r=R[n]; t=re.sub(r'\s+',' ',r['text'])
    print(f"[{n} {r['date']} {r['language'][:4]}] {t[int(s):int(e)]}\n")
