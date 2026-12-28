import json,re,sys
R=[json.loads(l) for l in open('/home/claude/gmwork/games/099-the-witness/_work/reviews/raw.jsonl')]
n=int(sys.argv[1]);w=int(sys.argv[2])
for p in sys.argv[3:]:
    H=[]
    for d in R:
        t=d['text'].replace('\n',' ')
        for m in re.finditer(p,t,re.I):
            H.append((d['n'],d['date'][:7],t[max(0,m.start()-w):m.end()+w])); break
    print(f'\n### {p[:70]} : {len(H)}')
    step=max(1,len(H)//n)
    for h in H[::step][:n]: print(*h)
