import re
t=open('steam/news.md').read().split('## Texts',1)[1]
ps=re.split(r'\n(?=### )',t)
print(len(ps))
ps=ps[1:][::-1]
out=''
for p in ps:
    p=re.sub(r'https?://\S+','',p); p=re.sub(r'\n\s*\n+','\n',p); p=re.sub(r'[ \t]+',' ',p)
    out+=p+'\n'
open('tmp/w1/newsrev.txt','w').write(out); print(len(out))
