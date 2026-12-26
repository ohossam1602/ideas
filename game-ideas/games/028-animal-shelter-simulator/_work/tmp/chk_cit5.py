import re,json,sys
sys.stdout.reconfigure(encoding='utf-8')
rv={}
for l in open('D:/Omar Games/games/028-animal-shelter-simulator/_work/reviews/raw.jsonl',encoding='utf-8'):
    d=json.loads(l); rv[d['n']]=d
for n in ['P359','P399','P401','P449']:
    t=rv[n]['text']; m=re.search(r'DS|old|child|game|play|remind|nintendo|pet vet|sequel|детств|игр',t,re.I)
    s=m.start() if m else 0
    ms=[m for m in re.finditer(r'\bDS\b|childhood|nostalg|reminds?|pet vet|nintendo|old pc|back in|when i was|DSi',t,re.I)]
    print('==',n,rv[n]['language'],len(t))
    for m in ms[:3]: print('  ..',t[max(0,m.start()-100):m.end()+120].replace('\n',' '))
    if not ms: print('  ',t[:300].replace('\n',' '))
nin=[d['n'] for d in rv.values() if re.search(r'nintendogs|닌텐독스|ニンテンドッグス|нинтендогс',d['text'],re.I)]
print(nin)
