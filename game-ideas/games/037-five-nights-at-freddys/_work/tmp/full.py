import json,sys,io
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8')
R={}
for line in open('_work/reviews/raw.jsonl',encoding='utf-8'):
    d=json.loads(line); R[d['n']]=d
for a in sys.argv[1:]:
    n,_,k=a.partition(':'); t=R[n]['text']
    if k:
        import re
        m=re.search(k,t,re.I); i=m.start() if m else 0
        print('---',n,R[n]['language'],len(t),'|',t[max(0,i-500):i+600])
    else:
        print('---',n,R[n]['language'],len(t),'|',t[:1300])
