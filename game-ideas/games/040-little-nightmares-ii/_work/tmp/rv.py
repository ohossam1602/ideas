import json,re,sys
# rv.py REGEX [width] [max] [kind]: every review whose full text matches, with context and votes
rows=[json.loads(l) for l in open('/home/user/gmwork/games/040-little-nightmares-ii/_work/reviews/raw.jsonl',encoding='utf-8')]
rx=re.compile(sys.argv[1],re.I); w=int(sys.argv[2]) if len(sys.argv)>2 else 120; m=int(sys.argv[3]) if len(sys.argv)>3 else 40
k=sys.argv[4] if len(sys.argv)>4 else ''
hits=[r for r in rows if r['n'].startswith(k) and rx.search(r['text'])]
print(len(hits),'reviews; neg',sum(r['n'][0]=='N' for r in hits),'pos',sum(r['n'][0]=='P' for r in hits))
for r in hits[:m]:
    t=r['text'].replace('\n',' ')
    x=rx.search(t)
    if not x: continue
    print(r['n'],r['date'][:7],r['language'],'v%d'%r['helpful'],'|',t[max(0,x.start()-w):x.end()+w])
