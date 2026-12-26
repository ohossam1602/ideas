import re,json,sys,io,os
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8')
base='D:/Omar Games/games/033-coffee-caravan/'
raw={}
for l in open(base+'_work/reviews/raw.jsonl',encoding='utf-8'):
    d=json.loads(l); raw[d['n']]=d
if len(sys.argv)>1 and sys.argv[1]=='keys':
    k=list(raw)[0]; print(raw[k]); sys.exit()
cit={}
for f in sorted(os.listdir(base)):
    if f.endswith('.md'):
        for i,l in enumerate(open(base+f,encoding='utf-8'),1):
            for m in re.finditer(r'\b([PN])(\d{1,4})\b',l):
                k=m.group(1)+m.group(2)
                cit.setdefault(k,[]).append((f[:2],i))
ks=sorted(cit,key=lambda k:(k[0],int(k[1:])))
print(len(ks),'cited reviews')
for k in ks:
    print(k, 'MISSING' if k not in raw else '', ' '.join('%s:%d'%x for x in cit[k]))
