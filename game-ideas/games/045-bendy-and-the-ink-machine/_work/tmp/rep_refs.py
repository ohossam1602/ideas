import re,glob,collections
d='/home/user/gmwork/games/045-bendy-and-the-ink-machine/'
c=collections.OrderedDict()
for f in sorted(glob.glob(d+'[01]*.md')):
    if '12-' in f: continue
    for i,l in enumerate(open(f),1):
        for m in re.finditer(r'\b([NP])(\d{1,4})\b',l):
            r=m.group(0)
            a=max(0,m.start()-170); c.setdefault(r,[]).append((f.split('/')[-1][:2],i,l[a:m.end()].strip().replace('\n',' ')))
print(len(c))
for r in sorted(c,key=lambda x:(x[0],int(x[1:]))): print(r,' || '.join(f'{f}:{i} {t[-150:]}' for f,i,t in c[r]))
