import json,re,sys
R=[json.loads(l) for l in open('/home/user/gmwork/games/085-raft/_work/reviews/raw.jsonl',encoding='utf-8')]
w=int(sys.argv[2]) if len(sys.argv)>2 else 110
mx=int(sys.argv[3]) if len(sys.argv)>3 else 40
pat=re.compile(sys.argv[1],re.I); c=0
hits=[]
for r in R:
    t=re.sub(r'\s+',' ',r['text'])
    ms=list(pat.finditer(t))
    if ms:
        hits.append(r['n'])
        last=-999
        for m in ms[:3]:
            if m.start()-last<w: continue
            last=m.start()
            if c<mx: print(r['n'],r['date'][:7],'|',t[max(0,m.start()-w):m.end()+w]); c+=1
print('HITS',len(hits))
