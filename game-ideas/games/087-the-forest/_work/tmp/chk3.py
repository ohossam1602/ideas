import json,re,sys
R=[json.loads(l) for l in open('/home/claude/gmwork/games/087-the-forest/_work/reviews/raw.jsonl')]
w=int(sys.argv[1]);k=int(sys.argv[2])
for pat in sys.argv[3:]:
    print('#####',pat)
    for d in R:
        t=d['text']
        for m in list(re.finditer(pat,t,re.I))[:k]:
            print(d['n'],d['date'][:7],'|',t[max(0,m.start()-w):m.end()+w].replace('\n',' '))
