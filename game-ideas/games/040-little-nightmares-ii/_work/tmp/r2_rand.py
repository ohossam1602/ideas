import json,random,sys
rows=[json.loads(l) for l in open('/home/user/gmwork/games/040-little-nightmares-ii/_work/reviews/raw.jsonl',encoding='utf-8')]
import re
man=''.join(open('/home/user/gmwork/games/040-little-nightmares-ii/'+f).read() for f in ['00-overview.md','01-gameplay.md','02-content.md','03-progression-and-economy.md','04-art-and-look.md','05-story-and-characters.md','06-sound-and-music.md','07-controls-and-interface.md','08-what-players-liked.md','09-what-players-disliked.md'])
known=set(re.findall(r'\b[NP]\d+\b',man)); print(len(known),'cited')
c=[r for r in rows if r['n'] and r['n'] not in known and 500<len(r['text'])<1800 and r['language'] in('english','russian','german','french','spanish','latam','brazilian','portuguese')]
random.seed(int(sys.argv[1])); s=random.sample(c,int(sys.argv[2]))
for r in s: print('###',r['n'],r['date'][:7],r['language'][:5],'v',r['helpful']); print(' '.join(r['text'].split())[:900])
