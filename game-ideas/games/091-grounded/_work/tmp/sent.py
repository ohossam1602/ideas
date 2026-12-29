import json,re,sys
R=[json.loads(l) for l in open('/home/user/gmwork/games/091-grounded/_work/reviews/raw.jsonl',encoding='utf8')]
kind=sys.argv[1]; M=int(sys.argv[2])
for pat in sys.argv[3:]:
    rx=re.compile(pat,re.I); c=0
    print('##',pat)
    for r in R:
        if not r['n'].startswith(kind) or r['language']!='english': continue
        t=re.sub(r'\s+',' ',r['text'])
        for s in re.split(r'(?<=[.!?])\s+',t):
            if 30<len(s)<190 and rx.search(s):
                print('  ',r['n'],r['date'][:7],int(r['hours_then'] or 0),'h',r['helpful'],':',s); c+=1; break
        if c>=M: break
