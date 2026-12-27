import json,sys
r=[json.loads(l) for l in open('/home/claude/gmwork/games/103-firewatch/_work/reviews/raw.jsonl')]
d={x['n']:x for x in r}
for a in sys.argv[1:]:
    k,_,o=a.partition(':'); print('=====',k,d[k]['date'],d[k]['text'][int(o or 0):])
