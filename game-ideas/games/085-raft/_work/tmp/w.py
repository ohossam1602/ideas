import json,re,sys
R=[json.loads(l) for l in open('/home/user/gmwork/games/085-raft/_work/reviews/raw.jsonl',encoding='utf-8')]
w=int(sys.argv[1])
for g in sys.argv[2:]:
    pat=re.compile(g,re.I); print('##',g[:60])
    for r in R:
        if not r['n']: continue
        t=re.sub(r'\s+',' ',r['text'])
        for i,m in enumerate(pat.finditer(t)):
            if i>2: break
            print(r['n'],r['date'][:4],'|',t[max(0,m.start()-w):m.end()+w])
