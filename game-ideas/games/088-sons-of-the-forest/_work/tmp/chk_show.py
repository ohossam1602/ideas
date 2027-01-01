import json,sys
ids=sys.argv[1:]
m={}
for l in open('/home/user/gmwork/games/088-sons-of-the-forest/_work/reviews/raw.jsonl'):
    r=json.loads(l)
    n=r.get('n'); m[str(n)]=r
k=list(m.values())[0]
for i in ids:
    r=m.get(i)
    if r is None: print(i,'NONE',list(m)[:3]); continue
    print('#####',i,{a:b for a,b in r.items() if a not in('text','review') and not isinstance(b,(dict,list))})
    print((r.get('text') or r.get('review'))[:9000]); print()
