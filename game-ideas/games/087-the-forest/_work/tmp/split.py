import re
t=open('steam/news.md').read()
t=t[t.index('## Texts'):]
i=t.index('### 2018-06-08')
t=t[i:]
out=[]
for l in t.split('\n'):
    s=l.strip()
    if not s: continue
    if re.search(r'As always,? please|dedicated server, you will need to restart|^Hey [Ee]veryone|^For the full list|version to be compatible|^The team at|^the team at|^Thanks|^Hey Guys',s) and len(s)<330: continue
    out.append(s)
# join in chunks 60KB
b='';n=0
for l in out:
    if len(b)>62000:
        n+=1; open(f'tmp/news-{n:02d}.txt','w').write(b); b=''
    b+=l+'\n'
n+=1; open(f'tmp/news-{n:02d}.txt','w').write(b); print(n)
