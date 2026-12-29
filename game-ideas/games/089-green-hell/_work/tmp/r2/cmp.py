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
# figures inside the sentences: inside.json holds [file, key, words before it, value]; figures.py computes each key again
import json,sys,os; sys.path.insert(0,os.getcwd()); import figures as F
T={}
for f,key,pre,v in json.load(open('inside.json')):
    t=T.setdefault(f,open(G+f).read()); k+=1; now=F.tok(re.match(r'\{(.*)\}','{'+key+'}'))
    if now!=v or pre+v not in t: bad+=1; print(f,'inside',key,repr(pre),'written',v,'counted',now,'' if pre+v in t else '(sentence changed: look by hand)')
# typed by hand
H=lambda x,o,f: (o in open(G+f).read(), x)
N,P=F.N,F.P; med=lambda b:F.ns['st'].median(len(F.R[n]['text']) for n in b)
g=F.GE(N); m=F.sel(F.c9[25],N); y=F.GY
for f,words,val,want in (
 ('09-what-players-disliked.md','Lost saves rose from 3 % of the N reviews',100*len(F.sel('sa',g[0]))/len(g[0]),3),
 ('09-what-players-disliked.md','29 of the 47 were written within the first two hours',sum(F.h(n)<2 for n in m),29),
 ('09-what-players-disliked.md','567 signs in 2018, 286 in 2026',med(y(N)[0]),567),('09-what-players-disliked.md','286 in 2026',med(y(N)[8]),286),
 ('08-what-players-liked.md','952 signs in 2018, 303 in 2026',med(y(P)[0]),952),('08-what-players-liked.md','303 in 2026',med(y(P)[8]),303)):
    k+=1
    if words not in open(G+f).read() or abs(val-want)>0.6: bad+=1; print(f,words,val)
print('compared',k,'bad',bad)
