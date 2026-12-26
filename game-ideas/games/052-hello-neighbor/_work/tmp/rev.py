import json,sys,io
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8')
want=[a for a in sys.argv[1:] if not a.startswith('-m')]
mx=1200
for a in sys.argv[1:]:
    if a.startswith('-m'): mx=int(a[2:])
d={}
for l in open(r'D:\Omar Games\games\052-hello-neighbor\_work\reviews\raw.jsonl',encoding='utf-8'):
    r=json.loads(l); d[r.get('n')]=r
for w in want:
    r=d.get(w)
    if not r: print('==',w,'NOT FOUND'); continue
    t=r.get('text') or r.get('review') or ''
    print('==',w,{k:v for k,v in r.items() if k not in('text','review','n')}); print(t[:mx].replace('\n',' / '))
