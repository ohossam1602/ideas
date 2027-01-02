import json,re,sys
B='/home/user/gmwork/games/046-bramble-the-mountain-king/_work/'
d=[json.loads(l) for l in open(B+'reviews/raw.jsonl')]
def show(p,w=110,only=None):
    r=re.compile(p,re.I); print('\n###',p[:90])
    for x in d:
        if only and x['n'][0]!=only: continue
        m=r.search(x['text'] or '')
        if m:
            s=max(0,m.start()-w); print(x['n'],x['date'],x['language'],'|',(x['text'][s:m.end()+w]).replace('\n',' '))
for p in sys.argv[1:]: show(p)
