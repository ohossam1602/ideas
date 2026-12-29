# build.py: fills src/09.md and src/08.md (prose written by hand) with figures from counts.md and the review data
import json,re,os
H=os.path.dirname(os.path.abspath(__file__)); G=H+'/../../../'
D={x['n']:x for x in json.load(open(H+'/all.json'))}; cm=open(H+'/../../counts.md').read()
MON='January February March April May June July August September October November December'.split()
LG={'schinese':'Chinese','tchinese':'Chinese (traditional)','koreana':'Korean','brazilian':'Portuguese (Brazil)','latam':'Spanish (Latin America)'}
def cite(m):
    n,t=m[1],m[2]; x=D[n]; h=x['hours_then'] if x['hours_then'] is not None else x['hours_total']; h=float(h or 0)
    hs='under 1 h' if h<1 else f'{h:,.0f} h'
    y,mo=x['date'][:4],MON[int(x['date'][5:7])-1]; a=[n]
    if t: a.append('translated from '+LG.get(x['language'],x['language'].capitalize()))
    elif x['language']!='english': a.append('written in English by a '+LG.get(x['language'],x['language'].capitalize())+' account')
    a+=[hs,f'{mo} {y}']
    if x['helpful']>=10: a.append(f"{x['helpful']:,} helpful")
    return '('+', '.join(a)+')'
part={c:(n,p) for c,n,p in re.findall(r'\n\| (\S+) \| [^|]*\| (\d+) \| (\d+) \| \d+ \|',re.search(r'## Parts and smaller.*?\n## ',cm,re.S)[0])}
def pts(sec): return {int(i):(t,n,a,p,b) for i,t,n,a,p,b in re.findall(r'\n\| (\d+) ([^|]*?) \| (\d+) \| (\d+) % \| (\d+) \| (\d+) % \|',re.search(r'\n## '+sec+r'.*?(?=\n## )',cm,re.S)[0])}
P9,P8=pts('09, complaints'),pts('08, praise')
for c,k in(('+d',6),('+E',7),('+S',22)): part[c]=(P8[k][1],P8[k][3])
def grid(sec,which,a,cols=None,min_=0):
    s=re.search(r'\n## '+sec+r'.*?(?=\n## )',cm,re.S)[0]
    for t in re.findall(r'(?:\n\|[^\n]*)+',s):
        L=t.strip().split('\n')
        if L[0].startswith(f'| {which} |') and f'| {a}-1 ' in t:
            o=[L[0].replace(f'| {which} |','| Point |'),L[1]]
            for l in L[2:]:
                m=re.match(rf'\| {a}-(\d+) ([^|]*?) \| (.*) \|$',l); o.append(f'| {m[1]}. {m[2]} | '+' | '.join(re.search(r'\((\d+ %)\)',c)[1] for c in m[3].split(' | '))+' |')
            return '\n'.join(o)
    raise SystemExit(('no grid',sec,which,a))
for f,P,a in(('09-what-players-disliked.md',P9,'09'),('08-what-players-liked.md',P8,'08')):
    s=H+f'/src/{a}.md'
    if not os.path.exists(s): continue
    t=open(s).read(); i=[0]
    def head(m):
        k=int(m[1]); i[0]=k; T,n,x,p,y=P[k]; F=f'N {n} ({x} %), P {p} ({y} %)' if a=='09' else f'P {p} ({y} %), N {n} ({x} %)'
        return f'### {k}. {T}\n**What.** {F}. '
    t=re.sub(r'### (\d+)\n\*\*What\.\*\* ',head,t)
    def row(m):
        k=int(m[1]); T,n,x,p,y=P[k]; c=(f'{n} ({x} %) | {p} ({y} %)' if a=='09' else f'{p} ({y} %) | {n} ({x} %)'); return f'| {k} | {T} | {c} |'
    t=re.sub(r'\| (\d+) \| @ \|',row,t)
    t=re.sub(r'\{([NP]\d+)(t?)\}',cite,t)
    t=re.sub(r'\{n:(\S+?)\}',lambda m:part[m[1]][0],t); t=re.sub(r'\{p:(\S+?)\}',lambda m:part[m[1]][1],t)
    t=re.sub(r'\{G:([^:}]*):([NP]):(\d\d)\}',lambda m:grid(m[1],m[2],m[3]),t)
    assert not re.search(r'\{[nNpPG]',t),re.search(r'\{[nNpPG].{0,40}',t)[0]
    open(G+f,'w').write(t); print(f,len(t))
