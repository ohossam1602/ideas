import re
G='/home/claude/run/game-ideas/games/090-the-long-dark/'
cm=open(G+'_work/counts.md').read()
def sec(h):
    m=re.search(r'\n## '+re.escape(h)+r'.*?\n(.*?)(?=\n## )',cm,re.S);return m[1]
HE={'hours':'By hours played when written','year':'By year of the first writing','ea':'First written before 1 August 2017','lang':'By language'}
def tab(which,a,base):
    # tables in a section, header starts with | N | or | P |
    out={}
    for block in re.split(r'\n(?=\| [NP] \| )',sec(HE[which])):
        m=re.match(r'\n*\| ([NP]) \| ',block)
        if not m or m[1]!=base: continue
        r=re.findall(rf'\| {a}-(\d+) [^|]*\| (.*) \|',block)
        if r:
            for i,c in r: out[int(i)]=re.findall(r'\((\d+) %\)',c)
    assert out,(which,a,base);return out
n=0
for f,a,b in(('08-what-players-liked.md','08','P'),('09-what-players-disliked.md','09','N')):
    t=open(G+f).read(); parts=re.split(r'(?m)^(?=## )',t)
    for k,p in enumerate(parts):
        h=p.split('\n',1)[0]
        w='hours' if h.startswith('## By hours') or h.startswith('## Why people stop') else 'year' if h.startswith('## By year') else 'ea' if h.startswith('## Early access') else 'lang' if h.startswith('## By language') else None
        if not w: continue
        T=tab(w,a,b)
        def rep(m):
            global n
            i=int(m[1]);new=f'| {i}. {m[2]}| '+' | '.join(x+' %' for x in T[i])+' |'
            if new!=m[0]: n+=1; print(a,w,m[0],'->',new)
            return new
        parts[k]=re.sub(r'(?m)^\| (\d+)\. ([^|]*)\| (?:\d+ % \| ?)+$',rep,p)
    t=''.join(parts)
    main=dict((int(i),(int(x),int(y))) for i,x,y in re.findall(r'\| (\d+) [^|]*\| (\d+) \| \d+ % \| (\d+) \| \d+ % \|',sec('09, complaints' if a=='09' else '08, praise')))
    for i,(x,y) in main.items():
        fx=f'{x} ({100*x/998:.0f} %)';fy=f'{y} ({100*y/996:.0f} %)'
        A,B=(fx,fy) if a=='09' else (fy,fx)
        def r1(m):
            global n
            new=f'| {i} | {m[1]} | {A} | {B} |'
            if new!=m[0]: n+=1; print(a,m[0],'->',new)
            return new
        t,c=re.subn(rf'(?m)^\| {i} \| ([^|]*?) \| \d+ \(\d+ %\) \| \d+ \(\d+ %\) \|',r1,t); assert c==1,(a,i,c)
        L=('N','P') if a=='09' else ('P','N')
        def r2(m):
            global n
            new=m[1]+f'**What.** {L[0]} {A}, {L[1]} {B}'
            if new!=m[0]: n+=1; print(a,i,m[0][-60:],'->',new[-60:])
            return new
        t,c=re.subn(rf'(\n### {i}\. [^\n]*\n)\*\*What\.\*\* {L[0]} \d+ \(\d+ %\), {L[1]} \d+ \(\d+ %\)',r2,t); assert c==1,(a,i,c)
    open(G+f,'w').write(t)
print('changed',n)
