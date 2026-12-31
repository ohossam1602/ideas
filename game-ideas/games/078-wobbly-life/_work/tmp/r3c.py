import re,os
R='/home/user/gmwork/checks/078-3.md'; fd='/home/user/gmwork/games/078-wobbly-life'
t=open(R,encoding='utf-8').read()
part=re.search(r"^## Exact corrections\s*\n(.*?)(?=^## |\Z)",t,re.M|re.S)
for l in part[1].splitlines():
    c=[x.strip().replace("\\|","|") for x in re.split(r"(?<!\\)\|",l.strip().strip("|"))]
    if len(c)>=3 and c[0].strip('`').endswith('.md'):
        s=open(os.path.join(fd,c[0]),encoding='utf-8').read()
        print(len(c),s.count(c[1]),c[0],'|',c[1],'=>',c[2])
