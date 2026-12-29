#!/usr/bin/env python3
# Counts the points of 08 and 09 from codes-neg.tsv and codes-pos.tsv and writes _work/counts.md
import json,os,re,statistics as st
H=os.path.dirname(os.path.abspath(__file__)); G=os.path.abspath(H+'/../../..')
R={r['n']:r for r in json.load(open(H+'/all.json'))}; C={}
for f in('codes-neg.tsv','codes-pos.tsv'):
    for l in open(H+'/'+f):
        n,c=l.rstrip('\n').split('\t'); assert n not in C,n; C[n]=set(c.split())
assert set(C)==set(R)
N=[n for n in R if n[0]=='N']; P=[n for n in R if n[0]=='P']; M=[n for n in R if n[0]=='M']
key=lambda n:(n[0]=='M',int(''.join(x for x in n if x.isdigit())))
def sel(codes,base): s=set(codes.split()); return sorted([n for n in base if C[n]&s],key=key)
# order fixed on 2026-12-29 after 08 and 09 were written: a later correction of codes must not renumber the points
P9=[('Bugs and crashes','bu cr'),('Co-op: first missing, then broken','ml mm hk'),('Clumsy crafting and building','cb'),('Too hard, unfair','di un'),('Needs that drain too fast','nt tf fk'),('Wounds, leeches and sanity','wd le sn'),
('Little to do, boring','fw bo'),('Grind and chores','gr rn'),('Saving and lost saved games','sa sv'),('Jaguars, snakes and other animals','an'),('No explanation','tu'),('Unrealistic after all','re'),('Bag, menus and notebook','in ui'),('Another survival game does it better','fe'),
('Low frame rate, heavy load','pe'),('The story disappoints','st sh'),('Controls and fighting','co fi'),('Natives','tb ts bd'),('Too easy once set up','ea'),('Makers and updates','up dv'),('Missing options','op cs'),('Things that cannot be found','rs'),('Small, fixed, narrow map','mp sd li'),('Lost','lo qu'),('Motion sickness','ms')]
P8=[('Hard, but it can be learned','+h +R'),('Survival with depth','+s'),('The story and its ending','+t +e +y'),('Tension and atmosphere','+i +a'),('The look of the jungle','+l'),('Playing together','+k'),('Wounds, illness and looking at the own body','+w'),('Sound and voices','+u'),('Four needs instead of one hunger','+n'),
('Set above other survival games','+F'),('Worth the money','+$'),('Crafting','+c'),('The makers, their updates and translations','+d +T'),('Exploring with map and compass','+x'),('Building','+b'),('The mind that breaks','+m'),('Runs well','+v'),('Long hours, a second run','+r'),('Difficulty settings and modes','+o'),
('No zombies, only nature','+N'),('Bag and controls','+in +co'),('Spirits of Amazonia','+p'),('Something for real life','+j'),('Keeping animals','+z')]
P9=[(i+1,t,c) for i,(t,c) in enumerate(P9)]; P8=[(i+1,t,c) for i,(t,c) in enumerate(P8)]
SUB=[('bu','bugs'),('cr','crash, black screen, does not start'),('b1','things vanish, sink into the ground or fly off'),('b2','endless "saving", the game is never written'),('b3','story item, trigger or person missing, story blocked'),('b4','figure frozen, keys dead, an item stuck in the hand'),('b5','grappling hook and climbing'),('b6','fell through the world or was thrown about'),('b7','bow does not shoot or gets stuck'),('b8','natives in T-pose, stuck, or no longer appearing'),('b9','the loaded game puts one on an empty flat plain or without things'),
('ml','co-op badly made'),('mm','co-op missing (before April 2020)'),('m1','guests lose bag, place or progress'),('m2','players see different things: natives, animals, time, friend'),('m3','connection drops'),('m4','no story or aim in co-op'),('m5','the end of the story shows only for the host or some'),('hk','cheats or strangers in open games'),
('di','too hard, unforgiving'),('un','unfair, out of nowhere'),('nt','needs drain too fast, meters all the time'),('tf','days or the body run too fast'),('fk','food spoils too fast'),('wd','wounds, illness, treating oneself tiresome'),('le','leeches and worms (inside wd)'),('sn','sanity disliked'),
('fw','little to do, content thin'),('bo','boring'),('gr','grind, chores'),('rn','walking to and fro, no quick travel'),('sa','lost or broken saved game'),('sv','saving only by hand at a shelter, few slots'),('in','bag, weight'),('ui','menus, notebook, clicks'),('st','story or ending disliked'),('sh','story short'),
('tb','natives: too often, silly, broken'),('ts','natives appear out of nowhere or inside the base (inside tb)'),('bd','natives tear down what was built (inside tb)'),('op','option missing'),('cs','feels like a console game'),('lo','lost, no marker'),('qu','quests badly made'),('co','keys, pad, moving'),('fi','fighting'),('mp','map small'),('sd','the same map and spots each time'),('li','one laid-out path'),('up','updates broke things, bugs left for years, too slow'),('dv','makers blamed'),
('dl','things lost on dying'),('so','sound, voices, his talk'),('lk','the look'),('pr','too dear, only in a sale'),('tr','language missing or bad'),('am','Spirits of Amazonia disliked'),('ah','keeping animals disliked'),('vr','VR sold apart'),('ho','disgusting'),('po','politics'),('hy','overrated'),('rf','says it was given back'),('xq','other'),
('+t','story'),('+e','ending or twist'),('+y','moved'),('+h','hard, and liked for it'),('+R','learn by dying, hard but fair'),('+i','tension, fear, being drawn in'),('+a','atmosphere'),('+d','makers and updates'),('+T','own language'),('+in','bag'),('+co','controls'),('+f','fighting liked'),('+G','praise as a whole: best game, 10 of 10'),('j','joke or tale of deaths'),('0','nothing usable')]
o=[]; w=o.append
w('# Counts for 08 and 09, written by _work/tmp/r2/count.py\n')
w(f'Base: {len(N)} negative reviews (N) and {len(P)} positive ones (P), besides MP1 (positive, one name), counted apart. BOTH groups are SAMPLES: 1,000 of 16,486 negative and 1,000 of 89,691 positive reviews (those fetched without text left out), the most helpful of ten equal periods from August 2018 to December 2026. N and P are never added together. Each review was read in full and coded by one person; the lists were then tested by words in many languages and mended. Another reader would move a point by a few. Rules: `tmp/r2/scheme.md`.\n')
def tab(title,pts):
    w(f'\n## {title}\n\n| Point | N of {len(N)} | share | P of {len(P)} | share | M |\n|---|---|---|---|---|---|')
    for i,t,c in pts: a,b=len(sel(c,N)),len(sel(c,P)); w(f'| {i} {t} | {a} | {100*a/len(N):.0f} % | {b} | {100*b/len(P):.0f} % | {len(sel(c,M))} |')
tab('09, complaints',P9); tab('08, praise',P8)
w(f'\n## Parts and smaller things\n\n| Code | What | N | P |\n|---|---|---|---|')
for c,t in SUB: w(f'| {c} | {t} | {len(sel(c,N))} | {len(sel(c,P))} |')
no9=[n for n in P if not C[n]&set(' '.join(c for _,_,c in P9).split())]
w(f'\nP reviews without any complaint of the table above: {len(no9)}. N reviews with at least one praise code: {sum(any(x[0]=="+" for x in C[n]) for n in N)}.')
def h(n):
    x=R[n]['hours_then'] if R[n].get('hours_then') is not None else R[n]['hours_total']; return float(x or 0)
B=[('under 2',0,2),('2 to 10',2,10),('10 to 30',10,30),('30 and more',30,1e9)]
w('\n## By hours played when written (share of the reviews of that group)\n')
def cut(nm,base,g,heads,pts,a):
    w(f'\n| {nm} | '+' | '.join(f'{heads[i]} ({len(g[i])})' for i in range(len(g)))+' |\n|---|'+'---|'*len(g))
    for i,t,c in pts: w(f'| {a}-{i} {t} | '+' | '.join(f'{len(sel(c,x))} ({100*len(sel(c,x))/len(x):.0f} %)' for x in g)+' |')
for nm,base,pts,a in(('N',N,P9,'09'),('P',P,P9,'09'),('P',P,P8,'08')):
    cut(nm,base,[[n for n in base if x<=h(n)<y] for _,x,y in B],[b[0] for b in B],pts,a)
rf=[n for n in N if R[n]['refunded']]; rp=[n for n in P if R[n]['refunded']]
w(f'\n## Refunded\n\n{len(rf)} N, {len(rp)} P.\n\n| Point | N refunded | share |\n|---|---|---|')
for i,t,c in P9: k=len(sel(c,rf)); w(f'| 09-{i} {t} | {k} | {100*k/len(rf):.0f} % |')
w(f'\nMedian hours of the refunded N: {st.median(map(h,rf)):.1f}.')
w(f'\n## Hours\n\nMedian when written: N {st.median(map(h,N)):.1f}, P {st.median(map(h,P)):.1f}. Under 2 hours: N {sum(h(n)<2 for n in N)}, P {sum(h(n)<2 for n in P)}. 100 hours or more: N {sum(h(n)>=100 for n in N)}, P {sum(h(n)>=100 for n in P)}.')
w('\nMedian hours of the N reviews that name a point: '+', '.join(f'09-{i} {st.median(map(h,sel(c,N))):.1f}' for i,t,c in P9)+'.')
w('\nMedian hours of the P reviews that name a point: '+', '.join(f'08-{i} {st.median(map(h,sel(c,P))):.1f}' for i,t,c in P8)+'.')
D=lambda n:R[n]['date'][:10]
E=[('early access, before 5 Sep 2019',lambda n:D(n)<'2019-09-05'),('1.0 alone, to 6 Apr 2020',lambda n:'2019-09-05'<=D(n)<'2020-04-07'),('from co-op, 7 Apr 2020',lambda n:D(n)>='2020-04-07')]
w('\n## Early access against after (by date, not by Steam mark)\n')
PT=[(c,t,c) for c,t in SUB if c in('b1','b2','b3','b4','b5','b8','b9','mm','ml','m1','m2','m3','m4','sa','sv','bu','cr','fk','tf','ts','bd','up','dv','sn','le','sh','pr','fw','bo','ea')]
for nm,base,pts,a in(('N',N,P9,'09'),('N',N,PT,'part'),('P',P,P9,'09'),('P',P,P8,'08')):
    cut(nm,base,[[n for n in base if f(n)] for _,f in E],[x for x,_ in E],pts,a)
Y=[str(y) for y in range(2018,2027)]
w('\n## By year of the first writing (share of the reviews of that year)\n')
for nm,base,pts,a in(('N',N,P9,'09'),('N',N,PT,'part'),('P',P,P9,'09'),('P',P,P8,'08')):
    cut(nm,base,[[n for n in base if R[n]['date'][:4]==y] for y in Y],Y,pts,a)
w('\nMedian length of the texts in signs, by year: N '+', '.join(f'{y} {st.median(len(R[n]["text"]) for n in N if R[n]["date"][:4]==y):.0f}' for y in Y)+'; P '+', '.join(f'{y} {st.median(len(R[n]["text"]) for n in P if R[n]["date"][:4]==y):.0f}' for y in Y)+'.')
LG=[('English',['english']),('Chinese',['schinese','tchinese']),('Turkish',['turkish']),('Russian',['russian']),('Portuguese',['brazilian','portuguese']),('others',None)]
known=set(x for _,v in LG if v for x in v)
w('\n## By language (share of the reviews of that language)\n')
for nm,base,pts,a in(('N',N,P9,'09'),('P',P,P8,'08')):
    cut(nm,base,[[n for n in base if (R[n]['language'] in v if v else R[n]['language'] not in known)] for _,v in LG],[l for l,_ in LG],pts,a)
w('\n## Review numbers\n')
for a,pts in(('09',P9),('08',P8)):
    for i,t,c in pts: w(f'- **{a}-{i} {t}** ({c}). N: {" ".join(sel(c,N)) or "none"}. P: {" ".join(sel(c,P)) or "none"}.')
for c,t in SUB: w(f'- {c} {t}. N: {" ".join(sel(c,N)) or "none"}. P: {" ".join(sel(c,P)) or "none"}.')
EXC=json.load(open(H+'/exceptions.json')) if os.path.exists(H+'/exceptions.json') else {}
w('\n## Reviews cited in a point without its code\n')
for a,f,pts in(('09','09-what-players-disliked.md',P9),('08','08-what-players-liked.md',P8)):
    if not os.path.exists(G+'/'+f): continue
    t=open(G+'/'+f).read()
    for sec in re.split(r'\n(?=### |## )',t):
        m=re.match(r'### (\d+)\. (.*)',sec)
        if not m: continue
        i=int(m[1]); c=[x for x in pts if x[0]==i]
        if not c: w(f'- {a}-{i}: NO CODE'); continue
        if c[0][1]!=m[2].strip(): w(f'- {a}-{i}: NAME DIFFERS: {m[2]} / {c[0][1]}')
        s=set(c[0][2].split())
        for n in sorted(set(re.findall(r'\b(?:MP1|[NP]\d+)\b',sec)),key=lambda x:(x[0],key(x))):
            if n in C and not C[n]&s: w(f'- {a}-{i} {n}: '+EXC.get(f'{a}-{i} {n}','NOT EXPLAINED')+f' (codes: {" ".join(sorted(C[n]))})')
open(G+'/_work/counts.md','w').write('\n'.join(o)+'\n')
