import re,sys
news=open('D:/Omar Games/games/019-aquarist/_work/steam/news.md',encoding='utf-8').read()
parts=re.split(r'(?m)^### ',news)[1:]
lim=int(sys.argv[2])
want=sys.argv[1].split(',')
for p in parts:
    head,_,body=p.partition('\n')
    for w in want:
        d,_,key=w.partition(':')
        if head.startswith(d) and (not key or key.lower() in head.lower()):
            b=re.sub(r'\n\s*\n+','\n',body.strip())
            print('### '+head); print(b[:lim]+('…[cut]' if len(b)>lim else ''))
