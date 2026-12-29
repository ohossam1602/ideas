import re
t=open('newsrev.txt').read()
ps=re.split(r'\n(?=### 20)', '\n'+t)
o=[];seen=set()
for p in ps:
    h=p.strip().split('\n')[0]
    if re.search('StarRupture|Zefyr|Medieval Dynasty|Forever Skies|Chimera|Steam Award|Makeship|broadcasting',h): 
        p=p.strip()[:700]
    lines=[]
    for l in p.split('\n'):
        l=l.strip()
        if len(l)>60 and l in seen: continue
        seen.add(l)
        if re.match(r'(Stay safe|Follow us|Creepy Jar Team|Facebook|Twitter|Discord|Hello Adventurers|Hey Adventurers|Adventurers!|\[?/?img)',l): continue
        if l: lines.append(l)
    o.append('\n'.join(lines))
s='\n'.join(o); print(len(s))
i=0;n=0
parts=[]
while i<len(s):
    j=min(i+29000,len(s))
    if j<len(s): j=s.rfind('\n',i,j)
    n+=1; open(f'n{n:02d}.txt','w').write(s[i:j]); i=j
print(n)
