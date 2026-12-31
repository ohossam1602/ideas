import json,re,sys
R=[json.loads(l) for l in open('/home/claude/gmwork/games/066-surgeon-simulator/_work/reviews/raw.jsonl')]
w=int(sys.argv[1])
for pat in sys.argv[2:]:
    n=0; out=[]
    for r in R:
        t=re.sub(r'\s+',' ',r['text'])
        m=re.search(pat,t,re.I)
        if m:
            n+=1; out.append(f"{r['n']}({r['date'][2:7]}): {t[max(0,m.start()-w):m.end()+w]}")
    print(f'## {pat} = {n}'); print('\n'.join(out[:26]))
