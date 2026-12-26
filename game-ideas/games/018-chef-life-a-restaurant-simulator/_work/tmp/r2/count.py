#!/usr/bin/env python3
# Counts the points of 08 and 09 from codes-neg.tsv and codes-pos.tsv and writes _work/counts.md
import json,os,re,statistics as st
H=os.path.dirname(os.path.abspath(__file__)); G=os.path.abspath(H+'/../../..')
R={r['n']:r for r in json.load(open(H+'/all.json'))}; C={}
for f in('codes-neg.tsv','codes-pos.tsv'):
    for l in open(H+'/'+f):
        n,c=l.rstrip('\n').split('\t'); assert n not in C; C[n]=set(c.split())
assert set(C)==set(R)
N=[n for n in R if n[0]=='N']; P=[n for n in R if n[0]=='P']; M=[n for n in R if n[0]=='M']
key=lambda n:int(n[1:])
P9=[(1,'Bugs, freezes, blocked tasks','d1 d1c d1w d1h d1p d1o d1q d1s d1f d1v d1b'),(2,'Controls and screens','d2 d2u'),(3,'Weak teaching, unclear tasks','d3 d3l'),
(4,'Dull late game, helpers too able','d4'),(5,'No desserts, drinks or other cuisines','d5d d5c'),(6,'Staff who nag, push, know little or cannot be chosen','d6n d6p d6h d6u'),(7,'No co-op','d7'),
(8,'Abandoned, faults left in','d8'),(9,'Prepared food vanishes at opening','d9'),(10,'Washing up and cleaning','d10'),(11,'Time pressure, feels like work','d11'),(12,'Empty restaurant, dead street','d12'),
(13,'No wide-screen support','d13'),(14,'Improved dish replaces the old one','d14'),(15,'Saving and dead ends','d15m d15b d1v'),(16,'Thin business side','d16'),(17,'Plain look, stiff people, thin story','d17g d17p d17s'),
(18,'Slow walking, scenes and waiting','d18w d18a'),(19,'No practice or free mode','d19'),(20,'Price and add-ons','d20'),(21,'Motion sickness','d21'),
(22,'Repetitive','r'),(23,'Little freedom','xf'),(24,'Fussy and hard to remember','xh')]
P8=[(1,'Cooking step by step','l1'),(2,'Plating, decorating, own look','l2'),(3,'You set the pressure yourself','l3'),(4,'Many dishes that can be improved','l4'),(5,'One more day','l5'),(6,'Preparing and planning','l6'),
(7,'Better than rivals','l7'),(8,'Food looks and sounds good','l8'),(9,'A team that grows','l9'),(10,'Teaches real cooking','l10'),(11,'Soothing after work','l11'),(12,'No motion sickness','l12'),
(13,'Relaxing in general','lr'),(14,'Cooking and running a restaurant in one','lm'),(15,'The look of the game','lg'),(16,'Lab and night training','ll'),(17,'Runs well, also on Steam Deck','lf'),(18,'People and story','lc')]
SUB=[('d1','other or unnamed faults'),('d1c','stuck in a close-up or in place'),('d1w','waiter, service or day freezes'),('d1h','helper frozen or ignores orders'),('d1p','plating lesson or screen cannot be left'),('d1o','pots or stations in the floor, gone'),('d1q','task or achievement does not count'),('d1s','sound'),('d1f','crash, stutter'),('d1v','save lost, broken or stuck'),('d1b','blender, mixing table, grinder, slicer'),
('d2','keys, mouse, camera, pad'),('d2u','menus, icons, screens'),('d3','too little explained'),('d3l','first lesson too long or forced'),('d5d','desserts, baking, drinks'),('d5c','other cuisines'),('d5m','only more dishes or content (not in point 5)'),
('d6n','nag, sulk, moods'),('d6p','stand in the way, push'),('d6h','cannot be chosen or dismissed'),('d6u','slow, silly, useless'),('d8s','makers slow or silent in the first months (not in point 8)'),('d9n','prepared food cannot be kept for the next day (not in point 9)'),
('d15m','no saving by hand, day must be replayed'),('d15b','no money, no way on'),('d17g','look plain, dated'),('d17p','people stiff, ugly'),('d17s','story thin'),('d18w','slow walk'),('d18a','poses, scenes, waiting'),
('xp','expected free handling or physics'),('xs','seasoning amounts change'),('xt','translation, language'),('xw','form-of-address question, "woke"'),('xn','did not start or install'),('xr','unrealistic'),('xe','too easy'),('xm','money tight, dishes earn little'),('un','feels unfinished'),('dmu','music or sound disliked'),('dvo','no spoken story'),('dr','Responsibility rule disliked'),
('li','good idea or potential'),('lp','worth the price, also only in a sale'),('ls','support or patches praised'),('lu','music or sound praised'),('lt','good first lesson'),('lb','"best of its kind", no reason'),('l7c','calmer or easier than a named rival (inside 08-7)'),('j','only a joke or groan'),('0','nothing usable')]
def sel(codes,base): s=set(codes.split()); return sorted([n for n in base if C[n]&s],key=key)
o=[]; w=o.append
w('# Counts for 08 and 09, written by _work/tmp/r2/count.py\n')
w(f'Base: {len(N)} negative reviews with text and number (N), {len(M)} negative ones with only a word or a sign (M1 to M{len(M)}, counted apart), {len(P)} positive ones (P). The negative ones are practically all there are (495 of 496). The positive ones are a SAMPLE: the most helpful of ten periods, 1,000 of 2,540. N and P are never added together. Each review was read in full and coded once by one person; another reader would move some by a few. Rules: `tmp/r2/scheme.md`.\n')
def tab(title,pts):
    w(f'\n## {title}\n\n| Point | N of {len(N)} | P of {len(P)} | M |\n|---|---|---|---|')
    for i,t,c in pts: w(f'| {i} {t} | {len(sel(c,N))} | {len(sel(c,P))} | {len(sel(c,M))} |')
tab('09, complaints',P9); tab('08, praise',P8)
w(f'\n## Parts and smaller things\n\n| Code | What | N | P | M |\n|---|---|---|---|---|')
for c,t in SUB: w(f'| {c} | {t} | {len(sel(c,N))} | {len(sel(c,P))} | {len(sel(c,M))} |')
# hours
def h(n):
    x=R[n]['hours_then'] if R[n].get('hours_then') is not None else R[n]['hours_total']; return float(x or 0)
B=[('under 2',0,2),('2 to 10',2,10),('10 to 40',10,40),('over 40',40,1e9)]
w('\n## By hours played when written (share of the reviews of that group)\n')
for nm,base in(('N',N),('P, sample',P)):
    g=[[n for n in base if a<=h(n)<b] for _,a,b in B]
    w(f'\n| {nm} | '+' | '.join(f'{B[i][0]} ({len(g[i])})' for i in range(4))+' |\n|---|---|---|---|---|')
    for i,t,c in P9: w(f'| 09-{i} {t} | '+' | '.join(f'{len(sel(c,x))} ({100*len(sel(c,x))/len(x):.0f} %)' for x in g)+' |')
rf=[n for n in N if R[n]['refunded']]; rm=[n for n in M if R[n]['refunded']]; rp=[n for n in P if R[n]['refunded']]
w(f'\n## Refunded\n\n{len(rf)} N, {len(rm)} M, {len(rp)} P.\n\n| Point | N refunded | share |\n|---|---|---|')
for i,t,c in P9:
    k=len(sel(c,rf)); 
    if k: w(f'| 09-{i} {t} | {k} | {100*k/len(rf):.0f} % |')
w(f'\n## Hours\n\nMedian when written: N {st.median(map(h,N)):.1f}, P {st.median(map(h,P)):.1f} (sample). 100 hours or more when written: N {sum(h(n)>=100 for n in N)}, P {sum(h(n)>=100 for n in P)}.')
Y=['2023','2024','2025','2026']
w('\n## By year (date of the first writing)\n')
for nm,base in(('N',N),('P, sample',P)):
    g=[[n for n in base if R[n]['date'][:4]==y] for y in Y]
    w(f'\n| {nm} | '+' | '.join(f'{Y[i]} ({len(g[i])})' for i in range(4))+' |\n|---|---|---|---|---|')
    for i,t,c in P9+[('1c','stuck in a close-up or in place','d1c'),('1w','waiter or service freezes','d1w')]: w(f'| 09-{i} {t} | '+' | '.join(f'{len(sel(c,x))} ({100*len(sel(c,x))/len(x):.0f} %)' for x in g)+' |')
w('\n## Review numbers\n')
for a,pts in(('09',P9),('08',P8)):
    for i,t,c in pts:
        w(f'- **{a}-{i} {t}** ({c}). N: {" ".join(sel(c,N)) or "none"}. P: {" ".join(sel(c,P)) or "none"}. M: {" ".join(sel(c,M)) or "none"}.')
for c,t in SUB: w(f'- {c} {t}. N: {" ".join(sel(c,N)) or "none"}. P: {" ".join(sel(c,P)) or "none"}. M: {" ".join(sel(c,M)) or "none"}.')
# cited reviews
EXC=json.load(open(H+'/exceptions.json')) if os.path.exists(H+'/exceptions.json') else {}
w('\n## Reviews cited in a point without its code\n')
for a,f,pts in(('09','09-what-players-disliked.md',P9),('08','08-what-players-liked.md',P8)):
    t=open(G+'/'+f).read()
    for sec in re.split(r'\n(?=### |## )',t):
        m=re.match(r'### (\d+)\.',sec)
        if not m: continue
        i=int(m[1]); c=[x for x in pts if x[0]==i]
        if not c: w(f'- {a}-{i}: NO CODE'); continue
        s=set(c[0][2].split())
        for n in sorted(set(re.findall(r'\b[NPM]\d+\b',sec)),key=lambda x:(x[0],key(x))):
            if n in C and not C[n]&s: w(f'- {a}-{i} {n}: '+EXC.get(f'{a}-{i} {n}','NOT EXPLAINED')+f' (codes: {" ".join(sorted(C[n]))})')
open(G+'/_work/counts.md','w').write('\n'.join(o)+'\n')
