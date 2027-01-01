import json,re,sys
raw={}
for l in open('/home/user/gmwork/games/088-sons-of-the-forest/_work/reviews/raw.jsonl',encoding='utf-8'):
    d=json.loads(l); raw[str(d['n'])]=d
t=open(sys.argv[1],encoding='utf-8').read()
s=sorted(set(re.findall(r'\b[NP]\d{1,4}\b',t)),key=lambda x:(x[0],int(x[1:])))
print(' '.join(f"{x}:{raw[x]['date'][2:7]}" for x in s if x in raw))
