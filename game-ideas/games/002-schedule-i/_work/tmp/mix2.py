import re, sys, itertools
src=open('mix.py',encoding='utf-8').read()
src=src[:src.index('ok,bad=run(RULES)')]           # data, parser and run() only
exec(src)
V1={k:list(v) for k,v in RULES.items()}
V1['Battery'].append(('Cyclopean','Glowing')); V1['Banana'].append(('Smelly','Anti-Gravity'))
ALT={('Cuke','Slippery'):'Athletic',('Gasoline','Energizing'):'Spicy',('Motor Oil','Energizing'):'Schizophrenic',('Mega Bean','Sneaky'):'Glowing',('Mega Bean','Thought-Provoking'):'Cyclopean'}
def mix(cur, ing, rules, alts={}, log=None):
    start=list(cur); cur=list(cur); done=set(); made=set()
    def apply(x,z):
        if z in made: cur.remove(x)
        else: cur[cur.index(x)]=z; made.add(z)
        done.add(x)
        if log is not None: log.add((ing,x,z))
    for (x,z) in rules[ing]:
        if x not in start or x in done or x not in cur: continue
        if (ing,x) in alts and z in start: z=alts[(ing,x)]
        if z in start: continue
        if z in cur and z not in made: continue
        apply(x,z)
    for (x,z) in rules[ing]:
        if x not in start or x in done or x not in cur or z in cur: continue
        if (ing,x) in alts and z in start: continue
        apply(x,z)
    own=OWN[ing]
    if own not in cur and len(cur)<8: cur.append(own)
    return cur
BROWS=[('OG Kush','Banana,Gasoline,Paracetamol,Cuke,Mega Bean,Battery,Banana,Cuke',171,'Tropic Thunder,Anti-Gravity,Zombifying,Jennerising,Glowing,Cyclopean,Bright-Eyed,Thought-Provoking'),
('OG Kush','Cuke,Mega Bean',84,'Glowing,Cyclopean,Foggy'),
('OG Kush','Banana,Iodine,Mega Bean,Motor Oil,Cuke,Battery,Horse Semen,Mega Bean',176,'Glowing,Electrifying,Anti-Gravity,Zombifying,Tropic Thunder,Cyclopean,Bright-Eyed,Long Faced'),
('OG Kush','Mouth Wash,Viagor',81,'Anti-Gravity,Balding,Tropic Thunder'),
('OG Kush','Cuke,Horse Semen,Mega Bean',102,'Glowing,Cyclopean,Long Faced,Foggy'),
('OG Kush','Gasoline,Cuke,Battery,Mega Bean',118,'Glowing,Zombifying,Cyclopean,Bright-Eyed,Foggy'),
('OG Kush','Viagor,Gasoline,Cuke,Mega Bean,Battery',134,'Glowing,Tropic Thunder,Zombifying,Cyclopean,Foggy,Bright-Eyed')]
ALL=[(str(n),b,ing,price,ef) for n,(b,ing,price,ef) in enumerate(rows,1) if n!=34]
ALL+=[('B%d'%k,b,[fix(i) for i in ing.split(',')],price,eff(ef)) for k,(b,ing,price,ef) in enumerate(BROWS,1)]
def test(alts, log=None):
    bad=[]
    for n,b,ing,price,ef in ALL:
        cur=list(START[b]); l=set()
        for i in ing: cur=mix(cur,i,V1,alts,l)
        if set(cur)==set(ef):
            if log is not None: log|=l
        else: bad.append((n,b,sorted(set(ef)-set(cur)),sorted(set(cur)-set(ef)),round(BASE[b]*(1+sum(EFF[e] for e in cur))),price))
    return bad
def show(name,alts):
    b=test(alts); print(name,'->',len(ALL)-len(b),'of',len(ALL),'right; wrong:',b)
show('no second results',{})
for k,v in ALT.items(): show('only %s %s>%s'%(k[0],k[1],v),{k:v})
show('all five',ALT)

log=set(); bad=test(ALT,log)
print('right',len(ALL)-len(bad),'of',len(ALL))
tot=sum(len(v) for v in V1.values()); first=[(i,x,z) for i,L in V1.items() for x,z in L]
print('first results proven',sum(1 for k in first if k in log),'of',len(first))
print('second results fired:',[(i,x,z) for (i,x),z in ALT.items() if (i,x,z) in log])
print('log not in lists:',[k for k in log if k not in first and not (ALT.get((k[0],k[1]))==k[2])])
for k in sorted(log): print('  ',k)

print('=== needed')
right={x[0] for x in ALL}-{x[0] for x in test(ALT)}
need=[]
for i,L in list(V1.items()):
    for x,z in list(L):
        keep=list(V1[i]); V1[i]=[r for r in keep if r!=(x,z)]
        b={q[0] for q in test(ALT)}; V1[i]=keep
        if right & b: need.append((i,x,z))
print('first results needed',len(need),'of',sum(len(v) for v in V1.values()))
for k,v in ALT.items():
    a={a:b for a,b in ALT.items() if a!=k}
    print('second',k,v,'needed' if right & {q[0] for q in test(a)} else 'not needed')
print('fired but not needed:',sorted(k for k in log if k not in need and ALT.get((k[0],k[1]))!=k[2]))

print('=== alt as first result')
for (i,x),z2 in ALT.items():
    keep=list(V1[i]); V1[i]=[(a,(z2 if a==x else b)) for a,b in keep]
    print(i,x,z2,'breaks',[q[0] for q in test({}) if q[0] in right]); V1[i]=keep
print('=== list conditions')
COND={('Banana','Energizing'):('not','Cyclopean'),('Mega Bean','Energizing'):('not','Thought-Provoking'),('Battery','Euphoric'):('not','Electrifying'),('Battery','Electrifying'):('not','Zombifying'),('Paracetamol','Paranoia'):('need','Energizing')}
_m=mix
def condmix(cur,ing,rules,alts={},log=None,extra={}):
    st=list(cur); r=[(x,z) for x,z in rules[ing] if not ((ing,x) in extra and ((extra[(ing,x)][0]=='not')==(extra[(ing,x)][1] in st)))]
    return _m(cur,ing,{ing:r},alts,log)
for label,c in (('five conditions',COND),('with Paracetamol not if Munchies',dict(COND,**{}) )):
    if label.startswith('with'): c=dict(COND); c[('Paracetamol','Energizing')]=('not','Munchies')
    mix=lambda cur,ing,rules,alts={},log=None: condmix(cur,ing,rules,alts,log,c)
    print(label,'breaks',[q[0] for q in test(ALT) if q[0] in right])
mix=_m
print('=== rows'); [print(n,b,ing,price) for n,b,ing,price,ef in ALL if n in ('9','12','40','42','11')]
