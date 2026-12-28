import json,re,sys,os,statistics as st
H=os.path.dirname(os.path.abspath(__file__)); G=os.path.abspath(H+'/../../..')
R={r['n']:r for r in json.load(open(H+'/all.json'))}; C={}
for f in('codes-neg.tsv','codes-pos.tsv'):
    for l in open(H+'/'+f): n,c=l.rstrip('\n').split('\t'); C[n]=set(c.split())
src=open(H+'/count.py').read()
ns={}
# points taken from counts.md, so that both agree
cm=open(G+'/_work/counts.md').read()
def pts(a):
    d={}
    for m in re.finditer(r'- \*\*'+a+r'-(\d+) (.*?)\*\* \((.*?)\)\. N:',cm): d[int(m[1])]=(m[2],set(m[3].split()))
    return d
PT={'9':pts('09'),'8':pts('08')}
N=[n for n in C if re.fullmatch(r'N\d+',n)]; P=[n for n in C if re.fullmatch(r'P\d+',n)]
sel=lambda cs,b:[n for n in b if C[n]&cs]
def cs(k):
    m=re.fullmatch(r'([89])-(\d+)',k)
    return PT[m[1]][int(m[2])][1] if m else {k}
def h(n): return float((R[n]['hours_then'] if R[n].get('hours_then') is not None else R[n]['hours_total']) or 0)
pc=lambda a,b:f'{100*a/b:.0f} %'
HB=[('under 2 hours',0,2),('2 to 5',2,5),('5 to 10',5,10),('10 and more',10,1e9)]
Y=['2022','2023','2024','2025','2026']
LG=[('English',['english']),('Chinese',['schinese','tchinese']),('Russian',['russian'])]
P4='2023-08-10'
MON='January February March April May June July August September October November December'.split()
mon=lambda d:f"{MON[int(d[5:7])-1]} {d[:4]}"
def share(k,base,groups): 
    out=[]
    for g in groups:
        b=[n for n in base if g(n)]; out.append((len(sel(cs(k),b)),len(b)))
    return out
hg=[lambda n,x=x,y=y:x<=h(n)<y for _,x,y in HB]; yg=[lambda n,y=y:R[n]['date'][:4]==y for y in Y]; lg=[lambda n,v=v:R[n]['language'] in v for _,v in LG]
MEND={1:'no',2:'price lowered in sales; nothing was added',3:'no',4:'no',5:'-',6:'no',7:'switches against rapid tapping (Patch 4); no difficulty choice, no skip',8:'no',9:'no',10:'many falls and crashes mended in 2022 and 2023; five named faults still reported in 2026',11:'no',12:'partly (Patches 3 and 4)',13:'no',14:'no',15:'a scratch trophy that did not count with mouse and keyboard (Hotfix 2)',16:'no',17:'no',18:'no',19:'no',20:'partly (Hotfix 2, Patch 4)',21:'no',22:'one cause (Patch 4); still reported in 2026',23:'no',24:'no',25:'switch to hide the cat\'s death (Patch 4)'}
def quote(m):
    kind,n,q,tag=m[1],m[2],m[3],m[4]
    r=R[n]; 
    if tag=='skip': return ''
    lang={'schinese':'Chinese','tchinese':'Chinese (traditional)','koreana':'Korean','brazilian':'Portuguese (Brazil)','latam':'Spanish (Latin America)'}.get(r['language'],r['language'].capitalize())
    nz=lambda s:re.sub(r'\s+',' ',s.replace('’',"'").replace('“','"').replace('”','"'))
    if tag!='tr' and nz(q) not in nz(r['text']): BAD.append((n,q))
    if tag=='tr' and r['language']=='english': BAD.append((n,'TR?',q))
    e=[n]+([f'translated from {lang}'] if tag=='tr' else ([lang] if r['language']!='english' else []))
    hh=h(n); e.append('under 1 h' if hh<1 else f'{hh:.0f} h'); e.append(mon(r['date']))
    if r['helpful']>=10: e.append(f"{r['helpful']:,} helpful")
    s=f'"{q}" ({", ".join(e)})'
    return s+'.' if kind else '- '+s
def tok(m):
    t=m[1]
    if t in('table9','table8'):
        a=t[-1]; o=[]
        if a=='9':
            o=['| # | Point | N of 999 | P of 998 | Mended? |','|---|---|---|---|---|']
            for i,(nm,c) in PT['9'].items(): x,y=len(sel(c,N)),len(sel(c,P)); o.append(f'| {i} | {nm} | {x} ({pc(x,999)}) | {y} ({pc(y,998)}) | {MEND[i]} |')
        else:
            o=['| # | What is liked | P of 998 | N of 999 |','|---|---|---|---|']
            for i,(nm,c) in PT['8'].items(): x,y=len(sel(c,N)),len(sel(c,P)); o.append(f'| {i} | {nm} | {y} ({pc(y,998)}) | {x} ({pc(x,999)}) |')
        return '\n'.join(o)
    def grid(base,a,ids,groups,heads,min_=0):
        sz=[sum(map(g,base)) for g in groups]
        o=['| Point | '+' | '.join(f'{x} ({s})' for x,s in zip(heads,sz))+' |','|---|'+'---|'*len(heads)]
        for i in ids: o.append(f'| {i}. {PT[a][i][0]} | '+' | '.join(pc(x,y) for x,y in share(f'{a}-{i}',base,groups))+' |')
        return '\n'.join(o)
    if t=='hourstable': return grid(N,'9',list(range(1,19))+[20,21,22],hg,[x[0] for x in HB])
    if t=='yeartable': return grid(N,'9',[1,2,3,4,5,6,7,8,9,10,11,12,13,18,22],yg,Y)
    if t=='langtable': return grid(N,'9',[1,2,4,5,7,14,16,17,19,21],lg,[x[0] for x in LG])
    if t=='yeartable8': return grid(P,'8',range(1,17),yg,Y)
    if t=='hourstable8': return grid(P,'8',[1,2,3,4,5,6,7,8,9,10,13,15,20,22],hg,[x[0] for x in HB])
    if t=='N:praise': return str(sum(any(x[0]=='+' for x in C[n]) for n in N))
    if t=='P:clean': 
        al=set().union(*(c for _,c in PT['9'].values())); return str(sum(not C[n]&al for n in P))
    m2=re.fullmatch(r'([89])-(\d+)',t)
    if m2:
        c=cs(t); x,y=len(sel(c,N)),len(sel(c,P)); a,b=f'N {x} ({pc(x,999)})',f'P {y} ({pc(y,998)})'
        return f'{a}, {b}' if m2[1]=='9' else f'{b}, {a}'
    k,v=t.split(':')
    if k in('N','n'): return str(len(sel(cs(v),N)))
    if k in('P','p'): return str(len(sel(cs(v),P)))
    pop=P if v[0]=='8' or k=='yp' else N
    if k=='h': s=share(v,pop,hg); return f'{pc(*s[0])} of the {"P" if pop is P else "N"} reviews under 2 hours, {pc(*s[1])} at 2 to 5, {pc(*s[2])} at 5 to 10, {pc(*s[3])} at 10 and more'
    if k in('y','yp'):
        s=share(v,pop,yg)
        if v[0]=='b': return ', '.join(f"{x[0]} N review{'' if x[0]==1 else 's'} of {y}" if i==0 else f'{x[0]} of {y}' for i,(x,y) in enumerate(zip(s,Y)))
        return ', '.join(f'{pc(*x)} in {y}' for x,y in zip(s,Y))
    if k=='l': s=share(v,pop,lg); return ', '.join(f'{l[0]} {pc(*x)}' for x,l in zip(s,LG))
    if k=='rf':
        b=[n for n in N if R[n]['refunded']]; x=len(sel(cs(v),b)); return f'{x} of {len(b)} ({pc(x,len(b))})'
    if k=='after': return str(sum(R[n]['date'][:10]>P4 for n in sel({v},N)))
    if k=='span':
        a,b=sel({v},N),sel({v},P); d=sorted(R[n]['date'] for n in a); return f"N {len(a)}, P {len(b)}. N reviews from {mon(d[0])} to {mon(d[-1])}, {sum(x[:10]>P4 for x in d)} of {len(a)} after Patch 4"
    raise SystemExit('token? '+t)
BAD=[]
for tpl,out in(('09.tpl','09-what-players-disliked.md'),('08.tpl','08-what-players-liked.md')):
    if not os.path.exists(H+'/'+tpl): continue
    s=open(H+'/'+tpl).read()
    s=re.sub(r'\{\{(i:)?([NP]\d+)\|(.*?)(?:\|(tr|x|skip))?\}\}',quote,s)
    s=re.sub(r'\[\[(.+?)\]\]',tok,s)
    s=re.sub(r'\n{3,}','\n\n',s)
    open(G+'/'+out,'w').write(s); print(out,len(s.split()),'words')
for b in BAD: print('BAD',b)
