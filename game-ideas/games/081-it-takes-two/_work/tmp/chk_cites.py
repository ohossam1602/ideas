import json,re,sys
R={};D={}
for l in open('_work/reviews/raw.jsonl',encoding='utf-8'):
    r=json.loads(l)
    if r.get('n'): R[r['n']]=re.sub(r'\s+',' ',r['text']); D[r['n']]=r['date']
seen=set()
for f in ['01-gameplay.md','02-content.md','03-progression-and-economy.md','05-story-and-characters.md','07-controls-and-interface.md']:
    for m in re.finditer(r'\b([NP]\d{1,4})\b',open(f,encoding='utf-8').read()):
        if m.group(1) in R and len(R[m.group(1)])<=420: seen.add(m.group(1))
for f in ['00-overview.md','04-art-and-look.md','06-sound-and-music.md','08-what-players-liked.md','09-what-players-disliked.md','10-similar-games.md','11-how-ours-could-be-better.md','12-sources.md']:
    for i,l in enumerate(open(f,encoding='utf-8'),1):
        for m in re.finditer(r'\b([NP]\d{1,4})\b',l):
            n=m.group(1)
            if n in seen or n not in R or len(R[n])>420: continue
            seen.add(n); print(f[:2],i,n,'| MAN:',l[max(0,m.start()-120):m.end()+4].strip(),'| REV:',R[n])
print('N677',D['N677'],R['N677']); print('N653',D['N653']); print('N103',R['N103'][:1500]); print('P537',R['P537'])
rx=re.compile(r'\bads?\b|advert|реклам|广告|廣告|publicidad|propaganda|werbung|광고|広告',re.I)
for n,t in R.items():
    for m in rx.finditer(t): print('AD',n,D[n],t[max(0,m.start()-90):m.end()+90])
