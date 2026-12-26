import re
man=open('02-content.md',encoding='utf-8').read().split('\n')
src=open('_work/steam/achievements.md',encoding='utf-8').read()
i0=[i for i,l in enumerate(man) if l.startswith('## Achievements')][0]
n=0
def norm(s): return re.sub(r'[^a-z0-9]','',s.lower().replace('’',"'"))
S=norm(src)
for l in man[i0:]:
    if l.startswith('## ') and not l.startswith('## Achievements'): break
    if l.startswith('|') and not l.startswith('| Name') and not l.startswith('|---'):
        c=[x.strip() for x in l.strip('|').split('|')]
        if len(c)<4: continue
        n+=1
        if norm(c[2]) not in S: print('desc not in source:',c[0],'|',c[2])
        if c[3].endswith('%'):
            m=[ln for ln in src.split('\n') if norm(c[0]) in norm(ln) and c[3] in ln]
            if not m: print('share mismatch:',c[0],c[3])
print(n)
