import re
man=open('02-content.md',encoding='utf-8').read().split('\n')
src=open('_work/steam/achievements.md',encoding='utf-8').read().split('\n')
def norm(s): return re.sub(r'[^a-z0-9]','',s.lower())
# parse source blocks: percentage, title (# ...), description
items={}
pct=None
for i,l in enumerate(src):
    if re.match(r'^\d+(\.\d+)?%$',l.strip()): pct=l.strip()
    if l.startswith('# ') and i>10:
        title=l[2:].strip()
        desc=''
        for j in range(i+1,min(i+8,len(src))):
            if src[j].strip() and not src[j].startswith('#'): desc=src[j].strip(); break
        items[norm(title)]=(pct,desc,title); pct=None
i0=[i for i,l in enumerate(man) if l.startswith('## Achievements')][0]
n=0;bad=0
for l in man[i0+1:]:
    if l.startswith('## '): break
    if l.startswith('|') and not l.startswith('| Name') and not l.startswith('|---'):
        c=[x.strip() for x in l.strip('|').split('|')]
        if len(c)<4: continue
        n+=1
        it=items.get(norm(c[0]))
        if not it: print('NOT FOUND',c[0]); bad+=1; continue
        if c[3].endswith('%') and it[0]!=c[3]: print('PCT',c[0],c[3],it[0]); bad+=1
print('rows',n,'items in source',len(items),'bad',bad)
