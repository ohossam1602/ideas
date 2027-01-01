import json,sys
d={}
for l in open('/home/user/gmwork/games/088-sons-of-the-forest/_work/reviews/raw.jsonl',encoding='utf8'):
    r=json.loads(l); d[str(r.get('n'))]=r
import re
for a in sys.argv[1:]:
    k,_,s=a.partition(':')
    r=d.get(k)
    if not r: print(k,'NONE');continue
    t=r.get('text') or r.get('review') or ''
    st=int(s) if s else 0
    print('##',k,len(t),{x:r[x] for x in r if x not in('text','review')} if not s else '')
    print(t[st:].replace('\n',' / '))
