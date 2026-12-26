import json,sys
want=sys.argv[2].split(',')
lim=int(sys.argv[3])
d={}
with open(sys.argv[1],encoding='utf-8') as f:
    for line in f:
        try: r=json.loads(line)
        except Exception: continue
        d[r.get('n')]=r
sys.stdout.reconfigure(encoding='utf-8')
for w in want:
    r=d.get(w)
    if not r: print('??',w); continue
    t=r.get('text') or r.get('review') or ''
    print('=====',w,{k:v for k,v in r.items() if k not in('text','review')})
    print(' '.join(t.split())[:lim]); print()
