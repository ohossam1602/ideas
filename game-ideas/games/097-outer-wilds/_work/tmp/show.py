import json,sys
want=sys.argv[1:]
R={}
for l in open('/home/user/gmwork/games/097-outer-wilds/_work/reviews/raw.jsonl'):
    d=json.loads(l); R[d['n']]=d
for w in want:
    d=R[w]; print('=====',w,d['language'],d['date'],d['hours_then'],'h',len(d['text'])); print(' '.join(d['text'].split()))
