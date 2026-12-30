import re,sys
t=open('/home/claude/gmwork/games/087-the-forest/_work/steam/news.md').read()
b=re.split(r'(?m)^(?=### )',t)
for d in sys.argv[2:]:
    for x in b:
        if x.startswith('### '+d): print(x[:int(sys.argv[1])],'\n---')
