import json,sys
R={}
for l in open('reviews/raw.jsonl',encoding='utf-8'):
    r=json.loads(l); R[r['n']]=' '.join(r['text'].split())
for c in sys.argv[1].split(','):
    t=R[c]; lim=int(sys.argv[2]) if len(sys.argv)>2 else 3000
    print('=====',c,len(t)); print(t[:lim])
