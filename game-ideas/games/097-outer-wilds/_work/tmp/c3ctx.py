import json,re,sys
R={}
for l in open('/home/user/gmwork/games/097-outer-wilds/_work/reviews/raw.jsonl'):
    d=json.loads(l); R[d['n']]=d
for q in sys.argv[1:]:
    i,rx,w=(q.split('::')+['200'])[:3]
    d=R[i]; t=d['text']; w=int(w)
    ms=list(re.finditer(rx,t,re.I))
    print('##',i,d['date'],d['language'],d['hours_then'],rx,len(ms),'len',len(t))
    last=-1
    for m in ms[:8]:
        if m.start()<last: continue
        s=max(0,m.start()-w); e=m.end()+w; last=e
        print('   ...',t[s:e].replace('\n',' '))
