import json,re,sys
R=[json.loads(l) for l in open('/home/user/gmwork/games/097-outer-wilds/_work/reviews/raw.jsonl')]
w=int(sys.argv[1]); mx=int(sys.argv[2])
for p in sys.argv[3:]:
    n=0; k=0
    out=[]
    for d in R:
        s=d['text']; ms=list(re.finditer(p,s,re.I))
        if ms:
            k+=1
            m=ms[0]
            out.append('  '+d['n']+': '+' '.join(s[max(0,m.start()-w):m.end()+w].split()))
    print('##',p,k)
    for x in out[:mx]: print(x)
