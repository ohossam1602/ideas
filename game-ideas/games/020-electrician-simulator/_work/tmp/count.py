import json,re,sys,io
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8')
rows=[json.loads(l) for l in open('D:/Omar Games/games/020-electrician-simulator/_work/reviews/raw.jsonl',encoding='utf-8')]
# args: regex [mode] ; mode "list" prints numbers, "show" prints short context
pat=re.compile(sys.argv[1],re.I)
mode=sys.argv[2] if len(sys.argv)>2 else 'list'
w=int(sys.argv[3]) if len(sys.argv)>3 else 70
hits=[(r,pat.search((r.get('text') or ''))) for r in rows]
hits=[(r,m) for r,m in hits if m]
neg=[r for r,m in hits if r['kind']=='negative']; pos=[r for r,m in hits if r['kind']!='negative']
print('total',len(hits),'negative',len(neg),'positive',len(pos))
if mode=='list':
    print([r['n'] for r,m in hits])
else:
    for r,m in hits:
        t=r['text'].replace('\n',' '); mm=pat.search(t)
        print(r['n'],r['language'][:3],'|',t[max(0,mm.start()-w):mm.end()+w] if mm else '')
