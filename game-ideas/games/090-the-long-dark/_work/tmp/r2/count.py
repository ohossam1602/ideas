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
P9=[('Waiting for the story','wa un'),('The story, its people and its talk','st ch'),('Bugs and lost progress','bu sl cr sv lr'),('How the studio treats its players','dv fb'),('Paid add-ons before the end was there','dl dd sp'),
('Episode Five and the ending','e5 en'),('Boring and always the same','bo rp sm'),('Not enough to do, nothing left later','co lt ai ex'),('Wolves and the fight with them','wo wf'),('Errands in the story','ft'),('Walking and carrying','wk wg'),
('Rules that forbid the obvious','rl ur'),('Changes for the worse','up re'),('A sequel before the end','s2'),('The price','pr cd'),('Hunger, thirst and tiredness','rn'),('Too hard, too much luck, one death','hd lk pd'),
('Every small job takes long','tm'),('Film scenes and forced fights','sc be'),('No jumping, caught on small edges','jp'),('Too little to craft and build','cf'),('Politics and the notice on AI','po'),('Runs wiped by updates','sw'),
('Sprains, cabin fever and other ills','af'),('Things wear out too fast','rd'),('Menus, keys and missing options','ui ct op'),('Lost, and nothing explained','lo nt'),('Alone without wanting it','cp em')]
P8=[('Atmosphere','+a'),('The look','+g'),('Hard and fair','+h'),('Sound and music','+u'),('Being alone','+l'),('Makers who keep building','+d'),('Every run a tale','+E'),('A world to explore','+x'),('The story mode','+s'),('It feels true','+r'),
('Nature as the foe, no zombies','+z'),('Long play, coming back','+e'),('Fear and tension','+t'),('Calm','+q'),('Planning and scarce goods','+n'),('Weather, cold and northern lights','+w'),('Worth the price','+p'),('Hunting, crafting and cooking','+c'),('Levels and custom rules','+m'),
('Runs well on weak machines','+o'),('Survival mode above the story','+S'),('It comforts and moves','+y'),('Freedom, no hand-holding','+f +k'),('Small details','+V'),('Challenges and feats','+j'),('The paid add-on and new regions','+b')]
# FIXED ORDER: the numbers of the points are addresses that 00 to 11 point to; the order is that of the first count (second repair, 29 December 2026)
O9='wa un|st ch|bu sl cr sv lr|dv fb|dl dd sp|bo rp sm|e5 en|co lt ai ex|wk wg|wo wf|ft|rl ur|pr cd|up re|hd lk pd|s2|sc be|rn|jp|tm|cf|ui ct op|po|lo nt|sw|af|rd|cp em'.split('|')
O8='+a|+g|+h|+u|+l|+d|+E|+x|+s|+r|+z|+e|+t|+q|+n|+w|+p|+c|+m|+f +k|+o|+S|+y|+V|+j|+b'.split('|')
assert sorted(O9)==sorted(x[1] for x in P9) and sorted(O8)==sorted(x[1] for x in P8)
P9.sort(key=lambda x:O9.index(x[1])); P8.sort(key=lambda x:O8.index(x[1]))
P9=[(i+1,t,c) for i,(t,c) in enumerate(P9)]; P8=[(i+1,t,c) for i,(t,c) in enumerate(P8)]
SUB=[('wa','story late, broken dates, years between episodes'),('un','unfinished, long in early access as a reproach'),('st','story, plot, writing or the mode bad'),('ch','people, dialogue, scenes bad'),('bu','bugs'),('sl','progress blocked'),('cr','crash, no start, black screen'),('sv','saved game lost, or no saving at will'),('lr','loot or region reset, things vanish'),
('dv',"makers' behaviour"),('fb','bans and deleting in the forums'),('dl','paid add-on as such'),('dd','add-on thin, late or faulty, or its new things bad'),('sp','game split into separate products'),('e5','Episode Five bad'),('en','ending bad'),('bo','boring'),('rp','the same again and again'),('sm','map and finds always the same'),
('co','too little to do'),('lt','late game without aim'),('ai','no aim, sense or progress'),('ex','houses empty, loot thin'),('wo','wolves unreal, too many, too aggressive'),('wf','clicking, aiming, shooting clumsy'),('wk','walking slow or long, stamina'),('wg','weight limit'),('rl','obvious things not allowed, odd rules'),('ur','unreal as a whole'),
('up','update made it worse'),('re','episodes made anew instead of finished'),('pr','too dear, only in a sale, not worth it'),('cd','price raised, countdown'),('hd','too hard, punishing'),('lk','luck decides'),('pd','one death ends the run'),('sc','film scenes too long, many, not to be skipped'),('be','forced animal fight in the story'),
('ui','menus, inventory, wheel'),('ct','keys, pad, handling'),('op','option missing'),('lo','lost, no map or marks'),('nt','nothing explained'),('cp','no co-op or multiplayer'),('em','too lonely, sad, oppressive'),
('ob','bears, moose unfair'),('cg','cougar'),('ez','too easy'),('wx','weather unfair'),('fr','fire-making'),('dk','too dark'),('ac','achievements, feats, challenges'),('pf','slow, stutter, heat'),('mo','updates broke mods, no mod support'),('gr','look disliked'),('so','sound, voices disliked'),('lg','language missing or badly translated'),('ms','motion sickness, headache, epilepsy'),('hy','overrated'),('xq','other'),
('+f','freedom, own aims'),('+k','no hand-holding, simple display'),('+G','praise as a whole'),('wm','wish without reproach'),('j','joke'),('0','nothing usable')]
o=[]; w=o.append
w('# Counts for 08 and 09, written by _work/tmp/r2/count.py\n')
w(f'Base: {len(N)} negative reviews with a number (N) and {len(P)} positive ones (P), besides M1 (negative, one word), counted apart. BOTH groups are SAMPLES: 1,000 of 14,180 negative and 1,000 of 112,411 positive reviews, the most helpful of ten equal periods from September 2014 to December 2026. N and P are never added together. Each review was read in full and coded by one reader; the lists were then tested by words in many languages and mended. Another reader would move a point by a few. Rules: `tmp/r2/scheme.md`.\n')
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
B=[('under 5',0,5),('5 to 20',5,20),('20 to 100',20,100),('100 to 300',100,300),('300 and more',300,1e9)]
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
Y=[('2014-15',('2014','2015')),('2016',('2016',)),('2017',('2017',)),('2018-19',('2018','2019')),('2020-21',('2020','2021')),('2022-23',('2022','2023')),('2024-25',('2024','2025')),('2026',('2026',))]
w('\n## By year of the first writing (share of the reviews of that year)\n')
for nm,base,pts,a in(('N',N,P9,'09'),('N',N,[(c,t,c) for c,t in SUB if c in('wa','un','bu','sw','e5','en','dl','dd','sp','cd','pr','up','cg','wo','fb','dv','mo','jp','tm')],'part'),('P',P,P9,'09'),('P',P,P8,'08')):
    cut(nm,base,[[n for n in base if R[n]['date'][:4] in y[1]] for y in Y],[y[0] for y in Y],pts,a)
w('\n## First written before 1 August 2017 (early access) against after\n')
for nm,base,pts,a in(('N',N,P9,'09'),('P',P,P9,'09'),('P',P,P8,'08')):
    cut(nm,base,[[n for n in base if R[n]['date']<'2017-08-01'],[n for n in base if R[n]['date']>='2017-08-01']],['early access','after'],pts,a)
LG=[('English',['english']),('Chinese',['schinese','tchinese']),('Russian',['russian']),('Turkish',['turkish']),('others',None)]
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
        s=set(c[0][2].split())
        for n in sorted(set(re.findall(r'\b[NPM]\d+\b',sec)),key=lambda x:(x[0],key(x))):
            if n in C and not C[n]&s: w(f'- {a}-{i} {n}: '+EXC.get(f'{a}-{i} {n}','NOT EXPLAINED')+f' (codes: {" ".join(sorted(C[n]))})')
open(G+'/_work/counts.md','w').write('\n'.join(o)+'\n')
