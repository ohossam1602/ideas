import json,re,sys
w=int(sys.argv[1]); lim=int(sys.argv[2])
R=[json.loads(l) for l in open('/home/user/gmwork/games/067-overcooked-2/_work/reviews/raw.jsonl',encoding='utf8')]
for pat in sys.argv[3:]:
    p=re.compile(pat,re.I); n=0
    print('=====',pat)
    for r in R:
        t=(r['text'] or '').replace('\n',' ')
        ms=list(p.finditer(t))
        if not ms: continue
        n+=1
        if n>lim: continue
        last=-1; out=[]
        for m in ms[:4]:
            if m.start()<last: continue
            out.append(t[max(0,m.start()-w):m.end()+w]); last=m.end()+w
        print(r['n'],r['date'][:7],r['language'][:5],'|',' … '.join(out))
    print('   hits',n)
