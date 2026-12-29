import json,re,sys
R={}
for l in open('/home/user/gmwork/games/085-raft/_work/reviews/raw.jsonl',encoding='utf-8'):
    r=json.loads(l); R[r['n']]=r
for a in sys.argv[1:]:
    p=a.split(':'); n=p[0]; s=int(p[1]) if len(p)>1 else 0; e=int(p[2]) if len(p)>2 else 99999
    r=R[n]; t=re.sub(r'\s+',' ',r['text'])
    print('##',n,r['date'],r['language'],len(t)); print(t[s:e]); print()
