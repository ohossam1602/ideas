import collections,sys
sys.stdout.reconfigure(encoding='utf-8')
b='D:/Omar Games/games/046-bramble-the-mountain-king/_work/'
for f in ('tags-neg.txt','tags-pos.txt'):
    c=collections.Counter(); n=0
    for l in open(b+f,encoding='utf-8'):
        p=l.split()
        if not p: continue
        n+=1
        for t in set(p[1:]): c[t]+=1
    print(f,n)
    print('  ',', '.join(f'{k} {v} ({100*v/n:.1f}%)' for k,v in c.most_common()))
