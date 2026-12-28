import json,re,sys
rows={}
for l in open('/home/user/gmwork/games/095-return-of-the-obra-dinn/_work/reviews/raw.jsonl',encoding='utf-8'):
    r=json.loads(l); rows[r['n']]=r
a=sys.argv[1:]
if a[0]=='-g':
    p=re.compile(a[1],re.I); w=int(a[2]); n=0
    for k,r in rows.items():
        t=re.sub(r'\s+',' ',r['text'])
        h=list(p.finditer(t))
        if h:
            n+=1
            if n<=int(a[3]) if len(a)>3 else True:
                print(k,r['language'][:7],'|',' || '.join(t[max(0,x.start()-w):x.end()+w] for x in h[:3]))
    print('TOTAL',n)
else:
    for k in a:
        r=rows[k]; print(f"[{k} {r['date']} {r['hours_then']}h {r['language']}]",re.sub(r'\s+',' ',r['text'])); print()
