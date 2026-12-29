import re
D='/home/user/gmwork/games/085-raft/'
rows=[l.rstrip('\n') for l in open(D+'_work/tmp/rows2.txt',encoding='utf-8') if l.strip()]
F={}
ok=0
for l in rows:
    p=[x.strip() for x in l.strip().strip('|').split('|')]
    if len(p)!=4: print('COLS',len(p),l[:90]);continue
    f,o,n,s=p
    if f not in F: F[f]=[open(D+f,encoding='utf-8').read()]*1+[None]; F[f][1]=F[f][0]
    a=F[f][0].count(o); b=F[f][1].count(o)
    if a==1 and b==1: ok+=1; F[f][1]=F[f][1].replace(o,n)
    else: print('BAD',a,b,f,o[:80])
print('rows',len(rows),'ok',ok)
