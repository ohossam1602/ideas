rows=[l.rstrip('\n') for l in open('r2_rows.txt',encoding='utf8') if l.strip()]
import re
for r in rows:
    p=r.split(' | '); assert len(p)==4,(len(p),r[:80]); f,o,n,s=p
    t=open('../../'+f,encoding='utf8').read(); print(f,'count',t.count(o),'stray',r.count('|')-3)
