import json,re,sys
pat=re.compile(sys.argv[1],re.I); pre=sys.argv[2]; mx=int(sys.argv[3])
n=0
for l in open('reviews/raw.jsonl',encoding='utf8'):
    d=json.loads(l)
    if not d['n'].startswith(pre): continue
    t=(d.get('text') or d.get('review') or '').replace('\n',' ')
    for s in re.split(r'(?<=[.!?])\s+',t):
        if pat.search(s) and 30<len(s)<230:
            n+=1
            if n<=mx: print(d['n'],'|',s)
            break
