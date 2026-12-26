import json,re,sys
sys.stdout.reconfigure(encoding='utf-8')
R=[json.loads(l) for l in open('D:/Omar Games/games/044-madison/_work/reviews/raw.jsonl',encoding='utf-8')]
rows={r['n']:r for r in R if r.get('n')}
P=[r for r in R if r.get('n','').startswith('P')]
a=re.compile(r'visage|visaje|визаж|비사지|ヴィサージュ',re.I)
b=re.compile(r'面容|面貌')
o=[r for r in P if b.search(r['text']) and not a.search(r['text'])]
print('chinese-only',len(o))
for r in o:
    m=b.search(r['text']); print(r['n'],r['text'][max(0,m.start()-40):m.end()+40].replace('\n',' '))
pt=re.compile(r'(?<![A-Za-z0-9])(P\.T\.?|PT|p\.t\.?)(?![A-Za-z0-9])|(?i:silent ?hills|playable teaser)')
u={r['n'] for r in P if a.search(r['text']) or pt.search(r['text'])}
print('either without the chinese words',len(u))
# show a few positive reviews that name Visage or PT without praising Madison over them
neg=[r['n'] for r in P if (a.search(r['text']) or pt.search(r['text'])) and re.search(r'visage (is|was) (much |far )?(better|superior|scarier)|not as good|better than (this|madison)',r['text'],re.I)]
print('pos reviews saying Visage better',neg)
print('P19?', )
for k in ['N315','N321','N440','P277','P14','P968','N19','N27','N190','N186']:
    r=rows.get(k)
    if r: print('=====',k,r['hours_then'],r['language'],'|',r['text'][:600].replace('\n',' '))
