import json,re
B='/home/claude/run/game-ideas/'
R={r['n']:r for r in json.load(open(B+'games/090-the-long-dark/_work/tmp/r2/all.json'))}
L=re.findall(r'^\| ([NP]\d+) \| \+dv',open(B+'checks/090-2.md').read(),re.M)
C={}
for f in('neg','pos'):
    for l in open(B+f'games/090-the-long-dark/_work/tmp/r2/codes-{f}.tsv'):
        a,b=l.rstrip('\n').split('\t');C[a]=b
o=[]
for n in L:
    r=R[n]; o.append(f"=== {n} {r['date'][:10]} h{r['hours_then']} {r['language']} [{C[n]}]\n{r['text']}\n")
s=[];cur='';k=0;sz=[len(x) for x in o];print(len(L),sum(sz),sorted(zip(sz,L))[-12:])
for x in o:
    if len(cur)+len(x)>24000 and cur: s.append(cur);cur=''
    cur+=x
s.append(cur)
for i,x in enumerate(s): open(B+f'games/090-the-long-dark/_work/tmp/repair2/dv{i+1:02}.txt','w').write(x)
print(len(s))
