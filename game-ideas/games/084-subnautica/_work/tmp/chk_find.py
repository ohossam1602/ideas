import json,re,sys
R=[json.loads(l) for l in open('/home/user/gmwork/games/084-subnautica/_work/reviews/raw.jsonl',encoding='utf8')]
w=int(sys.argv[1]); mx=int(sys.argv[2])
for rx in sys.argv[3:]:
    c=re.compile(rx,re.I); hits=[]
    for d in R:
        if not d.get('n'): continue
        for m in c.finditer(d['text']):
            hits.append((d['n'],d['date'],d['language'],d['text'][max(0,m.start()-w):m.end()+w].replace('\n',' '))); 
    print('=====',rx,'| hits',len(hits),'| reviews',len({h[0] for h in hits}))
    seen={}
    k=0
    for h in hits:
        seen[h[0]]=seen.get(h[0],0)+1
        if seen[h[0]]>2: continue
        print(h[0],h[1],h[2],'…'+h[3]+'…'); k+=1
        if k>=mx: break
