import re,glob
man=open('../02-content.md',encoding='utf-8').read().splitlines()
start=next(i for i,l in enumerate(man) if l.startswith('## Achievements'))
rows=[]
for l in man[start:]:
    if l.startswith('## ') and not l.startswith('## Achievements'): break
    if l.startswith('|'):
        c=[x.strip() for x in l.strip().strip('|').split('|')]
        if len(c)>=2 and c[0] not in ('Achievement','Name','---') and not c[0].startswith('-'): rows.append((c[0],c[1]))
src=[]
for f in glob.glob('pages/wemod-com-cheats-viscera-cleanup-detail-trainers-achievements*.txt')+glob.glob('pages/vandal*.txt'):
    src+=open(f,encoding='utf-8').read().splitlines()
def norm(s): return re.sub(r'[^a-z0-9]','',s.lower())
miss=[]
for name,txt in rows:
    hit=None
    for l in src:
        if l.startswith('| |'):
            body=l[3:].split('|')[0].strip()
            if norm(body).startswith(norm(name)): hit=body[len(name):].strip(); break
    if hit is None: miss.append(name)
    else: print(f"{name}: {txt[:90]} || {hit[:150]}")
print('rows',len(rows),'unmatched',miss)
