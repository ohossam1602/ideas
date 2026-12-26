import sys,json,io
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8')
rows=[json.loads(l) for l in open(sys.argv[1],encoding='utf-8')]
k=sys.argv[2]; n=int(sys.argv[3])
r=[d for d in rows if d['kind']==k]
r.sort(key=lambda d:-d['helpful'])
for d in r[:n]:
    print(d['n'],d['date'][:7],d['hours_then'],'h',d['language'],'HELP',d['helpful'],'|',d['text'][:420].replace('\n',' '))
import collections
if len(sys.argv)>4:
    c=collections.Counter(d['date'][:4] for d in r); print(sorted(c.items()))
    c=collections.Counter(d['refunded'] for d in r); print(c)
