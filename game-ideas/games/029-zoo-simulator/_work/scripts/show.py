import json,sys
sys.stdout.reconfigure(encoding='utf-8')
p=sys.argv[1]; want=set(sys.argv[2:])
for l in open(p,encoding='utf-8'):
    r=json.loads(l)
    if r.get('n') in want:
        print(r['n'], {k:v for k,v in r.items() if k not in('text','n','review')})
        print(r.get('text') or r.get('review'))
        print('-----')
