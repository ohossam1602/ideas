import json,re,sys
R={}
for l in open('/home/user/gmwork/games/091-grounded/_work/reviews/raw.jsonl',encoding='utf8'):
    r=json.loads(l)
    if r['n']: R[r['n']]=r
for a in sys.argv[1:]:
    p=a.split(':'); r=R[p[0]]; t=re.sub(r'\s+',' ',r['text'])
    a=int(p[1]) if len(p)>1 else 0; b=int(p[2]) if len(p)>2 else a+2500
    print('##',p[0],r['date'],int(r['hours_then'] or 0),r['language'],r['kind'],len(t),'|',t[a:b]); print()
