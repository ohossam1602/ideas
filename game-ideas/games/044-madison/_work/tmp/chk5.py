import json,re,sys
sys.stdout.reconfigure(encoding='utf-8')
R=[json.loads(l) for l in open('D:/Omar Games/games/044-madison/_work/reviews/raw.jsonl',encoding='utf-8')]
base=re.compile(r'visage|visaje|визаж|비사지|ヴィサージュ|面容|(?<![A-Za-z0-9])(P\.T\.?|PT|p\.t\.?)(?![A-Za-z0-9])|(?i:silent ?hills|playable teaser)',re.I)
more=re.compile(r'silent ?hill|(?<![A-Za-z0-9])P\.? T(?![A-Za-z0-9])|ＰＴ|пт демо|сайлент|사일런트|寂静岭|沉默の丘|サイレント|allison road|layers of fear',re.I)
for k in 'PN':
    S=[r for r in R if r.get('n','').startswith(k)]
    a={r['n'] for r in S if base.search(r['text'])}
    b={r['n'] for r in S if more.search(r['text']) and r['n'] not in a}
    print(k,'visage/PT union',len(a),'extra Silent Hill etc only',len(b))
    for r in S:
        if r['n'] in b:
            m=more.search(r['text']); print('   ',r['n'],r['text'][max(0,m.start()-60):m.end()+40].replace('\n',' '))
        if k=='N' and False: pass
