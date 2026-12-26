# usage: rv.py ids "P65,N411" [maxchars]  |  rv.py grep "regex" [maxchars]
import json,re,sys
base='D:/Omar Games/games/013-bakery-simulator/_work/reviews/raw.jsonl'
rs=[json.loads(l) for l in open(base,encoding='utf-8')]
mode=sys.argv[1]; arg=sys.argv[2]; lim=int(sys.argv[3]) if len(sys.argv)>3 else 600
if mode=='ids':
    want=arg.split(',')
    d={r.get('n'):r for r in rs}
    for n in want:
        r=d.get(n)
        print(n, ('' if r else 'NOT IN RAW'), re.sub(r'\s+',' ',r['text'])[:lim] if r else '', f"({len(r['text'])}ch)" if r else '')
else:
    pat=re.compile(arg,re.I); c=0
    for r in rs:
        t=r.get('text') or ''
        m=pat.search(t)
        if m:
            c+=1
            a=max(0,m.start()-lim//2); print(r.get('n'), re.sub(r'\s+',' ',t[a:a+lim]))
    print(c,'matches')
