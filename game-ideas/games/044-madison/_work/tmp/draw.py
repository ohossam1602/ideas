import re,random,sys
sys.stdout.reconfigure(encoding='utf-8')
base='D:/Omar Games/games/044-madison/'
c={}
for f in ('08-what-players-liked.md','09-what-players-disliked.md'):
    for i,l in enumerate(open(base+f,encoding='utf-8'),1):
        for n in re.findall(r'\b[NP]\d{1,3}\b',l):
            c.setdefault(n,[]).append((f[:2],i))
print(len(c),'different reviews cited in 08 and 09')
random.seed(20261225)
d=random.sample(sorted(c),8)
for n in d: print(n,c[n])
