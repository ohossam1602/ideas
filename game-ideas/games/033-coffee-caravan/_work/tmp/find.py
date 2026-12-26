import re,json,sys,io
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8')
base='D:/Omar Games/games/033-coffee-caravan/'
pat=re.compile(sys.argv[1],re.I); w=int(sys.argv[2]) if len(sys.argv)>2 else 80
n=0
for l in open(base+'_work/reviews/raw.jsonl',encoding='utf-8'):
    d=json.loads(l); t=re.sub(r'\s+',' ',d['text']); m=pat.search(t)
    if m:
        n+=1
        if w>0: print(d['n'],d['date'],d['language'],'|',t[max(0,m.start()-w):m.end()+w])
print('HITS',n)
