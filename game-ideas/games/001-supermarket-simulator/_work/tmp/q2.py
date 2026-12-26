import re,random,glob
exec(open('tmp/chk.py',encoding='utf-8').read())
refs=[]
for f in sorted(glob.glob('../[01]*.md')):
    for i,l in enumerate(open(f,encoding='utf-8'),1):
        for m in re.finditer(r'\b([NP]\d{1,4})\b',l):
            refs.append((f[3:],i,m.group(1),l.strip()))
ids=sorted(set(r[2] for r in refs))
random.seed(20261225)
pick=random.sample(ids,5)
for p in pick:
    for f,i,x,l in refs:
        if x==p:
            print(f"--- {p} in {f}:{i}: {l[:300]}")
            break
    show([p],700)
print(len(ids),'distinct ids cited')
