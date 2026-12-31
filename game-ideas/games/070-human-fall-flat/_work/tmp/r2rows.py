B='/home/user/gmwork/games/070-human-fall-flat/'
t=open('/home/user/gmwork/checks/070-2.md',encoding='utf-8').read()
s=t.split('## Exact corrections\n',1)[1].split('## Small things')[0]
import collections
files={}
for r in s.strip().splitlines():
    p=[x.strip() for x in r.split(' | ')]
    if len(p)!=4 or r.count('|')!=3: print('BAD ROW',len(p),r[:90]); continue
    f=files.setdefault(p[0],open(B+p[0],encoding='utf-8').read())
    c=f.count(p[1])
    if c!=1: print('COUNT',c,p[0],p[1][:90])
    else: files[p[0]]=f.replace(p[1],p[2])
print('rows',len(s.strip().splitlines()))
