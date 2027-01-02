import re
G='/home/user/gmwork/games/046-bramble-the-mountain-king/'
t=open('/home/user/gmwork/checks/046-2.md',encoding='utf8').read()
s=t.split('## Exact corrections\n')[1].split('\n## ')[0]
for l in s.strip().split('\n'):
    p=[x.strip() for x in l.split(' | ')]
    print(len(p), l.count('|'), open(G+p[0],encoding='utf8').read().count(p[1]), p[0], p[1][:50])
