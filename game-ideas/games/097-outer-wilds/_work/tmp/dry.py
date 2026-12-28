import re,os
t=open('/home/user/gmwork/checks/097-1.md',encoding='utf-8').read(); fd='/home/user/gmwork/games/097-outer-wilds/'
part=re.search(r"^## Exact corrections\s*\n(.*?)(?=^## |\Z)",t,re.M|re.S)[1]
for l in part.splitlines():
    c=[x.strip() for x in re.split(r"(?<!\\)\|",l.strip().strip('|'))]
    if len(c)>1: print(len(c),c[0],open(fd+c[0],encoding='utf-8').read().count(c[1]) if os.path.exists(fd+c[0]) else '-',c[1][:60])
