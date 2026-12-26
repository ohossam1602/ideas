import re,os,glob
base='D:/Omar Games/games/029-zoo-simulator/'
names={os.path.basename(p)[:3]:os.path.basename(p) for p in glob.glob(base+'images/*.jpg')}
for p in sorted(glob.glob(base+'[0-1][0-9]-*.md')):
    s=open(p,encoding='utf-8',newline='').read()
    miss=[]
    def rep(m):
        n=m.group(1)
        if n in names: return '`'+names[n]+'`'
        miss.append(n); return m.group(0)
    t,k=re.subn(r'`(\d{3})`',rep,s)
    if t!=s:
        open(p,'w',encoding='utf-8',newline='').write(t)
    if k or miss: print(os.path.basename(p),'replaced',k-len(miss),'unknown',miss)
    bad=[x for x in re.findall(r'`(\d{3}-[^`]*\.jpg)`',t) if x not in names.values()]
    if bad: print('  BAD NAMES',bad)
