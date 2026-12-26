import io,sys,json,re
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8')
R=[json.loads(l) for l in open('D:/Omar Games/games/026-garden-life-a-cozy-simulator/_work/reviews/raw.jsonl',encoding='utf-8')]
def count(name,rx,show=0):
    r=re.compile(rx,re.I)
    n=[d for d in R if d['n'].startswith('N') and r.search(d['text'])]
    p=[d for d in R if d['n'].startswith('P') and r.search(d['text'])]
    print(f'{name}: neg {len(n)}  pos {len(p)}')
    if show:
        for d in (n+p)[:show]:
            m=r.search(d['text']); s=' '.join(d['text'][max(0,m.start()-60):m.end()+60].split())
            print('  ',d['n'],s)
for a in sys.argv[1:]:
    name,rx=a.split('::',1)
    show=0
    if name.endswith('+'):
        name=name[:-1]; show=12
    count(name,rx,show)
