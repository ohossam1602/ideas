import re,sys
t=open('/home/claude/run/game-ideas/games/089-green-hell/_work/steam/news.md').read().split('\n')
rx=re.compile(sys.argv[1],re.I); d=''; k=0; w=int(sys.argv[2]) if len(sys.argv)>2 else 200
for i,l in enumerate(t):
    if i<203: continue
    m=re.match(r'#+ .*?(\d{4}-\d\d-\d\d)',l)
    if m: d=m[1]
    if rx.search(l) and not l.startswith('#'):
        for m in list(rx.finditer(l))[:2]:
            s=l[max(0,m.start()-w//2):m.end()+w//2]
            print(d,s); k+=1
print(k)
