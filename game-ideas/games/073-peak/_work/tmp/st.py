import json
R=[json.loads(l) for l in open('/home/claude/gmwork/games/073-peak/_work/reviews/raw.jsonl')]
import collections
for k in('negative','positive'):
    r=[x for x in R if x['kind']==k]
    L=[len(x['text']) for x in r]
    print(k,len(r),sum(L),max(L),sum(1 for l in L if l>600),sum(l-600 for l in L if l>600), sum(1 for l in L if l>1500))
