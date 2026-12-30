import json,re,sys
pat=re.compile(sys.argv[1],re.I); w=int(sys.argv[2]) if len(sys.argv)>2 else 140; mx=int(sys.argv[3]) if len(sys.argv)>3 else 40
k=0
for l in open('/home/user/gmwork/games/081-it-takes-two/_work/reviews/raw.jsonl',encoding='utf-8'):
    r=json.loads(l); t=re.sub(r'\s+',' ',r['text'])
    m=pat.search(t)
    if m:
        k+=1
        if k<=mx: print(r['n'],r['language'][:4],'…',t[max(0,m.start()-w):m.end()+w])
print('hits',k)
