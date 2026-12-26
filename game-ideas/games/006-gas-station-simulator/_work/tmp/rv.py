import json,sys
cut=int(sys.argv[1]); want=sys.argv[2:]
d={}
for line in open('reviews/raw.jsonl',encoding='utf-8'):
    r=json.loads(line); d[r.get('n')]=r
for w in want:
    r=d.get(w)
    if not r: print('##',w,'?'); continue
    t=r.get('text') or r.get('review') or ''
    meta={k:r[k] for k in r if k not in('text','review','n') and not isinstance(r[k],(dict,list))}
    t=' '.join(t.split())
    print('##',w,{k:meta[k] for k in list(meta)[:9]})
    print(t[:cut]); print()
