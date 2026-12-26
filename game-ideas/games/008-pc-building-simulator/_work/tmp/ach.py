import sys,re
sys.stdout.reconfigure(encoding='utf-8')
pairs=[]
for f,head in (('pages/vgtimes-ru-games-pc-building-simulator-achievements-and-trophies-812cf.txt','достижения 1 — 50'),('pages/vgtimes-ru-games-pc-building-simulator-achievements-and-trophies-steam-page-2-9c92b.txt','достижения 51 — 94')):
    L=open(f,encoding='utf-8').read().split('\n')
    i=next(k for k,l in enumerate(L) if l.startswith('## 94') and head in l)
    body=[]
    for l in L[i+1:]:
        if l.startswith('←'): 
            if body: break
            continue
        s=l.strip()
        if not s or s=='Секретное достижение' or s.startswith('Нажмите на кнопку'): continue
        body.append(s)
    print(f, len(body))
    pairs+=list(zip(body[0::2],body[1::2]))
print(len(pairs))
for n,(a,b) in enumerate(pairs,1): print(n,'|',a,'|',b)
