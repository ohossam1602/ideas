import json,re,sys
rows=[json.loads(l) for l in open('/home/user/gmwork/games/078-wobbly-life/_work/reviews/raw.jsonl',encoding='utf8')]
W=int(sys.argv[1]); 
for pat in sys.argv[2:]:
    rx=re.compile(pat,re.I); k=0
    print('=====',pat)
    for r in rows:
        if not r['n']: continue
        t=r['text'].replace('\n',' / ')
        ms=list(rx.finditer(t))
        if ms:
            k+=1
            if k<=45:
                m=ms[0]; print(r['n'],r['date'][:7],'|',t[max(0,m.start()-W):m.end()+W])
    print('  total',k)
