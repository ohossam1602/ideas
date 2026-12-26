import json,re,sys
sys.stdout.reconfigure(encoding='utf-8')
R=[json.loads(l) for l in open('D:/Omar Games/games/044-madison/_work/reviews/raw.jsonl',encoding='utf-8')]
v=re.compile(r'visage|visaje|визаж|비사지|ヴィサージュ|面容|面貌',re.I)
p=re.compile(r'(?<![A-Za-z0-9])(P\.T\.?|PT|p\.t\.?)(?![A-Za-z0-9])|(?i:silent ?hills|playable teaser)')
for k in 'PN':
    S=[r for r in R if r.get('n','').startswith(k)]
    H=[r for r in S if v.search(r['text']) or p.search(r['text'])]
    print(k,len(H))
    if k=='N':
        for r in H:
            t=r['text'].replace('\n',' '); m=v.search(t) or p.search(t)
            print(r['n'],r['language'][:3],'|',t[max(0,m.start()-70):m.end()+70])
