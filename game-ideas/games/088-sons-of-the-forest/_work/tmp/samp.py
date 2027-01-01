import json,random,re,sys
rows=[json.loads(l) for l in open('reviews/raw.jsonl',encoding='utf-8')]
k=sys.argv[1]; n=int(sys.argv[2]); seed=int(sys.argv[3]); cut=int(sys.argv[4])
s=[r for r in rows if r['n'][0]==k]; random.seed(seed)
for r in sorted(random.sample(s,n),key=lambda r:int(r['n'][1:])):
    print(r['n'],r['language'][:4],re.sub(r'\s+',' ',r['text'])[:cut])
