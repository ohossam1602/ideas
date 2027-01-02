import re,glob
for f in sorted(glob.glob('/home/user/gmwork/games/046-bramble-the-mountain-king/*.md')):
    for i,l in enumerate(open(f,encoding='utf-8'),1):
        for q in re.findall(r'"([^"]{25,})"',l):
            n=len([x for x in re.split(r'(?<=[.!?])\s+',q.strip()) if x])
            if n>2: print(f[-30:],i,n,q[:160])
