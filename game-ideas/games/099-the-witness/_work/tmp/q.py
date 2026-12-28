import json,re,sys
R=[json.loads(l) for l in open('/home/claude/gmwork/games/099-the-witness/_work/reviews/raw.jsonl')]
L=sys.argv[1];pat=sys.argv[2];k=int(sys.argv[3])
H=[]
for d in R:
    if d['n'][0]!=L: continue
    for s in re.split(r'(?<=[.!?])\s+',d['text'].replace('\n',' ')):
        if 25<len(s)<190 and s.isascii() and re.search(pat,s,re.I): H.append((d['n'],s))
import random
random.seed(3);random.shuffle(H)
print('##',pat,len(H))
for h in H[:k]:print(*h)
