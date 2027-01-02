import sys,re
B='/home/user/gmwork/games/038-p-t-silent-hills/'
rep='/home/user/gmwork/checks/038-3.md'
t=open(rep,encoding='utf-8').read()
s=t.split('## Exact corrections',1)[1].split('\n## ',1)[0]
n=bad=0
for l in s.splitlines():
    if not l.startswith('| ') or l.startswith('| FILE') or l.startswith('| ---'): continue
    c=[x.strip() for x in l.strip().strip('|').split(' | ')]
    n+=1
    if len(c)!=4 or l.count('|')!=5: bad+=1; print('CELLS',len(c),l.count('|'),l[:90]); continue
    k=open(B+c[0],encoding='utf-8').read().count(c[1])
    if k!=1 or c[1]==c[2]: bad+=1
    print(k,c[0],c[1][:70])
print(n,'rows',bad,'bad')
