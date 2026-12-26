import json,sys,io,re,statistics
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8')
base='D:/Omar Games/games/033-coffee-caravan/'
raw={}
for l in open(base+'_work/reviews/raw.jsonl',encoding='utf-8'):
    d=json.loads(l); raw[d['n']]=d
k=next(iter(raw.values())); print(sorted(k.keys())); 
print({a:(b if len(str(b))<80 else str(b)[:80]) for a,b in k.items()})
