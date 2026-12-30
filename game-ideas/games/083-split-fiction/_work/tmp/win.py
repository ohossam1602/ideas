import json,re,sys
R={}
for l in open('/home/user/gmwork/games/083-split-fiction/_work/reviews/raw.jsonl',encoding='utf8'):
    d=json.loads(l); R[d['n']]=d
# args KEY:regex[:before:after]
for a in sys.argv[1:]:
    p=a.split('~'); k,rx=p[0],p[1]; b=int(p[2]) if len(p)>2 else 150; e=int(p[3]) if len(p)>3 else 250
    t=' '.join(R[k]['text'].split()); last=-1; n=0
    print('==',k,R[k]['date'],R[k]['language'],len(t))
    for m in re.finditer(rx,t,re.I):
        if m.start()<last: continue
        print('  ..',t[max(0,m.start()-b):m.end()+e]); last=m.end()+e; n+=1
        if n>=5: break
    if not n: print('  -- no --')
