import json,re,sys
R=[json.loads(l) for l in open('/home/claude/gmwork/games/099-the-witness/_work/reviews/raw.jsonl')]
pat=sys.argv[1];k=int(sys.argv[2])
H=[]
for d in R:
    if d['lang']!='english' if 'lang' in d else False: continue
    for s in re.split(r'(?<=[.!?])\s+',d['text'].replace('\n',' ')):
        if 60<len(s)<420 and re.search(pat,s) and re.search(r'better|worse|unlike|like|more|less|instead|than|where|story',s): H.append((d['n'],s))
import random;random.seed(5);random.shuffle(H)
print('\n##',pat,len(H))
for h in H[:k]:print('-',*h)
