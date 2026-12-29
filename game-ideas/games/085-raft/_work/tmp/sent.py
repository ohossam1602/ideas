import json,re,sys
pat=re.compile(sys.argv[1],re.I); kind=sys.argv[2]; mx=int(sys.argv[3])
c=0
for l in open('/home/user/gmwork/games/085-raft/_work/reviews/raw.jsonl',encoding='utf-8'):
    r=json.loads(l)
    if not r['n'] or r['n'][0]!=kind or r['language']!='english': continue
    t=re.sub(r'\s+',' ',r['text'])
    for s in re.split(r'(?<=[.!?])\s+',t):
        if pat.search(s) and 30<len(s)<210:
            print(r['n'],r['date'][:4],'|',s); c+=1; break
    if c>=mx: break
