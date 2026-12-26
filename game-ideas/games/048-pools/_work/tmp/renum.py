import json,os,re,sys
sys.stdout.reconfigure(encoding='utf-8')
b='D:/Omar Games/games/048-pools/'
m={93:8,94:44,95:19,96:29,97:59,98:62,99:73,100:60,101:69,102:70,103:76,104:77,105:93,106:94,107:95,108:96,109:97,110:98,111:99,112:100}
names={int(f[:3]):f for f in os.listdir(b+'images') if re.match(r'\d{3}-',f)}
assert len(names)==100,len(names)
ren={}
for o,n in m.items():
    f=names[o]; ren[f]=f'{n:03d}'+f[3:]
free=set(range(1,101))-set(names)
print('free before',sorted(free))
# two steps, so that nothing is overwritten
for f in ren: os.rename(b+'images/'+f,b+'images/tmp-'+f)
for f,g in ren.items():
    assert not os.path.exists(b+'images/'+g),g
    os.rename(b+'images/tmp-'+f,b+'images/'+g)
cj=json.load(open(b+'_work/cand.json',encoding='utf-8'))
raw=open(b+'_work/cand.json',encoding='utf-8').read()
for x in cj:
    if x.get('kept') in ren: x['kept']=ren[x['kept']]
ind=1 if raw.startswith('[\n {') else None
json.dump(cj,open(b+'_work/cand.json','w',encoding='utf-8'),ensure_ascii=False,indent=ind)
t=open(b+'images/index.md',encoding='utf-8').read().splitlines()
head=[x for x in t if not re.match(r'\|\s*\d{3}-',x)]
rows=[x for x in t if re.match(r'\|\s*\d{3}-',x)]
for i,r in enumerate(rows):
    f=r.split('|')[1].strip()
    if f in ren: rows[i]=r.replace(f,ren[f],1)
rows.sort(key=lambda r:r.split('|')[1].strip())
rep=[('every player asks "must I go in there?"','every player asks himself whether he must go in there'),
('Two small colour spots are enough to say "children were here"','Two small colour spots are enough to say that children were here'),
('stairs, landings and rails cross each other in white and black tiles, like a drawing of impossible stairs','stairs, landings, rails, arches and windows in white and black tiles lie one above the other'),
('| 053-stair-maze.jpg | late | Chapter 4: ','| 053-stair-maze.jpg | late | Probably the stair maze of chapter 4 (the shop does not name the chapter): '),
('New material (pale stone) marks a place that "was not part of the plan"','A new material (pale stone) marks a place that, as the achievement says, "wasn\'t a part of the itinerary"'),
('Warm light and soft colour say "safe" without a word','Warm light and soft colour promise safety without a word'),
('it is only there sometimes. The guide speaks of a top hat too; it cannot be made out in this picture','it is only there sometimes. The guide speaks of a top hat too, which cannot be made out here'),
]
s='\n'.join(rows)
for a,c in rep:
    assert s.count(a)==1,(s.count(a),a)
    s=s.replace(a,c)
open(b+'images/index.md','w',encoding='utf-8',newline='\n').write('\n'.join(head).rstrip('\n')+'\n'+s+'\n')
print(len(rows),'rows')
