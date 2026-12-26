import io,re,json,glob,collections
rv={}
for l in io.open('_work/reviews/raw.jsonl',encoding='utf-8'):
    d=json.loads(l); rv[d['n']]=d
cit=collections.defaultdict(list)
for f in sorted(glob.glob('[01]*.md'))+['images/index.md']:
    for i,line in enumerate(io.open(f,encoding='utf-8'),1):
        for m in re.finditer(r'\b([NP]\d{1,4})\b',line):
            cit[m.group(1)].append((f[:2] if f[0] in '01' else 'ix', i, line[max(0,m.start()-170):m.end()+5].strip()))
missing=[n for n in cit if n not in rv]
non=[n for n in cit if n in rv and rv[n]['language']!='english']
print('cited',len(cit),'missing',missing,'non-english',len(non))
print(' '.join(sorted(non,key=lambda x:(x[0],int(x[1:])))))

skip={'N809'}
for n in sorted(non,key=lambda x:(x[0],int(x[1:]))):
    if n in skip: continue
    d=rv[n]; t=' '.join(d['text'].split())
    ctx=' || '.join('%s:%d %s'%(f,i,c[-150:]) for f,i,c in cit[n][:4])
    print('##',n,d['language'][:4],'>>',t[:330]+('...[%d]'%len(t) if len(t)>330 else ''))
    print('   USED:',ctx)
