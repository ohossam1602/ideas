import json,re
rows=[json.loads(l) for l in open('_work/reviews/raw.jsonl',encoding='utf-8')]
pos=[r for r in rows if r['kind']=='positive' and len((r['text'] or ''))>=3]
full=r'beautiful|pretty|gorgeous|graphics are (great|good|nice|fant)|stunning|good graphics|nice graphics|schön|hübsch|joli|beau |magnifique|bonit|hermos|lind[oa]s?|piękn|ładn|красив|漂亮|好看|美|きれい|綺麗|예쁘|güzel|szép'
rest=full.replace('|pretty','').replace('|美','')
F=re.compile(full,re.I);R=re.compile(rest,re.I)
hit=[r for r in pos if F.search(r['text'] or '')]
only=[r for r in hit if not R.search(r['text'] or '')]
print(len(hit),'hits; only via "pretty" or 美:',len(only))
for r in only:
    t=r['text']; m=re.search(r'pretty|美',t,re.I)
    print('P'+str(r['n']).lstrip('PN'),t[max(0,m.start()-25):m.end()+25].replace(chr(10),' '))
