import json, sys, re, random
sys.stdout.reconfigure(encoding='utf-8')
base='D:/Omar Games/games/045-bendy-and-the-ink-machine/'
R={}
for l in open(base+'_work/reviews/raw.jsonl',encoding='utf-8'):
    r=json.loads(l)
    if r.get('n'): R[r['n']]=r
files=['08-what-players-liked.md','09-what-players-disliked.md','01-gameplay.md','07-controls-and-interface.md','06-sound-and-music.md','03-progression-and-economy.md','05-story-and-characters.md','10-similar-games.md','02-content.md','04-art-and-look.md','00-overview.md']
cited=[]
for f in files:
    for i,line in enumerate(open(base+f,encoding='utf-8'),1):
        for m in re.finditer(r'\b([NP]\d{1,4})\b',line):
            cited.append((m.group(1),f,i))
ids=sorted(set(c[0] for c in cited))
random.seed(int(sys.argv[1]))
pick=random.sample(ids,5)
for p in pick:
    r=R[p]
    print('=====',p,r['date'],'helpful',r['helpful'],'hours',r['hours_then'],r['language'])
    for c in cited:
        if c[0]==p:
            line=open(base+c[1],encoding='utf-8').read().split('\n')[c[2]-1]
            j=line.find(p)
            print('  CITED',c[1],c[2],'...',line[max(0,j-260):j+60])
    print('TEXT:',r['text'][:700].replace('\n',' '))
