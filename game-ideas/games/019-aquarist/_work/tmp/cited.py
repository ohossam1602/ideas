import re,sys,json,os,glob
base=sys.argv[1]
rows={}
for l in open(os.path.join(base,'_work/reviews/raw.jsonl'),encoding='utf-8'):
    r=json.loads(l); rows[r['n']]=r
files=sorted(glob.glob(os.path.join(base,'[0-9][0-9]-*.md')))
use={}
for f in files:
    b=os.path.basename(f)[:2]
    for i,l in enumerate(open(f,encoding='utf-8'),1):
        for m in re.finditer(r'\b([NP]\d{1,3})\b',l):
            n=m.group(1)
            use.setdefault(n,[]).append((b,i))
print(len(use),'different reviews cited;', 'missing in raw:',[n for n in use if n not in rows])
order=sorted(use,key=lambda n:(n[0],int(n[1:])))
json.dump({n:use[n] for n in order},open('cited.json','w'))
print(' '.join(order))
print(sorted({k for r in rows.values() for k in r}))
