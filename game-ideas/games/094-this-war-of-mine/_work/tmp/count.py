import collections,re,json
R={}
for l in open('reviews/raw.jsonl',encoding='utf8'):
    r=json.loads(l); 
    n=r['n']; k=('N' if r['kind']=='negative' else 'P')+re.sub(r'\D','',str(n)); R[k]=r
C={}
for l in open('codes.txt',encoding='utf8'):
    a=l.split()
    if a and a[0][0] in 'NP': C[a[0]]=set(a[1:])
print(len(C),sum(k[0]=='N' for k in C),sum(k[0]=='P' for k in C),len(R))
comp='REP SLOW COMB CTRL NOTUT MICRO ONE BAG RNG RAID HARD EASY SAVE MOOD SHALLOW REAL DEPR BUG PRICE UI PAD AI POL TRANS ACC DLC ENDING'.split()
mer='ANTI EMO ATMO ART MUS SURV REPL STORY THINK ADD MOD CHAR EASYC CHEAP'.split()
allc=collections.Counter(c for v in C.values() for c in v); print([c for c in allc if c not in comp+mer],allc)
def yr(k): return R[k]['date'][:4] if k in R else '?'
out={}
for c in comp+mer:
    n=[k for k in C if c in C[k] and k[0]=='N']; p=[k for k in C if c in C[k] and k[0]=='P']
    y=collections.Counter(yr(k) for k in n+p)
    print(f'{c:8} N{len(n):4} P{len(p):4}',dict(sorted(y.items())))
print('none', sum(1 for k in C if C[k]<={'-'} and k[0]=='N'),sum(1 for k in C if C[k]<={'-'} and k[0]=='P'))
print(collections.Counter(yr(k) for k in C if k[0]=='N'));print(collections.Counter(yr(k) for k in C if k[0]=='P'))
with open('lists.txt','w') as f:
    for c in comp+mer:
        for s in 'NP':
            f.write(c+' '+s+': '+' '.join(k for k in C if c in C[k] and k[0]==s)+'\n')
