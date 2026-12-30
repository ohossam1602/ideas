import json,re,sys
R={}
for l in open('/home/user/gmwork/games/084-subnautica/_work/reviews/raw.jsonl',encoding='utf8'):
    d=json.loads(l)
    if d.get('n'): R[d['n']]=d
for a in sys.argv[1:]:
    rid,rx=a.split(':',1); t=R[rid]['text'].replace('\n',' ')
    hs=list(re.finditer(rx,t,re.I)); print('##',rid,R[rid]['language'],len(t),rx,len(hs)); last=-999
    k=0
    for m in hs:
        if m.start()-last<250: continue
        last=m.start(); k+=1
        print('   …'+t[max(0,m.start()-130):m.end()+200]+'…')
        if k>=3: break
