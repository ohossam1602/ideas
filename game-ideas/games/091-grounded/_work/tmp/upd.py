import json,re,glob
base='/home/user/gmwork/games/091-grounded/'
rows=[json.loads(l) for l in open(base+'_work/reviews/raw.jsonl',encoding='utf8')]
txt=''
for f in sorted(glob.glob(base+'[01]*.md')): txt+=open(f,encoding='utf8').read()
cited=set(re.findall(r'\b[NP]\d+\b',txt))
early=[r for r in rows if r['date']<'2022-09-27']
nf=[r for r in early if not r['early_access']]
print(len(early),'before 1.0;', len(nf),'of them not flagged early access')
late=re.compile(r'grounded 2|grounded2|禁闭求生2|new game ?\+|ng\+|1\.0|full release|fully released|full version|released now|正式版|1\.[1-4]\b|playground|fully yoked|edit|update[d]?:|UPD|后续|更新：|обновл[^ ]* отзыв|202[2-6]',re.I)
for r in nf: print(r['n'],r['date'],r['hours_then'],'CITED' if r['n'] in cited else '')
print('----keywords')
for r in early:
    if r in nf: continue
    m=[x for x in late.finditer(r['text'])]
    hits=[]
    for x in m:
        s=r['text'][max(0,x.start()-45):x.end()+45].replace('\n',' ')
        hits.append(s)
    if hits and r['n'] in cited: print(r['n'],r['date'],'|',' // '.join(hits[:3]))
