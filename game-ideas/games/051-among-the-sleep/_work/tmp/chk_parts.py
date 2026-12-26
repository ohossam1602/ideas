import re
for f in ['08-what-players-liked.md','09-what-players-disliked.md']:
    t=open(f,encoding='utf-8').read()
    secs=re.split(r'(?m)^(?=### )',t)[1:]
    print(f,len(secs))
    for s in secs:
        s=s.split('\n## ')[0]
        head=s.split('\n')[0][4:40]
        q=len(re.findall(r'["\u201c][^"\u201d]{8,}["\u201d]',s))
        fr=bool(re.search(r'how often|often:|\babout \d+|\d+ (of|reviews|mentions)|reviews (name|mention|say)|very often|often|common|rare|few',s,re.I))
        ng=bool(re.search(r'for a new game|for ours|a new game',s,re.I))
        why=bool(re.search(r'why|reason|because',s,re.I))
        if not (q and fr and ng): print('  ',head,'quotes',q,'freq',fr,'newgame',ng,'why',why)
