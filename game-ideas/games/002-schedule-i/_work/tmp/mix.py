import re, sys, itertools
page = open(sys.argv[1], encoding='utf-8').read()
EFF = {'Shrinking':.60,'Zombifying':.58,'Cyclopean':.56,'Anti-Gravity':.54,'Long Faced':.52,'Electrifying':.50,'Glowing':.48,'Tropic Thunder':.46,'Thought-Provoking':.44,'Jennerising':.42,'Bright-Eyed':.40,'Spicy':.38,'Foggy':.36,'Slippery':.34,'Athletic':.32,'Balding':.30,'Calorie-Dense':.28,'Sedating':.26,'Sneaky':.24,'Energizing':.22,'Gingeritis':.20,'Euphoric':.18,'Focused':.16,'Refreshing':.14,'Munchies':.12,'Calming':.10,'Explosive':0,'Laxative':.0,'Lethal':0,'Smelly':0,'Toxic':0,'Disorienting':0,'Paranoia':0,'Schizophrenic':0,'Seizure-Inducing':0}
OWN = {'Cuke':'Energizing','Banana':'Gingeritis','Paracetamol':'Sneaky','Donut':'Calorie-Dense','Viagor':'Tropic Thunder','Mouth Wash':'Balding','Flu Medicine':'Sedating','Gasoline':'Toxic','Energy Drink':'Athletic','Motor Oil':'Slippery','Mega Bean':'Foggy','Chili':'Spicy','Battery':'Bright-Eyed','Iodine':'Jennerising','Addy':'Thought-Provoking','Horse Semen':'Long Faced'}
def R(s): return [tuple(x.split('>')) for x in s.split(';')]
RULES = {
'Cuke':R('Toxic>Euphoric;Slippery>Munchies;Sneaky>Paranoia;Foggy>Cyclopean;Gingeritis>Thought-Provoking;Munchies>Athletic;Euphoric>Laxative'),
'Flu Medicine':R('Calming>Bright-Eyed;Athletic>Munchies;Thought-Provoking>Gingeritis;Cyclopean>Foggy;Munchies>Slippery;Laxative>Euphoric;Euphoric>Toxic;Focused>Calming;Electrifying>Refreshing;Shrinking>Paranoia'),
'Gasoline':R('Energizing>Euphoric;Gingeritis>Smelly;Jennerising>Sneaky;Sneaky>Tropic Thunder;Munchies>Sedating;Laxative>Foggy;Disorienting>Glowing;Paranoia>Calming;Electrifying>Disorienting;Shrinking>Focused'),
'Donut':R('Balding>Sneaky;Anti-Gravity>Slippery;Jennerising>Gingeritis;Focused>Euphoric;Shrinking>Energizing;Calorie-Dense>Explosive'),
'Energy Drink':R('Sedating>Munchies;Spicy>Euphoric;Tropic Thunder>Sneaky;Glowing>Disorienting;Foggy>Laxative;Disorienting>Electrifying;Schizophrenic>Balding;Focused>Shrinking'),
'Mouth Wash':R('Calming>Anti-Gravity;Calorie-Dense>Sneaky;Explosive>Sedating;Focused>Jennerising'),
'Motor Oil':R('Energizing>Munchies;Foggy>Toxic;Euphoric>Sedating;Paranoia>Anti-Gravity;Munchies>Schizophrenic'),
'Banana':R('Energizing>Thought-Provoking;Calming>Sneaky;Toxic>Smelly;Long Faced>Refreshing;Cyclopean>Thought-Provoking;Disorienting>Focused;Focused>Seizure-Inducing;Paranoia>Jennerising'),
'Chili':R('Athletic>Euphoric;Anti-Gravity>Tropic Thunder;Sneaky>Bright-Eyed;Munchies>Toxic;Laxative>Long Faced;Shrinking>Refreshing'),
'Iodine':R('Calming>Balding;Toxic>Sneaky;Foggy>Paranoia;Calorie-Dense>Gingeritis;Euphoric>Seizure-Inducing;Refreshing>Thought-Provoking'),
'Paracetamol':R('Energizing>Paranoia;Calming>Slippery;Toxic>Tropic Thunder;Spicy>Bright-Eyed;Glowing>Toxic;Foggy>Calming;Munchies>Anti-Gravity;Paranoia>Balding;Electrifying>Athletic'),
'Viagor':R('Athletic>Sneaky;Euphoric>Bright-Eyed;Laxative>Calming;Disorienting>Toxic'),
'Horse Semen':R('Anti-Gravity>Calming;Gingeritis>Refreshing;Thought-Provoking>Electrifying'),
'Mega Bean':R('Energizing>Cyclopean;Calming>Glowing;Sneaky>Calming;Jennerising>Paranoia;Athletic>Laxative;Slippery>Toxic;Thought-Provoking>Energizing;Seizure-Inducing>Focused;Focused>Disorienting;Shrinking>Electrifying'),
'Addy':R('Sedating>Gingeritis;Long Faced>Electrifying;Glowing>Refreshing;Foggy>Energizing;Explosive>Euphoric'),
'Battery':R('Munchies>Tropic Thunder;Euphoric>Zombifying;Electrifying>Euphoric;Laxative>Calorie-Dense;Shrinking>Munchies'),
}
START={'OG Kush':['Calming'],'Sour Diesel':['Refreshing'],'Green Crack':['Energizing'],'Granddaddy Purple':['Sedating'],'Meth':[],'Cocaine':[],'Shroom':[]}
BASE={'OG Kush':35,'Sour Diesel':35,'Green Crack':35,'Granddaddy Purple':35,'Meth':70,'Cocaine':150,'Shroom':65}
def mix(cur, ing, rules):
    start=list(cur); cur=list(cur); done=set()
    for ph in (1,2):
        for (x,z) in rules[ing]:
            if (x,z) in done: continue
            if x in start and x in cur and z not in cur:
                cur[cur.index(x)]=z; done.add((x,z))
    own=OWN[ing]
    if own not in cur and len(cur)<8: cur.append(own)
    return cur
def fix(n):
    n=n.strip()
    return {'Mouthwash':'Mouth Wash','Mean Bean':'Mega Bean'}.get(n,n)
EF = {k.lower():k for k in EFF}
def eff(s):
    out=[]
    for e in s.split(','):
        e=e.strip()
        if e: out.append(EF.get(e.lower().replace('long-faced','long faced'),e))
    return out
# parse the recipe rows
rows=[]; section=None
for line in page.splitlines():
    if line.startswith('## '):
        t=line[3:]
        for k,v in (('Sour Diesel','Sour Diesel'),('OG Kush','OG Kush'),('Green Crack','Green Crack'),('Grandaddy','Granddaddy Purple'),('Shroom','Shroom'),('meth recipes','Meth'),('cocaine','Cocaine'),('Most profitable','table'),('early',None),('weed recipes',None)):
            if k.lower() in t.lower(): section=v; break
    if not line.startswith('| ') or '$' not in line: continue
    cells=[c.strip() for c in line.strip('| ').split('|')]
    if cells[0] in ('Base Strain','Ingredients'): continue
    if 'Sell Price:' in cells[-1]:
        base=cells[0]; ing=cells[1]; res=cells[2]
        ing=re.sub(r'^Ingredient Cost: \$\d+\s*','',ing)
        m=re.match(r'Sell Price: \$(\d+) Effects: (.*)',res); price=int(m.group(1)); ef=m.group(2)
    else:
        base=section; ing=cells[0]; price=int(cells[1].lstrip('$')); ef=cells[2]
    base={'Grandaddy Purple':'Granddaddy Purple'}.get(base,base)
    rows.append((base,[fix(i) for i in ing.split(',')],price,eff(ef)))
def run(rules, verbose=False):
    ok=0; bad=[]
    for n,(b,ing,price,ef) in enumerate(rows,1):
        cur=list(START[b])
        for i in ing: cur=mix(cur,i,rules)
        if set(cur)==set(ef): ok+=1
        else: bad.append((n,b,ing,price,ef,cur))
    return ok,bad
ok,bad=run(RULES)
print(len(rows),'rows;',ok,'reproduced')
for n,b,ing,price,ef,cur in bad:
    calc=BASE[b]*(1+sum(EFF[e] for e in cur))
    print(n,b,'|',', '.join(ing),'| source:',price,sorted(ef),'\n      sim:',round(calc),'missing',sorted(set(ef)-set(cur)),'extra',sorted(set(cur)-set(ef)))

import copy
print('--- variants')
def variant(add=(), drop=()):
    r=copy.deepcopy(RULES)
    for ing,rule in drop: r[ing].remove(tuple(rule.split('>')))
    for ing,rule in add: r[ing].append(tuple(rule.split('>')))
    return r
V1=variant(add=[('Battery','Cyclopean>Glowing'),('Banana','Smelly>Anti-Gravity')])
for name,v in (('V1 two added',V1),):
    ok,bad=run(v); print(name,ok,[b[0] for b in bad])
RULES1=V1
alts=[('Cuke','Slippery>Munchies','Slippery>Athletic'),('Gasoline','Energizing>Euphoric','Energizing>Spicy'),('Motor Oil','Energizing>Munchies','Energizing>Schizophrenic'),('Mega Bean','Sneaky>Calming','Sneaky>Glowing'),('Mega Bean','Thought-Provoking>Energizing','Thought-Provoking>Cyclopean')]
for ing,a,b in alts:
    r=copy.deepcopy(RULES1); i=r[ing].index(tuple(a.split('>'))); r[ing][i]=tuple(b.split('>'))
    ok,bad=run(r); print('use',b,'instead of',a,'for',ing,'->',ok,[x[0] for x in bad])
    r=copy.deepcopy(RULES1); r[ing].insert(r[ing].index(tuple(a.split('>'))),tuple(b.split('>')))
    ok,bad=run(r); print('  both, alt first ->',ok,[x[0] for x in bad])
# which rules are used by reproduced rows
def used_rules(rules):
    used={}
    for n,(b,ing,price,ef) in enumerate(rows,1):
        cur=list(START[b]); u=[]
        for i in ing:
            st=list(cur); new=mix(cur,i,rules)
            for (x,z) in rules[i]:
                if x in st and x not in new and z in new and z not in st: u.append((i,x,z))
            cur=new
        if set(cur)==set(ef):
            for k in u: used.setdefault(k,set()).add(n)
    return used
u=used_rules(RULES1)
print('--- used/total per ingredient')
for ing,rs in RULES1.items():
    print(ing, '| used:', [f'{x}>{z}' for x,z in rs if (ing,x,z) in u], '| never used:', [f'{x}>{z}' for x,z in rs if (ing,x,z) not in u])
# single extra rule that would fix row 11 or 29 without breaking others
base_ok,base_bad=run(RULES1)
badn=[x[0] for x in base_bad]
for target in (11,29):
    b,ing,price,ef=rows[target-1]
    found=[]
    for i in set(ing):
        for x in EFF:
            for z in EFF:
                if x==z or any(a==x for a,_ in RULES1[i]): continue
                r=copy.deepcopy(RULES1); r[i].append((x,z))
                ok,bad=run(r)
                if target not in [q[0] for q in bad] and ok>base_ok: found.append(f'{i}:{x}>{z}')
    print('row',target,'single extra rules that fix it:',found[:20])

print('--- fallbacks')
r=copy.deepcopy(RULES1)
for ing,a,b in alts:
    i=r[ing].index(tuple(a.split('>'))); r[ing].append(tuple(b.split('>')))
    ok,bad=run(r); print('cumulative fallback',ing,b,'->',ok,[x[0] for x in bad])
u2=used_rules(r)
for ing,a,b in alts:
    x,z=b.split('>'); print(ing,b,'used' if (ing,x,z) in u2 else 'never used')

print('--- extra recipes')
X=[('OG Kush','Banana,Gasoline,Paracetamol,Cuke,Mega Bean,Battery,Banana,Cuke',171,'Tropic Thunder,Anti-Gravity,Zombifying,Jennerising,Glowing,Cyclopean,Bright-Eyed,Thought-Provoking'),
('OG Kush','Cuke,Mega Bean',84,'Glowing,Cyclopean,Foggy'),
('OG Kush','Banana,Iodine,Mega Bean,Motor Oil,Cuke,Battery,Horse Semen,Mega Bean',176,'Glowing,Electrifying,Anti-Gravity,Zombifying,Tropic Thunder,Cyclopean,Bright-Eyed,Long Faced'),
('OG Kush','Mouth Wash,Viagor',81,'Anti-Gravity,Balding,Tropic Thunder'),
('OG Kush','Cuke,Horse Semen,Mega Bean',102,'Glowing,Cyclopean,Long Faced,Foggy'),
('OG Kush','Gasoline,Cuke,Battery,Mega Bean',118,'Glowing,Zombifying,Cyclopean,Bright-Eyed,Foggy'),
('OG Kush','Viagor,Gasoline,Cuke,Mega Bean,Battery',134,'Glowing,Tropic Thunder,Zombifying,Cyclopean,Foggy,Bright-Eyed'),
('OG Kush','Mouth Wash',64,''),('OG Kush','Mega Bean',64,''),('Green Crack','Mega Bean',67,''),('Granddaddy Purple','Viagor',60,''),
('Shroom','Motor Oil,Cuke,Paracetamol,Gasoline,Cuke,Battery,Horse Semen,Mega Bean',300,''),('Shroom','Cuke,Paracetamol,Motor Oil,Mega Bean,Cuke,Horse Semen',200,''),('Shroom','Viagor',0,''),
('Cocaine','Motor Oil,Cuke,Paracetamol,Gasoline,Cuke,Battery,Horse Semen,Mega Bean',0,''),('Meth','Motor Oil,Cuke,Paracetamol,Gasoline,Cuke,Battery,Horse Semen,Mega Bean',0,'')]
for b,ing,price,ef in X:
    cur=list(START[b])
    for i in ing.split(','): cur=mix(cur,fix(i),RULES1)
    calc=BASE[b]*(1+sum(EFF[e] for e in cur))
    print(b,ing,'| src',price,'sim',round(calc,1),'| match' if ef and set(eff(ef))==set(cur) else '| sim effects:', '' if ef and set(eff(ef))==set(cur) else cur)

NAMES={'Mouth Wash':'Mouth wash','Flu Medicine':'Flu medicine','Energy Drink':'Energy drink','Motor Oil':'Motor oil','Mega Bean':'Mega bean','Horse Semen':'Horse semen'}
def nm(i): return NAMES.get(i,i)
ORDER=['Calming','Euphoric','Focused','Munchies','Refreshing']
items=[]
seen={}
def add(b,ing,price,printed,src,pricetxt=None):
    cur=list(START[b])
    for i in ing: cur=mix(cur,i,RULES1)
    calc=BASE[b]*(1+sum(EFF[e] for e in cur))
    key=(b,tuple(ing))
    if key in seen:
        seen[key]['src'].add(src); return
    ok = printed is None or set(printed)==set(cur)
    r={'b':b,'ing':ing,'price':pricetxt or str(price),'printed':printed,'sim':cur,'calc':calc,'src':{src},'ok':ok}
    seen[key]=r; items.append(r)
for n,(b,ing,price,ef) in enumerate(rows,1):
    if n==34: continue
    add(b,ing,price,ef,'G')
for b,ing,price,ef in X[:7]: add(b,[fix(i) for i in ing.split(',')],price,eff(ef),'B')
for b,ing,price,ef in X[7:11]: add(b,[fix(i) for i in ing.split(',')],price,None,'M')
add('Shroom',[fix(i) for i in X[11][1].split(',')],0,None,'S','300 or more')
add('Shroom',[fix(i) for i in X[12][1].split(',')],0,None,'S','200 or more')
heads=[('OG Kush','Plants: OG Kush (plain 38, Calming)'),('Sour Diesel','Plants: Sour Diesel (plain 40, Refreshing)'),('Green Crack','Plants: Green Crack (plain 43, Energizing)'),('Granddaddy Purple','Plants: Granddaddy Purple (plain 44, Sedating)'),('Shroom','Mushrooms (plain about 65, no effect)'),('Meth','Crystal line (plain 70, no effect)'),('Cocaine','Powder line (plain 150, no effect)')]
out=[]
for key,head in heads:
    L=sorted([r for r in items if r['b']==key], key=lambda r:(float(re.match(r'\d+',r['price']).group()), len(r['ing'])))
    out.append(f'\n**{head}**: {len(L)} mixes\n')
    out.append('| Ingredients, in this order | Effects on the finished piece | Price | Source |\n|---|---|---|---|')
    for r in L:
        eff_list = r['printed'] if r['printed'] is not None else r['sim']
        note=''
        if r['printed'] is None: note=' (our run)'
        s=', '.join(eff_list)+note
        if not r['ok']:
            miss=sorted(set(r['printed'])-set(r['sim'])); extra=sorted(set(r['sim'])-set(r['printed']))
            s+=f" [our run has {' and '.join(extra) or 'nothing'} instead of {' and '.join(miss) or 'nothing'}, price {int(r['calc']+0.5)}]"
        out.append(f"| {', '.join(nm(i) for i in r['ing'])} | {s} | {r['price']} | {''.join(sorted(r['src']))} |")
open('recipes.md','w',encoding='utf-8').write('\n'.join(out)+'\n')
print('unique mixes:',len(items),'printed-effect mixes:',sum(1 for r in items if r['printed'] is not None),'not coming out:',[(r['b'],r['ing'][:3]) for r in items if not r['ok']])

u=used_rules(RULES1)
added={('Banana','Smelly','Anti-Gravity'),('Battery','Cyclopean','Glowing')}
ALT={'Cuke':['Slippery → Athletic'],'Gasoline':['Energizing → Spicy'],'Motor Oil':['Energizing → Schizophrenic'],'Mega Bean':['Sneaky → Glowing','Thought-Provoking → Cyclopean']}
PRICE={'Cuke':2,'Banana':2,'Paracetamol':3,'Donut':3,'Viagor':4,'Mouth Wash':4,'Flu Medicine':5,'Gasoline':5,'Energy Drink':6,'Motor Oil':6,'Mega Bean':7,'Chili':7,'Battery':8,'Iodine':8,'Addy':9,'Horse Semen':9}
o=['| Ingredient | Adds | Turns old effect into new (bold = a printed recipe proves it) | Also in the list, unproven |','|---|---|---|---|']
tot=prov=0
for i in PRICE:
    cells=[]
    for x,z in RULES1[i]:
        tot+=1
        s=f'{x} → {z}'
        if (i,x,z) in u: s=f'**{s}**'; prov+=1
        if (i,x,z) in added: s+=' (added by us)'
        cells.append(s)
    o.append(f"| {nm(i)} | {OWN[i]} | {'; '.join(cells)} | {'; '.join(ALT.get(i,[])) or '-'} |")
open('rules.md','w',encoding='utf-8').write('\n'.join(o)+'\n')
print('rules',tot,'proven',prov)

COND={('Banana','Energizing'):'Cyclopean',('Paracetamol','Energizing'):'Munchies',('Mega Bean','Energizing'):'Thought-Provoking',('Battery','Euphoric'):'Electrifying',('Battery','Electrifying'):'Zombifying'}
_mix=mix
def mix(cur,ing,rules):
    start=list(cur); cur=list(cur); done=set()
    for ph in (1,2):
        for (x,z) in rules[ing]:
            if (x,z) in done: continue
            c=COND.get((ing,x))
            if x in start and x in cur and z not in cur and not (c and c in start):
                cur[cur.index(x)]=z; done.add((x,z))
    own=OWN[ing]
    if own not in cur and len(cur)<8: cur.append(own)
    return cur
ok,bad=run(RULES1); print('with the list\'s extra conditions:',ok,[b[0] for b in bad])

allc=dict(COND)
for k,v in allc.items():
    COND.clear(); COND[k]=v
    ok,bad=run(RULES1); print(k,'blocked if',v,'->',ok,[b[0] for b in bad])
