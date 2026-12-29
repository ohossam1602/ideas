# prints whole posts of the news file by date: nw.py DATE...
import re,sys
t=open('/home/claude/gmwork/games/093-dying-light/_work/steam/news.md',encoding='utf-8').read()
P=re.split(r'(?m)^(?=### 20)',t)
for a in sys.argv[1:]:
    for p in P:
        if p.startswith('### '+a): print(re.sub(r'\n{2,}','\n',re.sub(r'https?://\S+','',p)))
