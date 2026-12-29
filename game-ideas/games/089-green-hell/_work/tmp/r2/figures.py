# recomputes from the codes the figures that stand inside the sentences of 08 and 09 (list in inside.json); used by cmp.py
import re,subprocess,sys,importlib.util
src=open('count.py').read().replace("os.path.abspath(__file__)","'/home/claude/run/game-ideas/games/089-green-hell/_work/tmp/r2/count.py'")
ns={}; exec(src,ns)
N,P,sel,C,R,h,P9,P8=[ns[k] for k in('N','P','sel','C','R','h','P9','P8')]
pc=lambda a,b:f'{100*a/b:.0f} %'
def part(base,g): return g
B=[(0,2),(2,10),(10,30),(30,1e9)]
GH=lambda base:[[n for n in base if a<=h(n)<b] for a,b in B]
D=lambda n:R[n]['date'][:10]
GE=lambda base:[[n for n in base if D(n)<'2019-09-05'],[n for n in base if '2019-09-05'<=D(n)<'2020-04-07'],[n for n in base if D(n)>='2020-04-07']]
GY=lambda base:[[n for n in base if D(n)[:4]==str(y)] for y in range(2018,2027)]
L=[['english'],['schinese','tchinese'],['turkish'],['russian'],['brazilian','portuguese']]
GL=lambda base:[[n for n in base if R[n]['language'] in v] for v in L]
c9={i:c for i,t,c in P9}; c8={i:c for i,t,c in P8}
def grid(pts,groups,heads,first='Point'):
    o=[f'| {first} | '+' | '.join(f'{x} ({len(g)})' for x,g in zip(heads,groups))+' |','|---|'+'---|'*len(groups)]
    for i,t,c in pts: o.append(f'| {i}. {t} | '+' | '.join(pc(len(sel(c,g)),len(g)) for g in groups)+' |')
    return '\n'.join(o)
HH=['under 2 h','2 to 10 h','10 to 30 h','30 h and more']; EE=['early access, to 4 Sep 2019','1.0 alone, to 6 Apr 2020','with co-op, from 7 Apr 2020']; YY=[str(y) for y in range(2018,2027)]; LL=['English','Chinese','Turkish','Russian','Portuguese']
MEND={1:'many hotfixes; frozen figure, broken saves and story items still reported in 2026',2:'came 7 April 2020; lost bags became rare, different worlds are still reported',3:'largely (2021 to 2023)',4:'own mix of dangers since 1.0',5:'slider since 1.0',6:'can be switched off; treating itself unchanged',7:'21 free additions',8:'partly (2020 to 2023)',9:'partly; no automatic save to rely on',10:'partly (2020, 2021)',11:'partly (2020 to 2022)',12:'no',13:'partly (2021 to 2025)',14:'-',15:'mostly; far plants jump since late 2023',16:'no',17:'pad reworked 2021; fighting hardly',18:'walls and fences 2023; missing natives no',19:'partly (2021, 2024)',20:'-',21:'partly (2019 to 2023)',22:'hardly',23:'new regions 2019, 2021, 2022',24:'own map since 1.0, no marks',25:'partly (2019 to 2021)'}
def tok(m):
    k=m[1]
    if k=='T8': return '\n'.join(f'| {i} | {t} | {len(sel(c,P))} ({pc(len(sel(c,P)),len(P))}) | {len(sel(c,N))} ({pc(len(sel(c,N)),len(N))}) |' for i,t,c in P8)
    if k=='T9': return '\n'.join(f'| {i} | {t} | {len(sel(c,N))} ({pc(len(sel(c,N)),len(N))}) | {len(sel(c,P))} ({pc(len(sel(c,P)),len(P))}) | {MEND[i]} |' for i,t,c in P9)
    if k.startswith('W8:'): c=c8[int(k[3:])]; a,b=len(sel(c,P)),len(sel(c,N)); return f'P {a} ({pc(a,len(P))}), N {b} ({pc(b,len(N))})'
    if k.startswith('W9:'): c=c9[int(k[3:])]; a,b=len(sel(c,N)),len(sel(c,P)); return f'N {a} ({pc(a,len(N))}), P {b} ({pc(b,len(P))})'
    if k[:2] in('n:','p:'): return str(len(sel(k[2:],N if k[0]=='n' else P)))
    mm=re.match(r'([hey l]?)(8|9):(\d+):(\d+)$',k)
    if mm:
        g={'h':GH,'e':GE,'y':GY,'l':GL}[mm[1]](P if mm[2]=='8' else N)[int(mm[4])]; c=(c8 if mm[2]=='8' else c9)[int(mm[3])]; return pc(len(sel(c,g)),len(g))
    if k in('y9m1:2','y9m1:8','y9m2:2','y9m2:8'): g=GY(N)[int(k[-1])]; return pc(len(sel(k[2:4],g)),len(g))
    if k=='buml': return str(len([n for n in sel('bu',N) if 'ml' in C[n]]))
    if k.startswith('med8:'): i=int(k[5:]); return f"{ns['st'].median(map(h,sel(c8[i],P) if i else P)):.0f}"
    if k.startswith('p30:'): return str(sum(h(n)>=30 for n in sel(c8[int(k[4:])],P)))
    if k=='e9sa': g=GE(N)[2]; return pc(len(sel('sa',g)),len(g))
    if k=='nany': return str(sum(any(x[0]=='+' for x in C[n]) for n in N))
    if k=='nocompl': a=set(' '.join(c9.values()).split()); return str(sum(not C[n]&a for n in P))
    if k=='bugspraise': return str(sum(any(x[0]=='+' for x in C[n]) for n in sel('bu cr',N)))
    if k in('nref','pref'): return str(sum(bool(R[n]['refunded']) for n in(N if k=='nref' else P)))
    rf=[n for n in N if R[n]['refunded']]
    if k=='mref': return f"{ns['st'].median(map(h,rf)):.1f}"
    if k=='refl': return ', '.join(f'{t[0].lower()+t[1:]} {len(sel(c,rf))} ({pc(len(sel(c,rf)),len(rf))})' for i,t,c in sorted(P9,key=lambda x:-len(sel(x[2],rf)))[:8])
    G={'G8h':lambda:grid(P8,GH(P),HH),'G9h':lambda:grid(P9,GH(N),HH),'G8e':lambda:grid(P8,GE(P),EE),'G9e':lambda:grid(P9,GE(N),EE),'G9y':lambda:grid(P9,GY(N),YY),'G8l':lambda:grid(P8,GL(P),LL),'G9l':lambda:grid(P9,GL(N),LL)}
    return G[k]()
