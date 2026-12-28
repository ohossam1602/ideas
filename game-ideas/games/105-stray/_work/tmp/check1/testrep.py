import re
A='/home/claude/run/game-ideas/games/105-stray/'
L=open('/home/claude/run/game-ideas/checks/105-1.md').read().split('## Exact corrections')[1].split('\n## ')[0].split('\n')
t={};k=0;b=0
for l in L:
    if not l.startswith('| ') or l.startswith('| FILE'): continue
    c=[x.strip().replace('\\|','|') for x in re.split(r'(?<!\\)\|',l)[1:-1]]
    if len(c)!=4: print('COLS',l);b+=1;continue
    f,o,n,s=c;k+=1
    if f not in t:t[f]=open(A+f).read()
    if open(A+f).read().count(o)!=1 or t[f].count(o)!=1 or not n: b+=1;print('BAD',f,o)
    t[f]=t[f].replace(o,n)
print(k,'rows',b,'bad')
import json
for f in t: print(f, t[f]==open('g3/'+f).read())
