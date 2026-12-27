import json,sys
D={}
for l in open('/home/user/gmwork/games/098-superliminal/_work/reviews/raw.jsonl',encoding='utf-8'):
    r=json.loads(l);D[r['n']]=r
for n in sys.argv[1:]:
    r=D[n];print('=====',n,r['date'],r['language'],r['helpful'],len(r['text']));print(r['text'])
