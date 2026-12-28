import json,re,random
R=[json.loads(l) for l in open('/home/user/gmwork/games/097-outer-wilds/_work/reviews/raw.jsonl')]
src=open('/home/user/gmwork/games/097-outer-wilds/_work/tmp/themes.py').read()
rx=re.search(r"'play once / wish to forget':r'(.*)',\n",src).group(1)
c=re.compile(rx,re.I)
h=[r for r in R if r['n'][0]=='P' and c.search(r['text'])]
print(len(h))
random.seed(77)
for r in random.sample(h,40):
    ms=list(c.finditer(r['text']))[:3]
    print(r['n'],r['language'],' // '.join(re.sub(r'\s+',' ',r['text'][max(0,m.start()-50):m.end()+60]) for m in ms))
