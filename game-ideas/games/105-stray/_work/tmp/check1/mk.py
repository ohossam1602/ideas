import json,shutil,os
from textrows import T
A='/home/claude/run/game-ideas/games/105-stray/'
N=json.load(open('numrows.json'))
rows=[list(x) for x in T]+N
order=['00','01','02','03','04','05','06','07','08','09','10','11','12','im']
rows.sort(key=lambda r:order.index(r[0][:2]))
txt={};bad=0
for f,o,n,s in rows:
    t0=open(A+f).read()
    if f not in txt: txt[f]=t0
    a,b=t0.count(o),txt[f].count(o)
    if a!=1 or b!=1 or '\n' in o+n: bad+=1; print('BAD',a,b,f,o)
    else: txt[f]=txt[f].replace(o,n)
shutil.rmtree('g3',ignore_errors=True); shutil.copytree('g2','g3')
for f in txt:
    os.makedirs(os.path.dirname('g3/'+f) or '.',exist_ok=True); open('g3/'+f,'w').write(txt[f])
json.dump(rows,open('rows.json','w'),ensure_ascii=False)
print(len(rows),'rows',bad,'bad',len(T),'text')
