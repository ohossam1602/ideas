import json,re,sys
rows=[json.loads(l) for l in open('/home/user/gmwork/games/088-sons-of-the-forest/_work/reviews/raw.jsonl')]
print(rows[0].keys())
tot={'N':0,'P':0}; cut={'N':0,'P':0}; nc={'N':0,'P':0}
# lengths shown per portion
import glob
shown={}
for f in glob.glob('/home/user/gmwork/games/088-sons-of-the-forest/_work/reviews/*-0*.txt'):
    for l in open(f):
        m=re.match(r'\[([NP]\d+) \|',l)
        if m:
            c=re.search(r'\[\+(\d+) characters\]\s*$',l)
            shown[m.group(1)]=int(c.group(1)) if c else 0
for r in rows:
    k=r['n'][0]; tot[k]+=len(r.get('text') or r.get('review') or '')
    c=shown.get(r['n'],None)
    if c: cut[k]+=c; nc[k]+=1
    if c is None: print('not shown',r['n'])
print(tot,cut,nc)
json.dump(shown,open('/home/user/gmwork/games/088-sons-of-the-forest/_work/tmp/shown.json','w'))
