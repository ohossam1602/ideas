import re,sys,os
sys.stdout.reconfigure(encoding='utf-8')
base='D:/Omar Games/games/044-madison/'
files=['00-overview.md','01-gameplay.md','02-content.md','03-progression-and-economy.md','04-art-and-look.md','05-story-and-characters.md','06-sound-and-music.md']
for f in files:
    for i,l in enumerate(open(base+f,encoding='utf-8'),1):
        l=l.rstrip('\n')
        ms=list(re.finditer(r'\b[NP]\d{1,4}\b',l))
        if not ms: continue
        a=max(0,ms[0].start()-230); b=min(len(l),ms[-1].end()+60)
        s=l[a:b]
        if len(s)>430: s=s[:200]+' [..] '+s[-220:]
        print(f"{f[:2]}:{i} {s}")
