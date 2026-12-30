import json,sys
R={}
for l in open('/home/user/gmwork/games/083-split-fiction/_work/reviews/raw.jsonl',encoding='utf8'):
    d=json.loads(l); R[d['n']]=d
for k in sys.argv[1:]:
    d=R[k]; print('=====',k,d['date'],d['hours_then'],d['language']); print(' '.join(d['text'].split())); print()
