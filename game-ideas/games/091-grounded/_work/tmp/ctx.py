import json,re,sys
R={}
for l in open('/home/user/gmwork/games/091-grounded/_work/reviews/raw.jsonl',encoding='utf8'):
    r=json.loads(l)
    if r['n']: R[r['n']]=r
for a in sys.argv[1:]:
    n,p=a.split(':',1); r=R[n]; t=re.sub(r'\s+',' ',r['text']); m=re.search(p,t,re.I)
    print(n,int(r['hours_then'] or 0),'h |', t[max(0,m.start()-110):m.end()+130] if m else 'NO HIT '+t[:200])
