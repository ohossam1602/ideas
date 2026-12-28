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
P9=[('Thin story, flat people','st ch'),('Too short for the price','sh pr'),('Hardly any game in it','ga'),('Boring','bo'),('Overrated, undeserved awards','hy aw'),
('Jumping only on a prompt, little to touch','ju in'),('Chases and stealth','zu sn'),('Puzzles too easy or dull','pz ea'),('One fixed path, few open areas','li hb'),('Bugs and crashes','bu cr'),
('Errands and repetition','fe rp me'),('Controls and camera','co cam dx'),('The cat is only a skin','sk bt oc'),('Lost without a map','lo'),('Collecting, achievements, no second run','rw ac re'),
('The ending and the lost family','en fa'),('Motion sickness','ms'),('Saving','sa'),('The look of the cat and the picture','lk'),('Missing options, pad and menus','op ax ui cu'),
('Disgust, fright and gloom','ho dk'),('Stutter and low frame rate','pe'),('Strong start, then downhill','dw'),('Holes in the logic','lg'),("The cat's dying",'cd')]
P8=[('The look of the city','+g'),('The story','+s'),('Being a cat that moves like a cat','+c'),('It moves people','+y'),('Atmosphere','+a'),('A world of robots with lives of their own','+w +r'),
('Music and sound','+u'),('Small details, made with love','+V'),('What a cat may do','+k'),('Poking around','+x'),('Calm','+q'),('The idea','+i'),('The meow and the purr','+m'),('Puzzles','+z'),
('B-12','+b'),('Worth the money','+p'),('Easy controls','+t'),('Runs well, also on Steam Deck','+o'),('Just long enough','+l'),('Achievements, collecting, a second run','+d'),('Change of pace','+v'),
('The own cat','+L'),('The ending','+e'),('Chases, stealth and the light gun','+h +f'),('For partners, children, beginners','+n')]
P9.sort(key=lambda x:-len(sel(x[1],N))); P8.sort(key=lambda x:-len(sel(x[1],P)))
P9=[(i+1,t,c) for i,(t,c) in enumerate(P9)]; P8=[(i+1,t,c) for i,(t,c) in enumerate(P8)]
SUB=[('st','story thin, cheap, confused'),('ch','people flat, same line again'),('sh','short'),('pr','too dear, only in a sale, money wasted'),('hy','overrated'),('aw','awards undeserved'),('ju','jump only on a prompt'),('in','little reacts'),
('zu','chases and Zurks'),('sn','stealth'),('pz','puzzles'),('ea','too easy as a whole'),('li','one path, scripted'),('hb','few or small open areas, no way back, no roaming after the end'),
('bu','bugs'),('cr','crash, black screen, does not start'),('b1',"flat with the pictures (Seamus): the cat jumps through the wall"),('b2','Antvillage: falls out of the world in a talk or at the flowers'),('b3','fell out of or through the world, other or unnamed place'),('b4','stuck, blocked, task or person does not go on'),('b5','light gun or another needed item does not work'),('b6','mouse steering off or dead in chases, above all Dead End (some of these coded as controls, not as a bug)'),('b8','cured by a cap on the frame rate or by v-sync (inside the others)'),
('fe','errands'),('rp','the same again and again'),('me','things brought in once and dropped'),('co','keys, mouse, pad'),('cam','camera'),('dx','fingers, age, handicap'),
('sk','any other figure would do'),('bt','robots and B-12 push the cat aside'),('oc','no other cats to meet'),('rw','collecting unrewarding'),('ac','achievements annoying'),('re','no reason to play again'),
('en','ending abrupt, unsatisfying'),('fa',"the cat's family is not shown again"),('op','option missing'),('ax','pad features missing or pad fault'),('ui','menus, talk buttons'),('cu','no other coats'),('ho','disgusting, frightening'),('dk','gloomy, dark'),
('sl','slow walking robots, waiting, scenes'),('so','sound or music disliked'),('vo','no spoken voices, much reading'),('gu','light gun out of place or taken away'),('tr','language missing or badly translated'),('po','politics read into it'),('dv','makers or publisher'),('xq','other'),
('+w','the world and its ideas'),('+r','robots as people'),('+G','praise as a whole: best game, masterpiece, 10 of 10'),('wm','wish for more: longer, a second part, an add-on'),('+h','chases and tension'),('+f','light gun or stealth fun'),('j','joke or sound'),('0','nothing usable')]
o=[]; w=o.append
w('# Counts for 08 and 09, written by _work/tmp/r2/count.py\n')
w(f'Base: {len(N)} negative reviews with a number (N) and {len(P)} positive ones (P), besides M1 (negative, one word) and MP1 (positive, a cat face), counted apart. BOTH groups are SAMPLES: 1,000 of 5,075 negative and 1,000 of 177,026 positive reviews, the most helpful of ten equal periods from July 2022 to December 2026. N and P are never added together. Each review was read in full and coded by one person at a time; the lists were then tested by words in many languages and mended. Another reader would move a point by a few. Rules: `tmp/r2/scheme.md`.\n')
def tab(title,pts):
    w(f'\n## {title}\n\n| Point | N of {len(N)} | share | P of {len(P)} | share | M |\n|---|---|---|---|---|---|')
    for i,t,c in pts: a,b=len(sel(c,N)),len(sel(c,P)); w(f'| {i} {t} | {a} | {100*a/len(N):.0f} % | {b} | {100*b/len(P):.0f} % | {len(sel(c,M))} |')
tab('09, complaints',P9); tab('08, praise',P8)
w(f'\n## Parts and smaller things\n\n| Code | What | N | P | M |\n|---|---|---|---|---|')
for c,t in SUB: w(f'| {c} | {t} | {len(sel(c,N))} | {len(sel(c,P))} | {len(sel(c,M))} |')
no9=[n for n in P if not C[n]&set(' '.join(c for _,_,c in P9).split())]
w(f'\nP reviews without any complaint of the table above: {len(no9)}. N reviews with at least one praise code: {sum(any(x[0]=="+" for x in C[n]) for n in N)}.')
def h(n):
    x=R[n]['hours_then'] if R[n].get('hours_then') is not None else R[n]['hours_total']; return float(x or 0)
B=[('under 2',0,2),('2 to 5',2,5),('5 to 10',5,10),('10 and more',10,1e9)]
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
Y=['2022','2023','2024','2025','2026']
w('\n## By year of the first writing (share of the reviews of that year)\n')
for nm,base,pts,a in(('N',N,P9,'09'),('N',N,[(c,t,c) for c,t in SUB if c in('b1','b2','b3','b4','b5','b6','bu','cr','sh','pr','ax','op')],'part'),('P',P,P9,'09'),('P',P,P8,'08')):
    cut(nm,base,[[n for n in base if R[n]['date'][:4]==y] for y in Y],Y,pts,a)
LG=[('English',['english']),('Chinese',['schinese','tchinese']),('Russian',['russian']),('others',None)]
known=set(x for _,v in LG if v for x in v)
w('\n## By language (share of the reviews of that language)\n')
for nm,base,pts,a in(('N',N,P9,'09'),('P',P,P8,'08')):
    cut(nm,base,[[n for n in base if (R[n]['language'] in v if v else R[n]['language'] not in known)] for _,v in LG],[l for l,_ in LG],pts,a)
w('\n## Review numbers\n')
for a,pts in(('09',P9),('08',P8)):
    for i,t,c in pts: w(f'- **{a}-{i} {t}** ({c}). N: {" ".join(sel(c,N)) or "none"}. P: {" ".join(sel(c,P)) or "none"}. M: {" ".join(sel(c,M)) or "none"}.')
for c,t in SUB: w(f'- {c} {t}. N: {" ".join(sel(c,N)) or "none"}. P: {" ".join(sel(c,P)) or "none"}. M: {" ".join(sel(c,M)) or "none"}.')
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
        s=set(c[0][2].split())|({'b6'} if 'co' in c[0][2].split() else set())
        for n in sorted(set(re.findall(r'\b[NPM]\d+\b',sec)),key=lambda x:(x[0],key(x))):
            if n in C and not C[n]&s: w(f'- {a}-{i} {n}: '+EXC.get(f'{a}-{i} {n}','NOT EXPLAINED')+f' (codes: {" ".join(sorted(C[n]))})')
open(G+'/_work/counts.md','w').write('\n'.join(o)+'\n')
