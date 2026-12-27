# s2.py width max pattern pattern ... : hits in all reviews, short
import json,re,sys
r=[json.loads(l) for l in open('/home/claude/gmwork/games/103-firewatch/_work/reviews/raw.jsonl')]
w=int(sys.argv[1]);n=int(sys.argv[2])
for p in sys.argv[3:]:
    h=[(x,m) for x in r for m in [re.search(p,x['text'],re.I)] if m]
    print('\n###',p,'neg',sum(x['kind'][0]=='n' for x,m in h),'pos',sum(x['kind'][0]=='p' for x,m in h))
    for x,m in h[:n]: print(' ',x['n'],'|',x['text'][max(0,m.start()-w):m.end()+w].replace('\n',' '))
