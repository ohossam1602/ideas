# ctx.py WIDTH "regex" [N|P|B] [max]: every hit in the whole reviews with its surroundings
import json,re,sys
L=[json.loads(l) for l in open('/home/claude/gmwork/games/080-pummel-party/_work/reviews/raw.jsonl')]
w=int(sys.argv[1]);R=re.compile(sys.argv[2],re.I);s=sys.argv[3] if len(sys.argv)>3 else 'B';mx=int(sys.argv[4]) if len(sys.argv)>4 else 80
k=0
for r in L:
    if s!='B' and r['n'][0]!=s: continue
    t=r['text'].replace('\n',' ')
    ms=list(R.finditer(t))
    if ms:
        k+=1
        if k<=mx: print(r['n'],r['date'][2:7],' ## '.join(t[max(0,m.start()-w):m.end()+w] for m in ms[:3]))
print('reviews:',k)
