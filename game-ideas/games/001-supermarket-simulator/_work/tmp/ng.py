# -*- coding: utf-8 -*-
# ng.py "regex" [width] : patch-note lines with date and title of their post
import re,sys,io
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8')
R='D:/Omar Games/games/001-supermarket-simulator/_work/steam/news.md'
rx=re.compile(sys.argv[1],re.I); w=int(sys.argv[2]) if len(sys.argv)>2 else 200
head=''
for i,l in enumerate(open(R,encoding='utf-8'),1):
    l=l.rstrip('\n')
    if re.match(r'#+ ',l): head=l.strip('# ')[:40]
    for m in rx.finditer(l):
        a=max(0,m.start()-w//2); print(f"{i} [{head}] {l[a:m.end()+w//2]}"); break
