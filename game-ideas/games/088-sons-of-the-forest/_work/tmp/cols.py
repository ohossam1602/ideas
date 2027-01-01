import glob
for f in sorted(glob.glob('/home/user/gmwork/games/088-sons-of-the-forest/*.md'))+['/home/user/gmwork/games/088-sons-of-the-forest/images/index.md']:
    n=None
    for i,l in enumerate(open(f,encoding='utf-8'),1):
        if l.startswith('|'):
            c=l.rstrip().count('|')
            if n is None: n=c
            elif c!=n: print(f[-28:],i,c,n,l[:80])
        else: n=None
