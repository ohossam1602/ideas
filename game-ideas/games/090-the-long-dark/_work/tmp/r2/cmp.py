# compares the figures written in 08 and 09 with counts.md
import re
G='../../../'; cm=open('../../counts.md').read(); bad=0; k=0
def rows(sec):
    m=re.search(r'\n## '+sec+r'.*?\n(.*?)(?=\n## )',cm,re.S); return m[1]
P9={int(a):(int(n),int(p)) for a,n,p in re.findall(r'\| (\d+) [^|]*\| (\d+) \| \d+ % \| (\d+) \|',rows('09, complaints'))}
P8={int(a):(int(n),int(p)) for a,n,p in re.findall(r'\| (\d+) [^|]*\| (\d+) \| \d+ % \| (\d+) \|',rows('08, praise'))}
for f,D,o in(('09-what-players-disliked.md',P9,0),('08-what-players-liked.md',P8,1)):
    t=open(G+f).read()
    for i,(n,p) in D.items():
        s=re.search(rf'\n### {i}\. .*?\n(.*?)(?=\n##)',t,re.S)[1]; m=re.search(r'\*\*What\.\*\* ([NP]) (\d+) \((\d+) %\), ([NP]) (\d+) \((\d+) %\)',s)
        g={m[1]:int(m[2]),m[4]:int(m[5])}; row=re.search(rf'\n\| {i} \| [^|]*\| (\d+) \((\d+) %\) \| (\d+) ',t); x=(int(row[1]),int(row[3])); x=x if o==0 else x[::-1]
        k+=2
        if g!={'N':n,'P':p} or x!=(n,p): bad+=1; print(f,i,g,x,(n,p))
    # shares by hours / years / languages in the grids
    for i,cells in re.findall(r'\n\| (\d+)\. [^|]*\| ((?:\d+ % \| ?)+)',t):
        v=re.findall(r'(\d+) %',cells); c=re.findall(rf'\| {"09" if o==0 else "08"}-{i} [^|]*\| (.*)',cm); k+=1
        if not any(re.findall(r'\((\d+) %\)',l)[:len(v)]==v for l in c): bad+=1; print(f,'grid',i,v)
print('compared',k,'bad',bad)
