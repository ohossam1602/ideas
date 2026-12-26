import re
t=open('04-art-and-look.md',encoding='utf-8').read().split('\n')
sec=None; out={}
for l in t:
    if l.startswith('## '): sec=l[3:40]; out[sec]=[0,0]; continue
    if sec and re.match(r'(- |\d+\. |\| )',l) and not re.match(r'\|\s*(Point|Place|Figure|Effect|---|Part|Thing|What\b)|\|[- |]+$',l):
        out[sec][1]+=1
        if not re.search(r'\d{3}-[a-z]|\((pictures? )?\d{3}\b|pictures? \d{3}\b|\b\d{3}\)|`\d{3}|\b\d{3}, \d{3}\b',l): out[sec][0]+=1
for s,(n,a) in out.items(): print(f'{n:3d} of {a:3d} without a picture | {s}')
