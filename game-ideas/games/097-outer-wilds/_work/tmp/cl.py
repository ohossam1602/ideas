import json,re,sys
R={}
for l in open('/home/user/gmwork/games/097-outer-wilds/_work/reviews/raw.jsonl'):
    d=json.loads(l); R[d['n']]=d
w=int(sys.argv[1])
for a in sys.argv[2:]:
    n,p=a.split('=',1); s=' '.join(R[n]['text'].split())
    ms=list(re.finditer(p,s,re.I)); print('##',n,R[n]['language'],R[n]['date'],'len',len(s),'|',p,'|',len(ms))
    if not ms: print('   NONE:',s[:260]); continue
    last=-999;k=0
    for m in ms:
        if m.start()-last<w: continue
        last=m.start();k+=1
        if k>2: break
        print('   ..',s[max(0,m.start()-w):m.end()+w])
