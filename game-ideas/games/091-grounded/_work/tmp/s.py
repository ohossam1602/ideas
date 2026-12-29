import json,re,sys
# usage: s.py width pattern [pattern...]: every review hit with context
R=[json.loads(l) for l in open('/home/user/gmwork/games/091-grounded/_work/reviews/raw.jsonl',encoding='utf8')]
w=int(sys.argv[1])
for p in sys.argv[2:]:
    print('=====',p)
    for r in R:
        if not r['n']: continue
        t=re.sub(r'\s+',' ',r['text'] or '')
        ms=list(re.finditer(p,t,re.I))
        if ms:
            last=-1; out=[]
            for m in ms[:4]:
                if m.start()<last: continue
                a=max(0,m.start()-w); b=min(len(t),m.end()+w); last=b
                out.append(t[a:b])
            print(r['n'],r['date'][:7],int(r['hours_then'] or 0),'|',' // '.join(out))
