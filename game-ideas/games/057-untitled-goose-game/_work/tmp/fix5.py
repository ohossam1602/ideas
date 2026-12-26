p='10-similar-games.md'
s=open(p,encoding='utf-8').read()
for a,b in (('Neighbours from Hell 16 texts (10 of them unhappy ones, mostly "that did it better" or "reminds me of")','Neighbours from Hell 16 texts (10 of them unhappy ones; the older game of the same kind)'),('Big Walk 5 (all from 2026)','Big Walk 5')):
    assert s.count(a)==1
    s=s.replace(a,b)
open(p,'w',encoding='utf-8',newline='\n').write(s)
