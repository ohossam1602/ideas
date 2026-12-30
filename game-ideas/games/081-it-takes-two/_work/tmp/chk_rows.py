rows=[];on=False
for l in open('/home/user/gmwork/checks/081-2.md',encoding='utf-8'):
    l=l.rstrip('\n')
    if l.startswith('## '): on=l=='## Exact corrections'; continue
    if on and l and not l.startswith('FILE |'): rows.append(l)
import collections
txt={}
for r in rows:
    p=r.split(' | ')
    if len(p)!=4 or r.count('|')!=3: print('SHAPE',len(p),r[:120]); continue
    f,o,n,s=p
    t=txt.setdefault(f,open(f,encoding='utf-8').read())
    c=t.count(o)
    if c!=1: print('COUNT',c,f,'::',o)
print(len(rows),'rows')
# simulate
for r in rows:
    f,o,n,s=r.split(' | ')
    if txt[f].count(o)!=1: print('AFTER',txt[f].count(o),f,o)
    txt[f]=txt[f].replace(o,n)
for f,k in [('02-content.md','Prison of'),('02-content.md','King and queen'),('02-content.md','Vacuum tower | 1'),('02-content.md','ships ahoy'),('09-what-players-disliked.md','Boss fight of the prologue'),('01-gameplay.md','Alone with'),('05-story-and-characters.md','one ear gets')]:
    for l in txt[f].split('\n'):
        if k in l: print('>>',l[:520])
