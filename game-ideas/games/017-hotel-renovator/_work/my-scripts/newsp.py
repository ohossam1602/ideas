# prints news posts whose heading matches any of the given words
import sys,re
sys.stdout.reconfigure(encoding="utf-8")
t=open("D:/Omar Games/games/017-hotel-renovator/_work/steam/news.md",encoding="utf-8").read()
t=t[t.index("## Texts"):]
parts=re.split(r"\n(?=### \d{4}-\d\d-\d\d)",t)[1:]
lim=int(sys.argv[1])
for w in sys.argv[2:]:
    for p in parts:
        h=p.split("\n",1)[0]
        if re.search(w,h):
            print(p[:lim].strip()); print()
