import json,re,sys,glob,random
sys.stdout.reconfigure(encoding='utf-8')
base='D:/Omar Games/games/044-madison/'
rows={}
for l in open(base+'_work/reviews/raw.jsonl',encoding='utf-8'):
    r=json.loads(l)
    if r.get('n'): rows[r['n']]=r
cited=[]
for f in ('08-what-players-liked.md','09-what-players-disliked.md'):
    for i,line in enumerate(open(base+f,encoding='utf-8'),1):
        for n in re.findall(r'\b[NP]\d{1,3}\b',line):
            if n in rows: cited.append((n,f[:2],i))
random.seed(4411)
uniq=sorted({c[0] for c in cited})
print(len(uniq),'unique cited reviews')
pick=random.sample(uniq,5)
print(pick,[c for c in cited if c[0] in pick])
for n in pick+['P96','P40','N155','N93']:
    r=rows.get(n)
    if r: print('=====',n,r['language'],r['hours_then'],'h helpful',r['helpful'],'|',r['text'][:900].replace('\n',' / '))
